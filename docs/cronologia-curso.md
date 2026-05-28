# Cronologia do Curso - ROS 2 Pratico

## Visao Macro

- Duracao total: 32h
- Formato: 8 aulas de 4h
- Cadencia sugerida: 2 aulas por semana (4 semanas)

## Semana 1

### Aula 01 - Setup e Pub/Sub

- 00:00-00:30: onboarding e ambiente
- 00:30-01:20: conceitos ROS 2 e nodes
- 01:20-02:20: pratica pub/sub
- 02:20-03:10: desafio com parametro de frequencia
- 03:10-04:00: revisao e troubleshooting

### Aula 02 - Servicos e Acoes

- 00:00-00:40: quando usar topico, servico ou acao
- 00:40-01:40: service server/client
- 01:40-02:50: action server/client com feedback
- 02:50-03:30: cancelamento e timeout
- 03:30-04:00: checkpoint tecnico

## Semana 2

### Aula 03 - Launch, Parametros e Logs

- 00:00-00:40: launch e composicao
- 00:40-01:40: parametros via arquivo
- 01:40-02:40: logs e diagnostico
- 02:40-03:30: modo sim e modo execucao
- 03:30-04:00: avaliacao rapida

### Aula 04 - Navegacao por Metas (fundamentos)

- 00:00-00:40: conceitos de meta e coordenadas simplificadas
- 00:40-01:40: envio de metas e retorno de status
- 01:40-02:40: visualizacao da trajetoria no RViz2
- 02:40-03:30: tratamento de falhas comuns da action
- 03:30-04:00: checklist

## Semana 3

### Aula 05 - Bateria e Estados de Missao

- 00:00-00:40: topico de bateria e histerese low/high
- 00:40-01:40: monitor de bateria e alertas
- 01:40-02:40: regras de retorno ao dock
- 02:40-03:30: tuning de thresholds de bateria
- 03:30-04:00: metricas

### Aula 06 - Nav2 Basico

- 00:00-00:30: preparo do ambiente ultra leve
- 00:30-01:30: cliente de primeira meta (objeto A)
- 01:30-02:40: leitura de feedback e criterio de chegada
- 02:40-03:30: avaliacao por tempo e sucesso de chegada
- 03:30-04:00: debrief

## Semana 4

### Aula 07 - Sequencia de Metas da Missao

- 00:00-00:40: envio de metas em sequencia
- 00:40-01:40: objeto A e objeto B como checkpoints
- 01:40-02:40: confirmacao de progresso por eventos
- 02:40-03:30: criterios de recuperacao sem aumentar complexidade
- 03:30-04:00: criterios de aceite

### Aula 08 - Projeto Final

- 00:00-00:30: briefing do cenario A -> foto -> B -> foto -> dock
- 00:30-02:00: implementacao da maquina de estados de missao
- 02:00-03:00: validacao tecnica da regra de bateria baixa
- 03:00-04:00: demonstracoes e feedback

## Entregas por Marco

1. Semana 1: no minimo 2 nos comunicando com parametro
2. Semana 2: launch com parametros e TF funcional
3. Semana 3: navegacao basica com Nav2
4. Semana 4: missao autonoma completa

## Conteudos avancados planejados (proxima etapa)

1. TF2 avancado e integracao completa de frames
2. LIDAR para evitacao de obstaculos e tuning de costmap
3. Gazebo para simulacao fisica e cenarios mais complexos
4. Sensores adicionais e localizacao mais robusta
