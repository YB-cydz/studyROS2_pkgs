import rclpy
from rclpy.node import Node


class para_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #声明参数,参数列表:参数名,初始值
        self.declare_parameter("set_log_level", 0)
        #获取参数,注意要加上.value
        log_level_ = self.get_parameter("set_log_level").value
        #应用参数
        self.get_logger().set_level(log_level_)
        #设置一个定时应用参数的定时器,参数:周期(s),定时器回调函数
        self.timer_ = self.create_timer(0.5, self.tim_cb)
    def tim_cb(self):
        '''
        定时器回调函数
        每周期调用一次
        获取并应用参数
        '''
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