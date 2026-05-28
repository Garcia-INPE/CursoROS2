from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # A lista de waypoints fica no node; o launch apenas sobe a missao.
    return LaunchDescription(
        [
            # Cada waypoint e enviado como uma nova goal para a mesma action.
            Node(
                package="curso_ros2_nodes",
                executable="aula07_nav2_waypoints",
                name="aula07_nav2_waypoints",
                output="screen",
            )
        ]
    )
