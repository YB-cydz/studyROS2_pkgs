import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from my_interfaces.action import Circle

class Action_client(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.action_client_ = ActionClient(self, Circle, "action_demo")

    def send_goal(self, enable):
        goal_msg = Circle.Goal()
        goal_msg.enable = enable
        self.action_client_.wait_for_server()
        self.response_future = self.action_client_.send_goal_async(goal=goal_msg, feedback_callback=self.feedback_cb)
        self.response_future.add_done_callback(self.goal_response_cb)

    def feedback_cb(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f"[feedback] [{feedback.state}]")

    def goal_response_cb(self, goal_handle_future):
        goal_handle = goal_handle_future.result()
        if not goal_handle.accepted:                    # 如果动作被拒绝执行
            self.get_logger().info('Goal rejected :(')
            return
        self.get_logger().info('Goal accepted :)')
        self.result_future = goal_handle.get_result_async()
        self.result_future.add_done_callback(self.result_cb)
        
    def result_cb(self, result_future):
        result = result_future.result().result
        self.get_logger().info(f"[result] [{result.finish}]")
def main(args = None):
    rclpy.init(args = args)
    node = Action_client("action_client")
    node.send_goal(True)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()