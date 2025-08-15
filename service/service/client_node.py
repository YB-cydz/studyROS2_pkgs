import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class client_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.client_ = self.create_client(AddTwoInts, "add_two_ints")
        
    def result_callback(self, response):
        result = response.result()
        self.get_logger().info(f"ans = [{result}]")
    
    def send_request(self, a, b):
        while rclpy.ok() and self.client_.wait_for_service(1) == False:
            self.get_logger().info(f"wait for service")
        request = AddTwoInts.Request()
        request.a = a
        request.b = b
        self.client_.call_async(request).add_done_callback((self.result_callback))

def main(args = None):
    rclpy.init(args = args)
    node = client_node("client_node")
    node.send_request(3, 4)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()