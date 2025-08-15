import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class service_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.service_ = self.create_service(AddTwoInts, "add_two_ints", self.add_handle)
        
    def add_handle(self, request, response):
        self.get_logger().info(f"receive [a:{request.a} b:{request.b}], ans = {request.a+request.b}")
        response.sum = request.a+request.b
        return response

def main(args = None):
    rclpy.init(args = args)
    node = service_node("service_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()