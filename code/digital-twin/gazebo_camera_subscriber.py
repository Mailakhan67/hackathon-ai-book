import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge # Assuming cv_bridge is installed
import cv2 # Assuming opencv-python is installed

class GazeboCameraSubscriber(Node):
    def __init__(self):
        super().__init__('gazebo_camera_subscriber')
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw', # Topic name for camera images (adjust as per Gazebo setup)
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.br = CvBridge()

    def listener_callback(self, data):
        self.get_logger().info('Receiving camera frame')
        current_frame = self.br.imgmsg_to_cv2(data, "bgr8")
        # Display image (optional, requires GUI)
        # cv2.imshow("Camera Feed", current_frame)
        # cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    gazebo_camera_subscriber = GazeboCameraSubscriber()
    rclpy.spin(gazebo_camera_subscriber)
    gazebo_camera_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
