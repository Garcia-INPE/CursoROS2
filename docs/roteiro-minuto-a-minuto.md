# Roteiro Minuto a Minuto - Instrutor

Este documento e editavel e serve como guia de conducão em sala.

## Aula 01 - Setup e Pub/Sub (4h)

- 00:00-00:10: abertura, objetivos da aula e criterios de aceite.
- 00:10-00:30: check de ambiente (ROS 2, terminal, dependencias).
- 00:30-00:50: visao de node, topic e message.
- 00:50-01:30: codar publisher em `rclpy`.
- 01:30-02:00: codar subscriber em `rclpy`.
- 02:00-02:10: pausa.
- 02:10-02:50: parametros de taxa no publisher.
- 02:50-03:20: debug com `ros2 topic list/echo/hz`.
- 03:20-03:50: desafio: mudar frequencia sem alterar codigo.
- 03:50-04:00: fechamento e checklist.

## Aula 02 - Servicos e Acoes (4h)

- 00:00-00:15: retomada e objetivo da aula.
- 00:15-00:45: diferenca entre topic, service e action.
- 00:45-01:30: implementar service server/client.
- 01:30-02:10: implementar action server/client.
- 02:10-02:20: pausa.
- 02:20-03:00: feedback e cancelamento de goal.
- 03:00-03:40: troubleshooting de timeout e disponibilidade.
- 03:40-04:00: mini avaliacao pratica.

## Aula 03 - Launch, Parametros e Logs (4h)

- 00:00-00:20: objetivo da aula e arquitetura.
- 00:20-01:00: launch files basicos.
- 01:00-01:40: parametros via YAML e CLI.
- 01:40-02:10: logs, niveis e padrao de observabilidade.
- 02:10-02:20: pausa.
- 02:20-03:10: modo simulacao x modo execucao.
- 03:10-03:45: diagnostico orientado a evidencia.
- 03:45-04:00: checklist e conclusoes.

## Aula 04 - Navegacao por Metas (4h)

- 00:00-00:20: conceito de meta e fluxo simplificado de navegacao.
- 00:20-01:10: cliente de action e envio de meta unica.
- 01:10-01:50: leitura de feedback e resultado da action.
- 01:50-02:10: pausa.
- 02:10-02:50: exercicio guiado com alteracao de metas.
- 02:50-03:30: troubleshooting de action indisponivel/rejeitada.
- 03:30-04:00: avaliacao por checklist da navegacao.

## Aula 05 - Bateria e Alertas (4h)

- 00:00-00:20: topico /battery_level e unidades em percentual.
- 00:20-01:10: no monitor com histerese low/high.
- 01:10-01:50: alertas BATTERY_LOW e BATTERY_OK.
- 01:50-02:10: pausa.
- 02:10-03:00: ajustes de threshold para cenarios de descarga.
- 03:00-03:40: validacao de comportamento com logs e topicos.
- 03:40-04:00: recap tecnico.

## Aula 06 - Nav2 Basico (4h)

- 00:00-00:20: setup do ambiente e comando unico ./scripts/demo_ultra_leve_nav2_rviz.sh.
- 00:20-01:10: primeira meta para o objeto A.
- 01:10-01:50: leitura de feedback e criterio de chegada.
- 01:50-02:10: pausa.
- 02:10-03:00: repetir com meta alternativa para fixacao.
- 03:00-03:40: medicao de tempo e taxa de sucesso no modo ultra leve.
- 03:40-04:00: checkpoint da semana.

## Aula 07 - Sequencia de Metas (4h)

- 00:00-00:20: pipeline de navegacao com metas sequenciais.
- 00:20-01:10: envio de objeto A e objeto B via action.
- 01:10-01:50: pausa.
- 01:50-02:40: eventos de missao e validacao de progresso.
- 02:40-03:20: criterios de recuperacao sem adicionar LIDAR.
- 03:20-04:00: criterios de aceite da missao.

## Aula 08 - Projeto Final (4h)

- 00:00-00:20: briefing do cenario A -> foto -> B -> foto -> dock.
- 00:20-01:40: implementacao por equipes da maquina de estados.
- 01:40-02:00: pausa.
- 02:00-03:00: testes de bateria baixa e retorno ao dock.
- 03:00-03:40: demonstracoes.
- 03:40-04:00: feedback tecnico e encerramento.

## Checklist rapido do instrutor

1. Antes da aula: validar ROS 2, RViz2 e Nav2.
2. Durante a aula: registrar erros comuns para debrief.
3. Fechamento: confirmar criterio de aceite da aula.

## Conteudos avancados planejados (proxima etapa)

1. TF2 avancado e arvore de frames completa.
2. LIDAR e evitacao de obstaculos.
3. Gazebo para simulacao fisica em cenarios de maior complexidade.
4. Tuning avancado de navegacao com sensores reais.
