from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Aula 04 nao requer argumentos; o objetivo e observar a arvore TF em movimento.
    return LaunchDescription(
        [
            # Publica a transformacao map -> base_link para validacao no RViz/TF tools.
            Node(
                package="curso_ros2_nodes",
                executable="aula04_tf_broadcaster",
                name="aula04_tf_broadcaster",
                output="screen",
            )
        ]
    )
