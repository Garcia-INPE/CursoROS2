#!/usr/bin/env bash

# Evita que o script continue após falhas
set -euo pipefail

echo "[1/6] Atualizando sistema"
sudo apt update
# Pacotes basicos para adicionar repositorios e validar chaves GPG.
sudo apt install -y software-properties-common curl gnupg2 lsb-release ca-certificates

echo "[2/6] Adicionando repositorio ROS 2"
sudo add-apt-repository -y universe
# Configura chave e fonte APT para instalar pacotes oficiais do ROS 2.
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

echo "[3/6] Instalando ROS 2 Kilted desktop"
sudo apt update
sudo apt install -y ros-kilted-desktop

echo "[4/6] Instalando ferramentas de desenvolvimento"
# Ferramentas usadas no curso para build, dependencia e controle de fontes.
sudo apt install -y python3-colcon-common-extensions python3-rosdep python3-vcstool git

echo "[5/6] Instalando pacotes de navegacao (trilha padrao)"
# Necessario para executar os exemplos de navegacao
sudo apt install -y ros-kilted-nav2-bringup

echo "[6/6] Configurando ambiente"
# Adiciona o source no .bashrc para nao repetir configuracao em cada terminal.
if ! grep -q "source /opt/ros/kilted/setup.bash" "$HOME/.bashrc"; then
  echo "source /opt/ros/kilted/setup.bash" >> "$HOME/.bashrc"
fi

# Suprime aviso conhecido de deprecacao do pkg_resources no Ubuntu 24.04.
sudo env PYTHONWARNINGS=ignore::DeprecationWarning rosdep init || true
PYTHONWARNINGS=ignore::DeprecationWarning rosdep update

echo "Setup concluido. Reinicie o terminal e valide com: ros2 --version"
