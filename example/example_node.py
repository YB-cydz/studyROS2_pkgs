import rclpy
from rclpy.node import Node


class node_name(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")

def main(args = None):
    rclpy.init(args = args)
    node = node_name("node_name")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()