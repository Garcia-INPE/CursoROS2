from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # step_delay_s e steps controlam ritmo e suavidade do movimento didatico.
    step_delay_arg = DeclareLaunchArgument("step_delay_s", default_value="0.2")
    steps_arg = DeclareLaunchArgument("steps", default_value="10")
    # use_rviz=false permite executar em ambiente sem interface grafica.
    use_rviz_arg = DeclareLaunchArgument("use_rviz", default_value="true")
    # rviz_config permite usar outro perfil RViz sem alterar este launch.
    rviz_config_arg = DeclareLaunchArgument(
        "rviz_config",
        default_value=PathJoinSubstitution(
            [FindPackageShare("curso_ros2_bringup"), "rviz", "ultra_leve_nav2.rviz"]
        ),
    )

    # Sobe o servidor mock da action navigate_to_pose usado nas aulas 06 e 07.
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

    # RViz so abre quando use_rviz=true, mantendo opcao headless para maquinas limitadas.
    rviz = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2_ultra_leve",
        arguments=["-d", LaunchConfiguration("rviz_config")],
        condition=IfCondition(LaunchConfiguration("use_rviz")),
        output="screen",
    )

    return LaunchDescription(
        [step_delay_arg, steps_arg, use_rviz_arg, rviz_config_arg, mock_server, rviz]
    )