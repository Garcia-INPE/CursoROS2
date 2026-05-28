from glob import glob
from setuptools import setup

package_name = "curso_ros2_bringup"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        # Todos os launch files ficam disponiveis como comandos ros2 launch.
        ("share/" + package_name + "/launch", glob("launch/*.launch.py")),
        # Os perfis RViz precisam ser instalados junto com o pacote para funcionar apos o build.
        ("share/" + package_name + "/rviz", glob("rviz/*.rviz")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Instrutor ROS2",
    maintainer_email="instrutor@example.com",
    description="Launch files para as aulas do curso pratico ROS2.",
    license="MIT",
    tests_require=["pytest"],
    entry_points={"console_scripts": []},
)
