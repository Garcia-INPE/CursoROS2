from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Esta aula sobe service e action no mesmo processo para simplificar a demonstração.
    return LaunchDescription(
        [
            Node(
                package="curso_ros2_nodes",
                executable="aula02_servers",
                name="aula02_servers",
                output="screen",
            )
        ]
    )
