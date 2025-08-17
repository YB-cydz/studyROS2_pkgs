import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from my_interfaces.action import Circle
import time

class Action_server(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        self.action_server_ = ActionServer(self, Circle, "action_demo", execute_callback=self.execute_callback)

    def execute_callback(self, goal_handle):
        feedback_msg = Circle.Feedback()
        self.get_logger().info('Moving circle...')
        for i in range(0, 360, 30):
            feedback_msg.state = i  
            self.get_logger().info(f'Publishing feedback: {feedback_msg.state}'  )
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.5)
        goal_handle.succeed()
        result = Circle.Result()
        result.finish = True
        return result

def main(args = None):
    rclpy.init(args = args)
    node = Action_server("action_server")
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()