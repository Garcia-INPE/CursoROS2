#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
# Permite executar com ou sem RViz via variavel de ambiente.
USE_RVIZ="${USE_RVIZ:-true}"

cleanup() {
  # Fecha o launch iniciado por este script para nao deixar processos em segundo plano.
  if [[ -n "${VISUAL_PID:-}" ]] && kill -0 "${VISUAL_PID}" 2>/dev/null; then
    kill "${VISUAL_PID}" 2>/dev/null || true
    wait "${VISUAL_PID}" 2>/dev/null || true
  fi
}

trap cleanup EXIT INT TERM

cd "${WS_DIR}"

# O setup do ROS pode acessar variaveis nao definidas; nounset e desativado temporariamente.
set +u
source /opt/ros/kilted/setup.bash
set -u

# Garante que os artefatos do workspace existem antes de executar os launches.
if [[ ! -f "install/setup.bash" ]]; then
  echo "[ERRO] install/setup.bash nao encontrado. Rode colcon build antes." >&2
  exit 1
fi

# Bloqueia execucao quando outro servidor ja responde em /navigate_to_pose.
set +u
source install/setup.bash
set -u

if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  echo "[ERRO] Ja existe um servidor em /navigate_to_pose." >&2
  echo "[ERRO] Feche o Nav2 real ou outro mock antes de rodar este script." >&2
  exit 1
fi

echo "[INFO] Subindo modo visual (mock + RViz2, use_rviz=${USE_RVIZ})..."
# use_rviz=true abre a interface; false mantem apenas o fluxo de backend.
ros2 launch curso_ros2_bringup ultra_leve_nav2_visual.launch.py use_rviz:="${USE_RVIZ}" > /tmp/curso_ros2_ultra_leve_visual.log 2>&1 &
VISUAL_PID=$!

for _ in {1..30}; do
  if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
    break
  fi
  sleep 1
done

if ! ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  # Em falha de subida da action, imprime o final do log para analise.
  echo "[ERRO] action /navigate_to_pose nao ficou disponivel." >&2
  echo "[INFO] Ultimas linhas do log visual:" >&2
  tail -n 80 /tmp/curso_ros2_ultra_leve_visual.log >&2 || true
  exit 1
fi

echo "[INFO] Rodando Aula 08 (missao A -> foto -> B -> foto -> dock)..."
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0 > /tmp/curso_ros2_aula08.log 2>&1

if ! grep -q "Missao concluida com retorno ao dock" /tmp/curso_ros2_aula08.log; then
  echo "[ERRO] Aula 08 nao concluiu a missao com sucesso." >&2
  echo "[INFO] Ultimas linhas do log da Aula 08:" >&2
  tail -n 80 /tmp/curso_ros2_aula08.log >&2 || true
  exit 1
fi

echo "[OK] Demonstracao ultra leve com RViz2 concluida."