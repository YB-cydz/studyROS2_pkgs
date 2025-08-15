import rclpy
from rclpy.node import Node
from my_interfaces.srv import Factorial

class fac_srv_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create {name}")
        self.fac_srv_ = self.create_service(Factorial, "calculate_factorial", self.handle_fac_cb)
    def handle_fac_cb(self, request, response):
        n = request.n
        ans = 1
        for i in range(2, n+1):
            ans = ans * i
        response.fac_ans = ans
        self.get_logger().info(f"ans = {ans}")
        return response

def main(args = None):
    rclpy.init(args = args)
    node = fac_srv_node("fac_srv_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()