from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # low_threshold_pct dispara alerta de bateria baixa.
    low_arg = DeclareLaunchArgument("low_threshold_pct", default_value="30.0")
    # high_threshold_pct encerra o estado de bateria baixa por histerese.
    high_arg = DeclareLaunchArgument("high_threshold_pct", default_value="40.0")
    topic_arg = DeclareLaunchArgument("battery_topic", default_value="/battery_level")

    return LaunchDescription(
        [
            low_arg,
            high_arg,
            topic_arg,
            # O node recebe os limites e o topico de bateria via parametro.
            Node(
                package="curso_ros2_nodes",
                executable="aula05_safety_stop",
                name="aula05_battery_monitor",
                parameters=[
                    {"low_threshold_pct": LaunchConfiguration("low_threshold_pct")},
                    {"high_threshold_pct": LaunchConfiguration("high_threshold_pct")},
                    {"battery_topic": LaunchConfiguration("battery_topic")},
                ],
                output="screen",
            ),
        ]
    )
