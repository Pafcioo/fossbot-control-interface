import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from geometry_msgs.msg import Twist

import numpy as np
import cv2 as cv


class WindowControl(Node):
    def __init__(self):
        super().__init__('window')
        self.cmd_vel_publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.declare_parameter('window_width', 512)
        self.declare_parameter("window_height", 512)
        self.declare_parameter("line_thickness", 5)
        self.window_width = self.get_parameter('window_width').get_parameter_value().integer_value
        self.window_height = self.get_parameter('window_height').get_parameter_value().integer_value
        self.line_thickness = self.get_parameter('line_thickness').get_parameter_value().integer_value

    def disp(self):
        img = np.zeros((self.window_height, self.window_width, 3), np.uint8)
        # line that divides area into two different commands: forward nad backwards
        cv.line(img, (0, round(self.window_height/2)), (self.window_width, round(self.window_height/2)), (255, 0, 0), self.line_thickness)
        cv.namedWindow(
            'Fossbot velocity control',
            cv.WINDOW_GUI_NORMAL | cv.WINDOW_AUTOSIZE
        )
        cv.setMouseCallback('Fossbot velocity control', self.click_event)
        try:
            while rclpy.ok():
                cv.imshow('Fossbot velocity control', img)
                key = cv.waitKey(20)
                if key == 27 or cv.getWindowProperty('Fossbot velocity control', cv.WND_PROP_VISIBLE) < 1:
                    break
        finally:
            cv.destroyAllWindows()

    # function that is run when clicking the mouse button and it sends twist message
    def click_event(self, event, x, y, flags, user_data):
        if event == cv.EVENT_LBUTTONDOWN:
            msg = Twist()
            if y < round(self.window_height/2):
                msg.linear.x = 0.5
                self.cmd_vel_publisher.publish(msg)
            else:
                msg.linear.x = -0.5
                self.cmd_vel_publisher.publish(msg)
            self.get_logger().info('Publishing Twist with: "%.2f" linear x velocity' % msg.linear.x)
        if event == cv.EVENT_RBUTTONDOWN:
            msg = Twist()
            msg.linear.x = 0.0
            self.cmd_vel_publisher.publish(msg)
            self.get_logger().info('Publishing Twist: "%.2f" linear x velocity' % msg.linear.x)


def main(args=None):
    rclpy.init(args=args)

    window_control = WindowControl()
    try:
        window_control.disp()
    finally:
        window_control.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()