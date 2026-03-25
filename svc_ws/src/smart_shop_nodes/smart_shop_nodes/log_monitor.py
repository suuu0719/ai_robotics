import rclpy
from rclpy.node import Node
from smart_shop_interfaces.msg import OrderLog


class LogMonitor(Node):

    def __init__(self):
        super().__init__('log_monitor')

        self.success_count = 0
        self.failed_count = 0

        self.subscription = self.create_subscription(
            OrderLog,
            'order_log',
            self.listener_callback,
            10
        )

        self.get_logger().info("LogMonitor ready.")

    def listener_callback(self, msg):
        result_text = "SUCCESS" if msg.success else "FAILED"

        if msg.success:
            self.success_count += 1
        else:
            self.failed_count += 1

        print(
            f"[{msg.timestamp}] {msg.order_id} | "
            f"{msg.item_id} x{msg.quantity} | "
            f"{msg.amount} KRW | "
            f"{result_text} | "
            f"{msg.detail}"
        )
        print(
            f"success={self.success_count}, failed={self.failed_count}"
        )


def main():
    rclpy.init()
    node = LogMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
