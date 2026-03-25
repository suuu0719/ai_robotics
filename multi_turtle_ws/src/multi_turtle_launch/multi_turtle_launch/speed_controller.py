import rclpy
from geometry_msgs.msg import Twist
from rcl_interfaces.msg import SetParametersResult
from rclpy.node import Node


class SpeedController(Node):
    def __init__(self):
        super().__init__('speed_ctrl')

        # Publisher
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # Parameters
        self.declare_parameter('linear_speed', 1.0)
        self.declare_parameter('angular_speed', 0.0)
        self.declare_parameter('enable', True)

        self.linear_speed = self.get_parameter('linear_speed').value
        self.angular_speed = self.get_parameter('angular_speed').value
        self.enable = self.get_parameter('enable').value

        self.timer = self.create_timer(0.5, self.timer_callback)
        self.add_on_set_parameters_callback(self.param_callback)

        self.get_logger().info('Speed Controller Started')

    def timer_callback(self):
        if not self.enable:
            return

        msg = Twist()

        msg.linear.x = self.linear_speed
        msg.angular.z = self.angular_speed

        self.pub.publish(msg)

    def param_callback(self, params):
        for param in params:
            if param.name == 'linear_speed':
                self.linear_speed = float(param.value)
            elif param.name == 'angular_speed':
                self.angular_speed = float(param.value)
            elif param.name == 'enable':
                self.enable = bool(param.value)

        return SetParametersResult(successful=True)


def main():
    rclpy.init()
    node = SpeedController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
