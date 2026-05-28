from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    battery_start_arg = DeclareLaunchArgument("battery_start_pct", default_value="100.0")
    battery_low_arg = DeclareLaunchArgument("battery_low_pct", default_value="30.0")
    battery_resume_arg = DeclareLaunchArgument("battery_resume_pct", default_value="90.0")

    # A aula final executa a missao A->foto->B->foto->dock com bateria.
    return LaunchDescription(
        [
            battery_start_arg,
            battery_low_arg,
            battery_resume_arg,
            # O node gera a logica da missao final do curso.
            Node(
                package="curso_ros2_nodes",
                executable="aula08_mission_manager",
                name="aula08_mission_manager",
                parameters=[
                    {"battery_start_pct": LaunchConfiguration("battery_start_pct")},
                    {"battery_low_pct": LaunchConfiguration("battery_low_pct")},
                    {"battery_resume_pct": LaunchConfiguration("battery_resume_pct")},
                ],
                output="screen",
            )
        ]
    )
