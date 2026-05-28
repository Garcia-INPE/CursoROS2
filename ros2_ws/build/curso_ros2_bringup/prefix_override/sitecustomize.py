import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jrmgarcia/ProjDocs/Robotics/CursoROS2/ros2_ws/install/curso_ros2_bringup'
