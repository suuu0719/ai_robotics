import rclpy
from rclpy.node import Node
from smart_shop_interfaces.srv import DiscountApply


class DiscountServer(Node):

    def __init__(self):
        super().__init__('discount_server')

        self.srv = self.create_service(
            DiscountApply,
            'apply_discount',
            self.cb_apply_discount
        )

        self.get_logger().info("DiscountServer ready.")

    def cb_apply_discount(self, request, response):

        item = request.item_id
        original = request.original_amount

        self.get_logger().info(
            f"Discount request: item={item}, amount={original}"
        )

        # 할인 정책
        discount_rate = 0

        if item == "cup":
            discount_rate = 10
        elif item == "snack":
            discount_rate = 20
        elif item == "bottle":
            discount_rate = 0
        else:
            discount_rate = 0

        discounted_amount = int(original * (100 - discount_rate) / 100)

        response.discounted_amount = discounted_amount
        response.discount_rate = discount_rate
        response.reason = "ok"

        self.get_logger().info(
            f"Discount applied: rate={discount_rate}%, final={discounted_amount}"
        )

        return response


def main():
    rclpy.init()
    node = DiscountServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()