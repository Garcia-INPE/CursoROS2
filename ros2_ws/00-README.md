# ROS2 Workspace - Execucao das Aulas

Este README resume os comandos principais para build e execucao das aulas.

## Informacoes rapidas

- Workspace: `<root-dir>/ros2_ws`
- Ambiente base: `source /opt/ros/kilted/setup.bash`
- Execucao por launch: pacote `curso_ros2_bringup`
- Execucao por run: pacote `curso_ros2_nodes`

## Build

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build
source install/setup.bash
```

## Observacoes

1. As aulas 05 a 08 assumem topicos padrao como `/battery_level`, `/battery_alert`, `/mission_status`, `/mission_event` e action `navigate_to_pose`.
2. Para usar com robo real, ajuste remaps e parametros nos launch files.

## Executar por aula com launch

```bash
ros2 launch curso_ros2_bringup aula01.launch.py
ros2 launch curso_ros2_bringup aula02.launch.py
ros2 launch curso_ros2_bringup aula03.launch.py mode:=sim
ros2 launch curso_ros2_bringup aula04.launch.py
ros2 launch curso_ros2_bringup aula05.launch.py
ros2 launch curso_ros2_bringup aula06.launch.py
ros2 launch curso_ros2_bringup aula07.launch.py
ros2 launch curso_ros2_bringup aula08.launch.py
```

## Executar nos diretamente com ros2 run

```bash
ros2 run curso_ros2_nodes aula01_publisher
ros2 run curso_ros2_nodes aula01_subscriber
ros2 run curso_ros2_nodes aula02_servers
ros2 run curso_ros2_nodes aula03_parameters
ros2 run curso_ros2_nodes aula04_tf_broadcaster
ros2 run curso_ros2_nodes aula05_safety_stop
ros2 run curso_ros2_nodes aula06_nav2_primeira_meta
ros2 run curso_ros2_nodes aula07_nav2_waypoints
ros2 run curso_ros2_nodes aula08_mission_manager
```

## Modo ultra leve

Comando unico (recomendado):

```bash
chmod +x scripts/demo_ultra_leve_nav2.sh
./scripts/demo_ultra_leve_nav2.sh
```

Com visualizacao leve no RViz2 (Opcao 1):

```bash
chmod +x scripts/demo_ultra_leve_nav2_rviz.sh
./scripts/demo_ultra_leve_nav2_rviz.sh
```

Sem interface grafica (headless):

```bash
USE_RVIZ=false ./scripts/demo_ultra_leve_nav2_rviz.sh
```

Com auditoria de turma (logs por data):

```bash
chmod +x scripts/demo_ultra_leve_nav2_auditoria.sh
./scripts/demo_ultra_leve_nav2_auditoria.sh
```

Modos:

```bash
MODE=rviz ./scripts/demo_ultra_leve_nav2_auditoria.sh
MODE=headless ./scripts/demo_ultra_leve_nav2_auditoria.sh
MODE=basic ./scripts/demo_ultra_leve_nav2_auditoria.sh
```

Ou abrir apenas o visualizador leve (mock + RViz2):

```bash
ros2 launch curso_ros2_bringup ultra_leve_nav2_visual.launch.py
```

Terminal 1:

```bash
ros2 launch curso_ros2_bringup ultra_leve_nav2_mock.launch.py
```

Terminal 2:

```bash
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0
```
