import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class pub_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.pub = self.create_publisher(String, "chatter", 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        
    def timer_callback(self):
        msg = String()
        msg.data = "hello"
        self.pub.publish(msg)
        self.get_logger().info(f"successfully publish [{msg.data}]")

def main(args = None):
    rclpy.init(args = args)
    node = pub_node("pub_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()