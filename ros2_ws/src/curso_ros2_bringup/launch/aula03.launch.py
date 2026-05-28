from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # mode alterna o comportamento de log entre simulacao e execucao.
    mode_arg = DeclareLaunchArgument("mode", default_value="sim")

    return LaunchDescription(
        [
            mode_arg,
            # Este launch injeta apenas mode; os demais parametros ficam com default no node.
            Node(
                package="curso_ros2_nodes",
                executable="aula03_parameters",
                name="aula03_parameters",
                parameters=[{"mode": LaunchConfiguration("mode")}],
                output="screen",
            ),
        ]
    )
