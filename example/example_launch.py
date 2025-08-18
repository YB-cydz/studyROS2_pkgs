from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():  #函数名字固定,ROS2自动识别
    node_1 = Node(
        package='pkg_name',
        executable='exe_name'       #匹配写在setup.py中的程序入口
    )
    node_2 = Node(
        package='pkg_name',
        executable='exe_name'
    )
    launchdescription = LaunchDescription([node_1, node_2])
    return launchdescription