import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class GazeboRobotController(Node):
    def __init__(self):
        super().__init__('gazebo_robot_controller')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('Gazebo Robot Controller Node started')

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 0.2  # Move forward at 0.2 m/s
        msg.angular.z = 0.1 # Turn left at 0.1 rad/s
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing Twist command: Linear.x={msg.linear.x}, Angular.z={msg.angular.z}')

def main(args=None):
    rclpy.init(args=args)
    gazebo_robot_controller = GazeboRobotController()
    rclpy.spin(gazebo_robot_controller)
    gazebo_robot_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
