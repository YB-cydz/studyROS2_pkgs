from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    service_ = Node(
        package='factorial_srv',
        executable='fac_srv'
    )
    client_ = Node(
        package='factorial_srv',
        executable='fac_client'
    )
    launchdescription = LaunchDescription([service_, client_])
    return launchdescription