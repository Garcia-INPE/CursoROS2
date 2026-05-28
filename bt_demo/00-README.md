# Behavior Tree Demo - Missao A/B/Dock

Esta pasta mostra uma versao separada da missao atual usando uma abordagem de Behavior Tree.

## Informacoes rapidas

- Escopo: demonstracao isolada da missao A -> B -> dock
- Tecnologia: Python puro (sem dependencias do restante do curso)
- Arquivo principal: `mission_bt_demo.py`

A ideia aqui nao e substituir o curso existente, mas visualizar como a logica de controle ficaria mais modular:

- checar bateria
- ir para o objeto A
- tirar foto A
- ir para o objeto B
- tirar foto B
- ir para o dock
- carregar e retomar se necessario

## Como executar

```bash
cd <root-dir>/bt_demo
python3 mission_bt_demo.py
```

## Observacao

Este demo e independente do restante do curso e nao altera os arquivos atuais.

## O que esta incluido

- uma implementacao minimalista de Behavior Tree em Python puro
- nos de condicao, sequencia, seletor e acao
- simulacao do estado da bateria
- simulacao das metas A, B e dock
- simulacao de captura de foto

