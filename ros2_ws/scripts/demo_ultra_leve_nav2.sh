#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

cleanup() {
  # Garante limpeza do processo mock ao sair do script.
  if [[ -n "${MOCK_PID:-}" ]] && kill -0 "${MOCK_PID}" 2>/dev/null; then
    kill "${MOCK_PID}" 2>/dev/null || true
    wait "${MOCK_PID}" 2>/dev/null || true
  fi
}

trap cleanup EXIT INT TERM

cd "${WS_DIR}"

# O setup do ROS pode acessar variaveis nao definidas; por isso o nounset e desativado aqui.
set +u
source /opt/ros/kilted/setup.bash
set -u

# Sem install/setup.bash, os executaveis da aula nao estao disponiveis.
if [[ ! -f "install/setup.bash" ]]; then
  echo "[ERRO] install/setup.bash nao encontrado. Rode colcon build antes." >&2
  exit 1
fi

# Evita duas fontes respondendo para /navigate_to_pose ao mesmo tempo.
set +u
source install/setup.bash
set -u

if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  echo "[ERRO] Ja existe um servidor em /navigate_to_pose." >&2
  echo "[ERRO] Feche o Nav2 real ou outro mock antes de rodar este script." >&2
  exit 1
fi

echo "[INFO] Subindo mock NavigateToPose..."
# Guarda o log em /tmp para facilitar troubleshooting sem poluir a saida principal.
ros2 launch curso_ros2_bringup ultra_leve_nav2_mock.launch.py > /tmp/curso_ros2_ultra_leve_mock.log 2>&1 &
MOCK_PID=$!

for _ in {1..30}; do
  if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
    break
  fi
  sleep 1
done

if ! ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  # Se a action nao subir, mostra o trecho final do log para diagnostico rapido.
  echo "[ERRO] action /navigate_to_pose nao ficou disponivel." >&2
  echo "[INFO] Ultimas linhas do log do mock:" >&2
  tail -n 50 /tmp/curso_ros2_ultra_leve_mock.log >&2 || true
  exit 1
fi

echo "[INFO] Rodando Aula 08 (missao A -> foto -> B -> foto -> dock)..."
# battery_start_pct permite forcar teste de retorno ao dock por bateria baixa.
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0 > /tmp/curso_ros2_aula08.log 2>&1

if ! grep -q "Missao concluida com retorno ao dock" /tmp/curso_ros2_aula08.log; then
  echo "[ERRO] Aula 08 nao concluiu a missao com sucesso." >&2
  echo "[INFO] Ultimas linhas do log da Aula 08:" >&2
  tail -n 80 /tmp/curso_ros2_aula08.log >&2 || true
  exit 1
fi

echo "[OK] Demonstracao ultra leve concluida com sucesso."