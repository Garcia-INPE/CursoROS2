# Laboratorio Aulas 06, 07 e 08 - Nav2-only

Objetivo: executar navegacao no Nav2

## Pre-condicoes

1. ROS 2 Kilted instalado.
2. Workspace compilado em ros2_ws.
3. Stack Nav2 ativa no ambiente da aula (mapa estatico e localizacao).

## Aula 06 - Primeira meta no mapa

1. Preparar terminal:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
```

2. Rodar node da primeira meta:

```bash
ros2 launch curso_ros2_bringup aula06.launch.py goal_x:=1.0 goal_y:=0.0
```

3. Criterio de aceite:

- action navigate_to_pose responde e conclui a meta.
- robot (ou stack de navegacao) reporta chegada sem falha.

4. Variacao do exercicio:

- repetir para tres metas: (0.5, 0.5), (1.0, -0.5), (0.0, 0.0).

## Aula 07 - Missao por waypoints

1. Rodar cliente de waypoints:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
ros2 launch curso_ros2_bringup aula07.launch.py
```

2. Criterio de aceite:

- ao menos 4 de 5 waypoints concluidos.
- sem travamento do navigator.

3. Desafio de tuning:

- ajustar tolerancia de goal no Nav2 para reduzir oscilacao final.
- documentar impacto no tempo total da missao.

## Aula 08 - Missao completa com bateria

1. Rodar manager da missao completa:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0
```

2. Criterio de aceite:

- o robo chega proximo do objeto A e registra foto simulada.
- o robo chega proximo do objeto B e registra foto simulada.
- se a bateria ficar baixa durante percurso, retorna ao dock para carregar.
- ao final, encerra no dock com status DONE.

## Troubleshooting rapido

1. Se a action nao aparece, verificar: ros2 action list.
2. Se goal rejeitado, verificar se o servidor navigate_to_pose esta correto e se a localizacao esta ativa.
3. Se timeout, validar estado dos nos do Nav2 e clock.
