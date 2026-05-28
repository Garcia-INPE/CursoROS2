# Roteiro de Ministracao do Curso (Versao Simplificada)

Objetivo: conduzir o curso de forma pratica, com foco em missao A -> foto -> B -> foto -> dock, incluindo controle de bateria, e reduzir tempo de aula com preparacao antecipada.

## 1. Atividades Pre-Curso (recomendado)

### 1.1 Preparacao de ambiente (instrutor e alunos)

1. Confirmar Ubuntu 24.04 atualizado.
2. Instalar ROS 2 Kilted e dependencias base.
3. Validar comandos essenciais: `ros2`, `colcon`, `python3`.
4. Clonar/copiar o material do curso para maquina local.

### 1.2 Setup tecnico antecipado (ganho de tempo)

1. Rodar script de setup:

```bash
cd <root-dir>
chmod +x 01-setup_env/install_ros2_ubuntu2404_nativo.sh
./01-setup_env/install_ros2_ubuntu2404_nativo.sh
```

2. Compilar workspace antes da primeira aula:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build
source install/setup.bash
```

3. Validar demo principal no modo simplificado:

```bash
chmod +x scripts/demo_ultra_leve_nav2.sh
./scripts/demo_ultra_leve_nav2.sh
```

4. Verificar evidencias geradas:
- logs da execucao
- arquivos em `ros2_ws/sim_photos`

### 1.3 Checklist pre-aula do instrutor

1. Abrir terminais com setup ja carregado.
2. Deixar comandos de fallback prontos (build, restart demo).
3. Confirmar que nao ha servidor residual em `navigate_to_pose`.
4. Preparar plano B: modo headless (`USE_RVIZ=false`).

---

## 2. Roadmap de Aulas (8 encontros)

## Aula 1 - Setup e Pub/Sub

1. Objetivo: entender node, topic e fluxo publisher/subscriber.
2. Pratica: executar publisher e subscriber.
3. Evidencia: mensagens recebidas com taxa ajustada por parametro.

## Aula 2 - Servicos e Acoes

1. Objetivo: diferenciar topic, service e action.
2. Pratica: executar service e action com feedback.
3. Evidencia: chamada de servico e conclusao de goal.

## Aula 3 - Launch, Parametros e Logs

1. Objetivo: executar componentes por launch e parametros.
2. Pratica: alterar comportamento sem mudar codigo.
3. Evidencia: mudanca observada e registrada em logs.

## Aula 4 - Navegacao por Metas (simplificada)

1. Objetivo: enviar metas via `NavigateToPose`.
2. Pratica: rodar metas com diferentes coordenadas.
3. Evidencia: metas aceitas e concluidas.

## Aula 5 - Bateria e Alertas

1. Objetivo: entender thresholds low/high e histerese.
2. Pratica: simular eventos de bateria baixa/recuperada.
3. Evidencia: alertas e transicoes corretas.

## Aula 6 - Missao Parcial (Objeto A)

1. Objetivo: navegar ate A e registrar foto simulada.
2. Pratica: executar etapa A com logs.
3. Evidencia: arquivo de foto simulada do objeto A.

## Aula 7 - Missao Sequencial (A -> B)

1. Objetivo: executar sequencia com progresso observavel.
2. Pratica: completar A e B sem travamento.
3. Evidencia: eventos de missao e foto A/B.

## Aula 8 - Missao Completa (A -> B -> Dock com bateria)

1. Objetivo: consolidar fluxo completo com retorno por bateria baixa.
2. Pratica: rodar cenario com bateria inicial reduzida.
3. Evidencia: retorno ao dock para carga, retomada e status DONE.

---

## 3. Operacao Rapida em Sala

1. Inicio de aula:

```bash
cd <root-dir>/ros2_ws
source /opt/ros/kilted/setup.bash
source install/setup.bash
```

2. Execucao principal:

```bash
./scripts/demo_ultra_leve_nav2.sh
```

3. Sem interface grafica:

```bash
USE_RVIZ=false ./scripts/demo_ultra_leve_nav2_rviz.sh
```

4. Auditoria com logs por turma:

```bash
MODE=headless ./scripts/demo_ultra_leve_nav2_auditoria.sh
```

---

## 4. Troubleshooting Essencial

1. Action nao aparece:
- verificar `ros2 action list`

2. Goal rejeitado:
- verificar servidor `navigate_to_pose` e localizacao ativa

3. Timeout ou comportamento inconsistente:
- verificar nodes ativos e clock

4. Conflito de servidor residual:
- encerrar processos mock antigos antes de nova rodada

---

## 5. Pos-Curso (opcional)

1. Consolidar checklist de erros comuns da turma.
2. Registrar melhorias para a proxima edicao.
3. Separar backlog de conteudos avancados planejados:
- TF2 avancado
- LIDAR e evitacao de obstaculos
- Gazebo para simulacao fisica
- localizacao e fusao de sensores
