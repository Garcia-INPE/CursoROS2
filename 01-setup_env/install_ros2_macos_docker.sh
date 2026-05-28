#!/usr/bin/env bash

# Evita que o script continue após falhas
set -euo pipefail

# Script de setup para usar ROS 2 via Docker no macOS.
# Imagem oficial ROS no Docker Hub: https://hub.docker.com/_/ros
# Exemplo de tag usada aqui: ros:kilted-ros-base

ROS_DOCKER_IMAGE="${ROS_DOCKER_IMAGE:-ros:kilted-ros-base}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/../.." && pwd)"
WORKSPACE_DIR="${WORKSPACE_DIR:-$ROOT_DIR}"
CONTAINER_NAME="${CONTAINER_NAME:-curso_ros2}"

echo "[1/4] Instalando Docker Desktop"
if command -v brew >/dev/null 2>&1; then
  brew install --cask docker
else
  echo "Homebrew nao encontrado. Instale Docker Desktop em:"
  echo "  https://www.docker.com/products/docker-desktop/"
  exit 1
fi

echo "[2/4] Abrindo Docker Desktop"
open -a Docker || true
cat <<'EOF'
Aguarde o Docker Desktop iniciar completamente (status Running).
Se preferir, valide com: docker info
EOF

echo "[3/4] Baixando imagem ROS 2 do container"
echo "Fonte da imagem: https://hub.docker.com/_/ros"
docker pull "$ROS_DOCKER_IMAGE"

echo "[4/4] Criando script helper de execucao"
mkdir -p "$WORKSPACE_DIR"
HELPER_SCRIPT="$WORKSPACE_DIR/start_ros2_docker.sh"
cat > "$HELPER_SCRIPT" <<EOF
#!/usr/bin/env bash
set -euo pipefail

docker run --rm -it \\
  --name ${CONTAINER_NAME} \\
  --net=host \\
  -v "${WORKSPACE_DIR}:/work" \\
  -w /work \\
  ${ROS_DOCKER_IMAGE} \\
  bash
EOF
chmod +x "$HELPER_SCRIPT"

echo "Setup concluido."
echo "Para abrir o ambiente ROS 2 no Docker:"
echo "  $HELPER_SCRIPT"
