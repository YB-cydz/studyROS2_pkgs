import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class pub_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #创建发布者对象,参数:话题接口类型,话题名,话题FIFO长度
        self.pub = self.create_publisher(String, "chatter", 10)
        #定时器,定时发布话题
        self.timer = self.create_timer(0.5, self.timer_callback)
        
    def timer_callback(self):
        msg = String()
        msg.data = "hello"
        self.pub.publish(msg)   #发布信息
        self.get_logger().info(f"successfully publish [{msg.data}]")

def main(args = None):
    rclpy.init(args = args)
    node = pub_node("pub_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()