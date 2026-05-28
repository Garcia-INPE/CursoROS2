# Modo Ultra Leve - Missao Simples

Objetivo: permitir que toda a turma execute a missao A -> foto -> B -> foto -> dock
mesmo em maquinas modestas, sem simulacao 3D.

Pre-condicao operacional: deve existir apenas um servidor para
`/navigate_to_pose` durante a demonstracao (o script valida isso).

## Como funciona

Este modo sobe um servidor mock da action `navigate_to_pose`.
O node da Aula 08 executa a missao completa, incluindo regra de bateria baixa.

Importante: este modo e didatico e nao substitui validacao final com Nav2 real.

## Pre-requisito

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build
source install/setup.bash
```

## Execucao com 1 comando (recomendado para instrutor)

```bash
cd <root-dir>/ros2_ws
chmod +x scripts/demo_ultra_leve_nav2.sh
./scripts/demo_ultra_leve_nav2.sh
```

O script sobe o mock, valida a action `/navigate_to_pose` e roda a Aula 08
automaticamente.

## Execucao com visualizacao leve no RViz2 (Opcao 1)

```bash
cd <root-dir>/ros2_ws
chmod +x scripts/demo_ultra_leve_nav2_rviz.sh
./scripts/demo_ultra_leve_nav2_rviz.sh
```

Esse fluxo sobe o modo visual leve (mock + RViz2), publica estado em
`/ultra_leve/current_pose` e trilha em `/ultra_leve/path`, e depois executa
a Aula 08.

Ambiente sem interface grafica (teste/headless):

```bash
USE_RVIZ=false ./scripts/demo_ultra_leve_nav2_rviz.sh
```

## Execucao com auditoria de turma (logs por data)

```bash
cd <root-dir>/ros2_ws
chmod +x scripts/demo_ultra_leve_nav2_auditoria.sh
./scripts/demo_ultra_leve_nav2_auditoria.sh
```

Modos disponiveis:

```bash
MODE=rviz ./scripts/demo_ultra_leve_nav2_auditoria.sh
MODE=headless ./scripts/demo_ultra_leve_nav2_auditoria.sh
MODE=basic ./scripts/demo_ultra_leve_nav2_auditoria.sh
```

Os logs ficam em `ros2_ws/logs/auditoria_ultra_leve/<data_hora>/` com:
`00_resumo.txt`, `01_mock_visual.log`, `03_aula08.log`.

Se quiser abrir so o visualizador e rodar a missao manualmente:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
ros2 launch curso_ros2_bringup ultra_leve_nav2_visual.launch.py
```

## Execucao em sala

Terminal 1 - subir servidor mock:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
ros2 launch curso_ros2_bringup ultra_leve_nav2_mock.launch.py
```

Terminal 2 - Aula 08 (missao completa):

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0
```

## Criterio de aceite

1. Objeto A e objeto B devem gerar eventos de foto simulada.
2. Com bateria baixa, a missao deve retornar ao dock para carregar e retomar.
3. Missao deve terminar no dock com status DONE.

## Ajuste de velocidade do mock

```bash
ros2 launch curso_ros2_bringup ultra_leve_nav2_mock.launch.py step_delay_s:=0.1 steps:=5
```
