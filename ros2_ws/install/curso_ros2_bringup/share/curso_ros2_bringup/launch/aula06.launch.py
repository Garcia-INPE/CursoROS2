from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # goal_x e goal_y permitem testar metas diferentes sem tocar no codigo da aula.
    goal_x_arg = DeclareLaunchArgument("goal_x", default_value="1.0")
    goal_y_arg = DeclareLaunchArgument("goal_y", default_value="0.0")

    return LaunchDescription(
        [
            goal_x_arg,
            goal_y_arg,
            # Este node envia uma unica meta para a action navigate_to_pose.
            Node(
                package="curso_ros2_nodes",
                executable="aula06_nav2_primeira_meta",
                name="aula06_nav2_primeira_meta",
                parameters=[
                    {"goal_x": LaunchConfiguration("goal_x")},
                    {"goal_y": LaunchConfiguration("goal_y")},
                ],
                output="screen",
            ),
        ]
    )
