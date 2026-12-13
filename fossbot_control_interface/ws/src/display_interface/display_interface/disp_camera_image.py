import cv2 as cv
from cv_bridge import CvBridge, CvBridgeError
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class DispCamera(Node):
    def __init__(self):
        super().__init__('camera_view')
        self.bridge = CvBridge()
        self.declare_parameter('camera_source', '/camera/image_raw')
        self.camera_topic = self.get_parameter('camera_source').get_parameter_value().string_value
        self.image_subscription = self.create_subscription(
            Image,
            self.camera_topic,
            self.camera_image_callback,
            10)
        self.camera_image = None

    def disp(self):
        cv.namedWindow(
            'Camera view',
            cv.WINDOW_GUI_NORMAL | cv.WINDOW_AUTOSIZE
        )
        try:
            while rclpy.ok():
                rclpy.spin_once(self, timeout_sec=0.01)
                if self.camera_image is not None and self.camera_image.size > 0:
                    cv.imshow('Camera view', self.camera_image)
                # managing closing the window
                key = cv.waitKey(1)
                if key == 27 or cv.getWindowProperty('Camera view', cv.WND_PROP_VISIBLE) < 1:
                    break
        finally:
            cv.destroyAllWindows()

    def camera_image_callback(self, msg):
        try:
            # Convert ROS Image message to OpenCV format
            self.camera_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        except CvBridgeError as e:
            self.get_logger().error(f'Failed to process image: {e}')


def main(args=None):
    rclpy.init(args=args)
    camera_window = DispCamera()
    try:
        camera_window.disp()
    finally:
        camera_window.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()