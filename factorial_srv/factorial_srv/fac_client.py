import rclpy
from rclpy.node import Node
from my_interfaces.srv import Factorial

class fac_client(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create {name}")
        self.fac_client_ = self.create_client(Factorial, "calculate_factorial")
    def response_cb(self, response_future):
        result = response_future.result()
        self.get_logger().info(f"result [{result}]")
    def send_request(self, n):
        request = Factorial.Request()
        request.n = n
        self.get_logger().info(f"send request [{request}]")
        self.fac_client_.call_async(request).add_done_callback(self.response_cb)

def main(args = None):
    rclpy.init(args = args)
    node = fac_client("fac_client")
    node.send_request(5)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()