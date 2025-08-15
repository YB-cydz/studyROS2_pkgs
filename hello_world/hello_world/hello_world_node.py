import rclpy
from rclpy.node import Node
import time

class helloworld_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"hell_world ")
def main(args = None):
    rclpy.init(args=args)
    node = helloworld_node("Hello_world_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
