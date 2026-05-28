#!/usr/bin/env bash

# Evita que o script continue após falhas
set -euo pipefail

# Script de setup para usar ROS 2 via Docker no Ubuntu 24.04.
# Imagem oficial ROS no Docker Hub: https://hub.docker.com/_/ros
# Exemplo de tag usada aqui: ros:kilted-ros-base

ROS_DOCKER_IMAGE="${ROS_DOCKER_IMAGE:-ros:kilted-ros-base}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/../.." && pwd)"
WORKSPACE_DIR="${WORKSPACE_DIR:-$ROOT_DIR}"
CONTAINER_NAME="${CONTAINER_NAME:-curso_ros2}"

if [[ "${EUID}" -ne 0 ]]; then
  SUDO="sudo"
else
  SUDO=""
fi

echo "[1/5] Instalando Docker Engine (Ubuntu)"
$SUDO apt update
$SUDO apt install -y ca-certificates curl gnupg lsb-release
$SUDO install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | $SUDO gpg --dearmor -o /etc/apt/keyrings/docker.gpg
$SUDO chmod a+r /etc/apt/keyrings/docker.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
  | $SUDO tee /etc/apt/sources.list.d/docker.list > /dev/null

$SUDO apt update
$SUDO apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

echo "[2/5] Habilitando Docker"
$SUDO systemctl enable docker
$SUDO systemctl start docker

# Permite usar docker sem sudo apos novo login.
if id -nG "$USER" | grep -qw docker; then
  echo "Usuario $USER ja pertence ao grupo docker"
else
  $SUDO usermod -aG docker "$USER"
  echo "Usuario $USER adicionado ao grupo docker (faca logout/login para aplicar)."
fi

echo "[3/5] Baixando imagem ROS 2 do container"
echo "Fonte da imagem: https://hub.docker.com/_/ros"
$SUDO docker pull "$ROS_DOCKER_IMAGE"

echo "[4/5] Preparando pasta do projeto"
mkdir -p "$WORKSPACE_DIR"

# Cria script helper para subir o container com bind mount do projeto.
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

echo "[5/5] Setup concluido"
echo "Para abrir o ambiente ROS 2 no Docker:"
echo "  $HELPER_SCRIPT"
echo "Observacao: se for a primeira vez, abra novo terminal apos logout/login."
