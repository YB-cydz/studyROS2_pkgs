import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from my_interfaces.action import Circle

class Action_client(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #创建一个动作客户端对象,参数:节点,动作接口类型,动作名
        self.action_client_ = ActionClient(self, Circle, "action_demo")

    def send_goal(self, enable):
        goal_msg = Circle.Goal()
        goal_msg.enable = enable
        #等待服务运行
        self.action_client_.wait_for_server()
        #异步发送Goal,并调用feedback_callback实时获取反馈,参数:要发送的goal信息,反馈回调函数
        self.response_future = self.action_client_.send_goal_async(goal=goal_msg, feedback_callback=self.feedback_cb)
        #当动作发出后,马上(动作还未正式开始时)执行反应回调函数
        self.response_future.add_done_callback(self.goal_response_cb)

    def feedback_cb(self, feedback_msg):
        '''
        反馈信息的回调函数,类似于话题订阅的回调函数
        获取的参数为一个接口对象(结构体)
        而对于动作接口定义的类来说(以本函数中feedback_msg为例)
        feedback_msg.goal为目标
        feedback_msg.result为结果
        feedback_msg.feedback为反馈信息
        也就是action类的成员是固定的
        当然,我们可以使用类似feedback_msg.feedback.state来获取我们在接口中写的变量
        '''
        feedback = feedback_msg.feedback
        self.get_logger().info(f"[feedback] [{feedback.state}]")

    def goal_response_cb(self, goal_handle_future):
        '''
        发出动作后执行的反应回调函数,只会执行一次
        类似服务的客户端,获得的参数goal_handle_future是一个future对象,需要使用.result()获取实际结果的对象goal_handle
        以下的goal_handle.accepted与goal_handle.get_result_async()为ROS2中action的goal_handle特有的方法
        '''
        goal_handle = goal_handle_future.result()           #从future中获取goal_handle
        if not goal_handle.accepted:                        #如果动作被拒绝执行
            self.get_logger().info('Goal rejected :(')
            return
        self.get_logger().info('Goal accepted :)')
        self.result_future = goal_handle.get_result_async() #异步获取动作结果,服务端必须使用goal_handle.succeed(),否则该函数不会结束
        self.result_future.add_done_callback(self.result_cb)#得到动作结果时调用结果回调函数
        
    def result_cb(self, result_future):
        result = result_future.result().result              #第一个result()是从future获取result对象(action类),第二个为action的成员
        self.get_logger().info(f"[result] [{result.finish}]")
def main(args = None):
    rclpy.init(args = args)
    node = Action_client("action_client")
    #发送action.Goal
    node.send_goal(True)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()