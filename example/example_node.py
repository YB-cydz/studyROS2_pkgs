import rclpy
from rclpy.node import Node


class node_name(Node):              #括号中为父类,ROS2中一般都是Node
    def __init__(self, name):
        super().__init__(name)      #父类初始化,注意是super()
        self.get_logger().info(f"successfully create node [{name}]")

def main(args = None):
    rclpy.init(args = args)         #rclpy初始化
    node = node_name("node_name")   #创见节点
    rclpy.spin(node)                #保持节点运行
    node.destroy_node()             #销毁节点
    rclpy.shutdown()                #关闭rclpy