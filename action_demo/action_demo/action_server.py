import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from my_interfaces.action import Circle
import time

class Action_server(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #创建一个动作服务端对象,参数:节点,动作接口类型,动作名,可执行动作的回调函数
        self.action_server_ = ActionServer(self, Circle, "action_demo", execute_callback=self.execute_callback)

    def execute_callback(self, goal_handle):
        '''
        可执行动作的回调函数,当收到客户端发来的动作指令时调用
        获取的goal_handle为ROS2的action特有
        记住goal_handle.publish_feedback()和goal_handle.succeed()的用法即可
        '''
        feedback_msg = Circle.Feedback()
        self.get_logger().info('Moving circle...')
        for i in range(0, 360, 30):
            #实时变更反馈信息
            feedback_msg.state = i  
            self.get_logger().info(f'Publishing feedback: {feedback_msg.state}'  )
            #发布反馈信息
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.5)
        goal_handle.succeed()   #标记动作已完成,不能少！！！
        result = Circle.Result()
        result.finish = True
        return result           #返回动作结果

def main(args = None):
    rclpy.init(args = args)
    node = Action_server("action_server")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()