import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class sub_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #创建一个订阅者对象,参数:话题接口类型,话题名,回调函数,FIFO长度
        self.sub = self.create_subscription(String, "chatter", self.sub_callback, 10)
        
    def sub_callback(self, msg):
        self.get_logger().info(f"receive [{msg.data}]")

def main(args = None):
    rclpy.init(args = args)
    node = sub_node("sub_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()