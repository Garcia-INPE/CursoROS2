#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WS_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
MODE="${MODE:-rviz}"
LOG_ROOT="${LOG_ROOT:-${WS_DIR}/logs/auditoria_ultra_leve}"
RUN_ID="$(date +%Y%m%d_%H%M%S)"
# Cada execucao recebe uma pasta propria com logs e resumo da rodada.
RUN_DIR="${LOG_ROOT}/${RUN_ID}"
VISUAL_LOG="${RUN_DIR}/01_mock_visual.log"
AULA08_LOG="${RUN_DIR}/03_aula08.log"
SUMMARY_LOG="${RUN_DIR}/00_resumo.txt"

cleanup() {
  # Encerra o mock iniciado por este script para manter o ambiente limpo.
  if [[ -n "${MOCK_PID:-}" ]] && kill -0 "${MOCK_PID}" 2>/dev/null; then
    kill "${MOCK_PID}" 2>/dev/null || true
    wait "${MOCK_PID}" 2>/dev/null || true
  fi
}

on_error() {
  # Em erro, registra orientacao e aponta o diretorio de auditoria.
  {
    echo "[ERRO] Demonstracao interrompida."
    echo "[ERRO] Consulte os logs em: ${RUN_DIR}"
  } | tee -a "${SUMMARY_LOG}" >&2

  if [[ -f "${VISUAL_LOG}" ]]; then
    echo "[INFO] Ultimas linhas do launch principal:" | tee -a "${SUMMARY_LOG}" >&2
    tail -n 50 "${VISUAL_LOG}" >&2 || true
  fi
}

trap cleanup EXIT INT TERM
trap on_error ERR

mkdir -p "${RUN_DIR}"

# Grava metadados da rodada (id, modo e horario) para rastreabilidade.
{
  echo "run_id=${RUN_ID}"
  echo "run_dir=${RUN_DIR}"
  echo "mode=${MODE}"
  echo "started_at=$(date -Iseconds)"
} | tee "${SUMMARY_LOG}"

cd "${WS_DIR}"

# O setup do ROS pode acessar variaveis nao definidas; desativamos nounset nesse trecho.
set +u
source /opt/ros/kilted/setup.bash
set -u

# Sem install/setup.bash, os nodes e launches do curso nao ficam disponiveis.
if [[ ! -f "install/setup.bash" ]]; then
  echo "[ERRO] install/setup.bash nao encontrado. Rode colcon build antes." | tee -a "${SUMMARY_LOG}" >&2
  exit 1
fi

# Impede concorrencia com outro servidor em /navigate_to_pose.
set +u
source install/setup.bash
set -u

if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  echo "[ERRO] Ja existe um servidor em /navigate_to_pose." | tee -a "${SUMMARY_LOG}" >&2
  echo "[ERRO] Feche o Nav2 real ou outro mock antes de rodar este script." | tee -a "${SUMMARY_LOG}" >&2
  exit 1
fi

case "${MODE}" in
  basic)
    # Modo mais leve: sobe apenas o mock, sem RViz.
    echo "[INFO] Modo basic: mock sem RViz2." | tee -a "${SUMMARY_LOG}"
    ros2 launch curso_ros2_bringup ultra_leve_nav2_mock.launch.py > "${VISUAL_LOG}" 2>&1 &
    ;;
  rviz)
    # Modo recomendado em sala: mock + RViz para visualizacao.
    echo "[INFO] Modo rviz: mock + RViz2." | tee -a "${SUMMARY_LOG}"
    ros2 launch curso_ros2_bringup ultra_leve_nav2_visual.launch.py use_rviz:=true > "${VISUAL_LOG}" 2>&1 &
    ;;
  headless)
    # Mesmo launch visual, mas sem abrir janela grafica (headless).
    echo "[INFO] Modo headless: mock sem janela RViz2." | tee -a "${SUMMARY_LOG}"
    ros2 launch curso_ros2_bringup ultra_leve_nav2_visual.launch.py use_rviz:=false > "${VISUAL_LOG}" 2>&1 &
    ;;
  *)
    echo "[ERRO] MODE invalido: ${MODE}. Use basic, rviz ou headless." | tee -a "${SUMMARY_LOG}" >&2
    exit 1
    ;;
esac

MOCK_PID=$!

for _ in {1..30}; do
  if ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
    break
  fi
  sleep 1
done

if ! ros2 action list 2>/dev/null | grep -q '^/navigate_to_pose$'; then
  # Se o servidor nao subir, mostra o final do log do launch antes de abortar.
  echo "[ERRO] action /navigate_to_pose nao ficou disponivel." | tee -a "${SUMMARY_LOG}" >&2
  tail -n 50 "${VISUAL_LOG}" >&2 || true
  exit 1
fi

echo "[INFO] Rodando Aula 08 (missao completa)..." | tee -a "${SUMMARY_LOG}"
ros2 launch curso_ros2_bringup aula08.launch.py battery_start_pct:=35.0 battery_low_pct:=30.0 battery_resume_pct:=90.0 2>&1 | tee "${AULA08_LOG}"

if ! grep -q "Missao concluida com retorno ao dock" "${AULA08_LOG}"; then
  echo "[ERRO] Aula 08 nao concluiu a missao com sucesso." | tee -a "${SUMMARY_LOG}" >&2
  exit 1
fi

echo "finished_at=$(date -Iseconds)" | tee -a "${SUMMARY_LOG}"
echo "[OK] Demonstracao concluida. Logs salvos em ${RUN_DIR}" | tee -a "${SUMMARY_LOG}"