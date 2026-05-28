from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # rate_hz controla quantas mensagens por segundo o publisher envia.
    rate_hz_arg = DeclareLaunchArgument("rate_hz", default_value="2.0")

    # Sobe publisher e subscriber juntos para visualizar o fluxo completo da aula.
    pub = Node(
        package="curso_ros2_nodes",
        executable="aula01_publisher",
        name="aula01_publisher",
        parameters=[{"rate_hz": LaunchConfiguration("rate_hz")}],
        output="screen",
    )
    # Subscriber da aula sem parametros extras; apenas consome o topico padrao.
    sub = Node(
        package="curso_ros2_nodes",
        executable="aula01_subscriber",
        name="aula01_subscriber",
        output="screen",
    )

    return LaunchDescription([rate_hz_arg, pub, sub])
