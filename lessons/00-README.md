# Guia de Execucao dos Codigos (Aulas 01-08)

Este README mostra os comandos diretos para executar cada aula em Python.

## Informacoes rapidas

- Requisito base: ROS 2 ativo no terminal
- Arquivos de aula: pasta `lessons/aulaXX_*`
- Foco: execucao rapida por script

## Pre-requisito

No terminal:

```bash
source /opt/ros/kilted/setup.bash
```

## Nota importante

Os scripts assumem topicos e acoes padrao (`/battery_level`, `/battery_alert`,
`/mission_status`, `/mission_event`, `navigate_to_pose`). Para uso em
laboratorio real, ajuste parametros, namespace e remap conforme o robo/simulador.

## Execucao rapida (modo script)

### Aula 01

Terminal 1:

```bash
python3 lessons/aula01_pub_sub/aula01_pub_sub.py --role sub
```

Terminal 2:

```bash
python3 lessons/aula01_pub_sub/aula01_pub_sub.py --role pub
```

### Aula 02

```bash
python3 lessons/aula02_servicos_acoes/aula02_services_actions.py
```

### Aula 03

```bash
python3 lessons/aula03_launch_parametros/aula03_parameters_logging.py
```

### Aula 04

```bash
python3 lessons/aula04_tf2/aula04_tf_broadcaster.py
```

### Aula 05

```bash
python3 lessons/aula05_sensores/aula05_safety_stop.py
```

### Aula 06

```bash
python3 lessons/aula06_nav2_basico/aula06_nav2_primeira_meta.py
```

### Aula 07

```bash
python3 lessons/aula07_nav2/aula07_nav2_waypoints.py
```

### Aula 08

```bash
python3 lessons/aula08_projeto_final/aula08_mission_manager.py
```

