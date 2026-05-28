# Requisitos de Maquina - Trilha Nav2 Ultra Leve

## Perfil de uso

Este curso usa ROS 2, RViz2 e Nav2 como base da trilha atual.
O requisito muda conforme carga:

- Basico: codigos de no e testes sem simulacao pesada
- Padrao do curso: RViz2 + Nav2 + mapa estatico

## Requisitos minimos (funciona, com limites)

- CPU: 4 nucleos (Intel i5 8a gen / Ryzen 5 2a gen ou equivalente)
- RAM: 8 GB (12 GB recomendado para melhor fluidez)
- GPU: integrada recente ou dedicada basica com OpenGL 4.1+
- Disco: SSD com 30 GB livres
- SO: Ubuntu 24.04 LTS 64-bit

## Requisitos recomendados (fluido para aula)

- CPU: 6 a 8 nucleos (Intel i7 10a gen+ / Ryzen 7 3a gen+)
- RAM: 16 GB
- GPU: integrada moderna ja atende (dGPU opcional)
- VRAM: 2 GB+ (se houver GPU dedicada)
- Disco: SSD NVMe com 50 GB livres
- SO: Ubuntu 24.04 LTS 64-bit

## Requisitos para instrutor (turma ao vivo + demos)

- CPU: 8 nucleos ou mais
- RAM: 16 GB ou 32 GB
- GPU: integrada moderna ou dedicada intermediaria
- Disco: NVMe com 80 GB livres
- Monitor: 2 telas recomendadas

## Dependencias de software

- ROS 2 Kilted Desktop
- nav2
- colcon
- vcs
- rosdep

### Dependencia opcional

- Nenhuma para a trilha atual simplificada.

## Memoria esperada para Nav2

Valores tipicos em Ubuntu 24.04 com ROS 2 Kilted, variando com mapa, costmaps e plugins.

- Nav2 (planner + controller + bt_navigator + recoveries): 350 MB a 900 MB
- AMCL + map_server: 120 MB a 300 MB
- RViz2 com visualizacoes de mapa/caminho/TF: 350 MB a 900 MB
- Total comum (Nav2 + AMCL/map_server + RViz2): 900 MB a 2.1 GB

Margem pratica para aluno: reservar 4 GB livres para ROS 2 + ferramentas da aula.

## Rede e infraestrutura

- Internet estavel para instalacao inicial
- Permissao de sudo para setup
- Firewall sem bloquear trafego local DDS (durante laboratorio)

## Validacao rapida da maquina

1. Abrir RViz2 sem travar.
2. Executar um no pub/sub por 5 minutos sem queda.
3. Rodar Nav2 em mapa pequeno com 3 waypoints.
4. Confirmar uso de RAM abaixo do limite da maquina durante a navegacao.

## Dicas de desempenho

- Fechar apps pesados durante navegacao.
- Usar SSD e evitar swap alto.
- Em notebooks, usar perfil de energia em desempenho.

## Conteudos avancados planejados (proxima etapa)

1. Gazebo para simulacao fisica de cenarios mais complexos.
2. LIDAR e tuning de costmaps com obstaculos.
3. TF2 avancado e localizacao com sensores adicionais.
