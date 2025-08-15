import rclpy
from rclpy.node import Node


class para_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.declare_parameter("set_log_level", 0)
        log_level_ = self.get_parameter("set_log_level").value
        self.get_logger().set_level(log_level_)
        self.timer_ = self.create_timer(0.5, self.tim_cb)
    def tim_cb(self):
        log_level_ = self.get_parameter("set_log_level").value
        self.get_logger().set_level(log_level_)
        print(f"======================{log_level_}======================")
        self.get_logger().info("info")
        self.get_logger().debug("debug")
        self.get_logger().warn("warn")
        self.get_logger().fatal("fatal")
        self.get_logger().error("error")


def main(args = None):
    rclpy.init(args = args)
    node = para_node("para_node")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()