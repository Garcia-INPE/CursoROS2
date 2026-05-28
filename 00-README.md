# Treinamento Pratico de ROS 2 (Kilted)

Este workspace contem o material completo de um curso pratico de ROS 2.

## Informacoes rapidas

- apresentacao editavel
- cronologia detalhada do curso
- requisitos de maquina para trilha Nav2 ultra leve
- script base de instalacao
- codigos Python por aula (Aula 01 ate Aula 08)
- pacotes ROS 2 prontos para `ros2 run` e `ros2 launch`

## Estrutura

- `docs/`: apresentacao, cronologia, requisitos de maquina, roteiro minuto a minuto
- `01-setup_env/`: instalacao base do ambiente
- `lessons/aula01...aula08/`: exemplos Python por aula
- `ros2_ws/src/curso_ros2_nodes/`: pacote com os nos Python
- `ros2_ws/src/curso_ros2_bringup/`: pacote com launch files por aula

## Publico-alvo

- Engenharia, automacao, mecatronica, software embarcado
- Conhecimento basico de Python e Linux

## Stack recomendada

- Ubuntu 24.04 LTS
- ROS 2 Kilted
- RViz2
- Python 3.12

## Como usar este material

1. Leia os requisitos em `docs/requisitos-maquina.md`.
2. Siga o setup em `01-setup_env/install_ros2_ubuntu2404_nativo.sh`.
3. Abra `docs/apresentacao.md` para conduzir a aula.
4. Siga `docs/cronologia-curso.md` e `docs/roteiro-minuto-a-minuto.md` para conduzir as aulas.
5. Entre em `ros2_ws`, faca build e execute os nos com `ros2 run`/`ros2 launch`.
6. Para as Aulas 06 e 07 sem simulador 3D, use `docs/lab-aula06-aula07-nav2-only.md`.
7. Para modo ultra leve da trilha principal, use `docs/modo-ultra-leve-nav2.md`.

## Perfil padrao do curso

- Trilha principal: simulacao simples de missao A -> foto -> B -> foto -> docking
- Controle de bateria durante o percurso, com retorno ao dock quando baixo
- Sem dependencia de TF2 avancado e sem LIDAR nas aulas praticas centrais

## Conteudos avancados planejados (proxima etapa)

Os itens abaixo ficam registrados para implementacao futura, fora da etapa
atual simplificada do curso:

1. TF2 avancado (arvore completa map/odom/base_link/sensores)
2. LIDAR e evitacao de obstaculos com costmap
3. Gazebo para simulacao fisica mais completa
4. Integracao com localizacao e sensores adicionais

## Build e execucao do workspace ROS 2

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build
source install/setup.bash
```

Exemplos:

```bash
ros2 run curso_ros2_nodes aula01_subscriber
ros2 run curso_ros2_nodes aula01_publisher
```

```bash
ros2 launch curso_ros2_bringup aula01.launch.py
```

## Observacao

Os scripts em `lessons/` continuam como referencia didatica, e a versao
empacotada para aula esta em `ros2_ws/src/`.
