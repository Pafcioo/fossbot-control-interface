import threading
import time
from collections import deque

import matplotlib.animation as animation
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
import rclpy
from nav_msgs.msg import Odometry
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node


class LivePlotter(Node):
    def __init__(self):
        super().__init__('odometry_plotter')
        self.data_lock = threading.Lock()
        self.pos_sub = self.create_subscription(
            Odometry,
            '/odom',
            self._on_odom_data,
            10
        )
        self.start_time = time.monotonic()
        self.timestamp = deque(maxlen=1000)
        self.pos_buffer = deque(maxlen=1000)
        self.vel_buffer = deque(maxlen=1000)
        self.min_visual_change = 0.0001 # prevents displaying at the beginning very small values like 0.00001
        
        self.fig, (self.ax_pos, self.ax_vel) = plt.subplots(2, 1, sharex=True, layout="constrained")
        self.fig.canvas.manager.set_window_title("Position and velocity")
        # First we have to create plots without any data
        self.pos_line, = self.ax_pos.plot([], [], label='Position x')
        self.vel_line, = self.ax_vel.plot([], [], label='Velocity x')
        # Customizing plots
        self.ax_pos.set_ylabel("Position x [m]")
        self.ax_pos.set_title("X-component of the robot position")
        self.ax_pos.grid()
        self.ax_vel.set_xlabel("Time [s]")
        self.ax_vel.set_ylabel("Velocity x [m/s]")
        self.ax_vel.set_title("X-component of the robot velocity")
        self.ax_pos.ticklabel_format(axis="y", style="plain", useOffset=False)
        self.ax_vel.ticklabel_format(axis="y", style="plain", useOffset=False)
        self.ax_pos.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
        self.ax_vel.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
        self.ax_vel.grid()

        self.animation = animation.FuncAnimation(self.fig, self.update, interval=100, blit=False, cache_frame_data=False)

    def _on_odom_data(self, msg):
        elapsed_time = time.monotonic() - self.start_time
        with self.data_lock:
            self.timestamp.append(elapsed_time)
            # also, preventing from dispalying very minor changes like 1e_-10
            position_x = msg.pose.pose.position.x
            if self.pos_buffer and abs(position_x - self.pos_buffer[-1]) <= self.min_visual_change:
                position_x = self.pos_buffer[-1]
            self.pos_buffer.append(position_x)
            velocity_x = msg.twist.twist.linear.x
            if self.vel_buffer and abs(velocity_x - self.vel_buffer[-1]) <= self.min_visual_change:
                velocity_x = self.vel_buffer[-1]
            self.vel_buffer.append(velocity_x)

    def update(self,_frame):
        with self.data_lock:
            timestamps = list(self.timestamp)
            positions = list(self.pos_buffer)
            velocities = list(self.vel_buffer)

        if not positions:
            return self.pos_line, self.vel_line

        self.pos_line.set_data(timestamps, positions)
        self.vel_line.set_data(timestamps, velocities)
        # adjusting axes to scale automatically based on plotted data
        self.ax_pos.relim()
        self.ax_pos.autoscale_view()
        self.ax_vel.relim()
        self.ax_vel.autoscale_view()
        return self.pos_line, self.vel_line


def main(args=None):
    rclpy.init(args=args)
    plotter = LivePlotter()
    # ros subscription is run in a second thread
    ros_thread = threading.Thread(target=rclpy.spin, args=(plotter,), daemon=True)
    ros_thread.start()
    try:
        plt.show()
    finally:
        plotter.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()