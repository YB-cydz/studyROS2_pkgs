import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class client_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info(f"successfully create node [{name}]")
        #创建客户端对象,参数:服务接口类型,服务名
        self.client_ = self.create_client(AddTwoInts, "add_two_ints")
        
    def send_request(self, a, b):
        '''
        request发送函数
        '''
        while rclpy.ok() and self.client_.wait_for_service(1) == False:
            self.get_logger().info(f"wait for service")
        request = AddTwoInts.Request()
        #修改request
        request.a = a
        request.b = b
        #发送request,并在发送后调用结果回调函数
        self.client_.call_async(request).add_done_callback((self.result_callback))
    
    def result_callback(self, response_future):
        result = response_future.result()#从future对象中获取实际结果对象
        self.get_logger().info(f"ans = [{result}]")

def main(args = None):
    rclpy.init(args = args)
    node = client_node("client_node")
    #发送request
    node.send_request(3, 4)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()