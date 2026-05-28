from setuptools import find_packages, setup

package_name = "curso_ros2_nodes"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Instrutor ROS2",
    maintainer_email="instrutor@example.com",
    description="Nos ROS2 em Python para o curso pratico.",
    license="MIT",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            # Aula 01: introduz publisher e subscriber com o mesmo pacote.
            "aula01_publisher = curso_ros2_nodes.aula01_pub_sub:main_publisher",
            "aula01_subscriber = curso_ros2_nodes.aula01_pub_sub:main_subscriber",
            # Aula 02: service e action simples para mostrar diferencas de contrato.
            "aula02_servers = curso_ros2_nodes.aula02_services_actions:main",
            # Aula 03 a 05: parametros, TF e monitoramento simples de bateria.
            "aula03_parameters = curso_ros2_nodes.aula03_parameters_logging:main",
            "aula04_tf_broadcaster = curso_ros2_nodes.aula04_tf_broadcaster:main",
            "aula05_safety_stop = curso_ros2_nodes.aula05_safety_stop:main",
            # Aula 06 e 07: Nav2 real, mock e caminho por waypoints.
            "aula06_nav2_mock_server = curso_ros2_nodes.aula06_nav2_action_mock_server:main",
            "aula06_nav2_primeira_meta = curso_ros2_nodes.aula06_nav2_primeira_meta:main",
            "aula07_nav2_waypoints = curso_ros2_nodes.aula07_nav2_waypoints:main",
            # Aula 08: integracao final do curso.
            "aula08_mission_manager = curso_ros2_nodes.aula08_mission_manager:main",
        ],
    },
)
