import rclpy
from rclpy.node import Node

class MinimalNode(Node):
    def __init__(self):
        super().__init__('minimal_node')
        self.get_logger().info('Minimal Node started')

def main(args=None):
    rclpy.init(args=args)
    minimal_node = MinimalNode()
    rclpy.spin(minimal_node) # Keep node alive until Ctrl+C
    minimal_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
