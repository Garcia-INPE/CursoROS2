from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # Parametros simples para controlar a velocidade da animacao do mock.
    step_delay_arg = DeclareLaunchArgument("step_delay_s", default_value="0.2")
    steps_arg = DeclareLaunchArgument("steps", default_value="10")

    # Este node substitui o Nav2 real apenas para fins didaticos.
    mock_server = Node(
        package="curso_ros2_nodes",
        executable="aula06_nav2_mock_server",
        name="aula06_nav2_mock_server",
        parameters=[
            {"step_delay_s": LaunchConfiguration("step_delay_s")},
            {"steps": LaunchConfiguration("steps")},
        ],
        output="screen",
    )

    return LaunchDescription([step_delay_arg, steps_arg, mock_server])
