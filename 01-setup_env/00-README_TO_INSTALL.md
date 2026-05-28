# Setup de Ambiente - Curso ROS 2

Instruções para instalação em cada sistema operacional.

## Informações importantes:

- 📌 Fonte oficial: [https://hub.docker.com/_/ros](https://hub.docker.com/_/ros)
- 📌 Tag da imagem usada neste projeto: `ros:kilted-ros-base`
- 📌 A imagem pode ser trocada por outra tag/versão redefinindo a variável `ROS_DOCKER_IMAGE` antes de executar o script de instalação correspondente ao seu sistema operacional.


## 1) Linux/Ubuntu (instalação nativa)
```bash
cd <root-dir>/01-setup_env
chmod +x install_ros2_ubuntu2404_nativo.sh
./install_ros2_ubuntu2404_nativo.sh
```
### Comandos pós-instalação:

```bash
# Para habilitar o uso do Docker sem sudo:

# Adicione o usuário atual ao grupo docker
# (gera erro de permission denied se não feito)
sudo usermod -aG docker $USER

# Para aplicar a mudança com novo login:
# - Faça logout/login para aplicar o grupo docker ou
# - Recarregue o grupo docker na sessão atual com:
newgrp docker

# Se aparecer "Cannot connect to the Docker daemon", inicie o serviço:
sudo systemctl status docker
sudo systemctl start docker

# Valida que o Docker funciona sem sudo
docker run --rm hello-world
```

## 2) Linux/Ubuntu via Docker
```bash
cd <root-dir>/01-setup_env
chmod +x install_ros2_ubuntu2404_docker.sh
./install_ros2_ubuntu2404_docker.sh
```

### Saída esperada: 

Criação do script auxiliar (helper) `start_ros2_docker.sh` na pasta do projeto.

### Comandos pós-instalação:

```bash
# Aguarde o Docker Desktop/Engine ficar pronto antes de executar o script auxiliar (helper)
# Se aparecer "Cannot connect to the Docker daemon", inicie o serviço abaixo
sudo systemctl status docker
sudo systemctl start docker

# Verifica se o daemon está acessível
docker info
```

## 3) Windows via Docker
```powershell
cd <root-dir>\01-setup_env
powershell -ExecutionPolicy Bypass -File .\install_ros2_windows_docker.ps1
```

### Saída esperada: 

Criação do script auxiliar (helper) `start_ros2_docker.ps1` na pasta do projeto.

Se ocorrer `winget não encontrado` durante a instalação, instale/atualize o App Installer pela Microsoft Store e abra novo terminal.

### Comandos pós-instalação:

```powershell
# Aguarde o Docker Desktop/Engine ficar pronto antes de executar o script auxiliar (helper)
# Se aparecer "docker não reconhecido" ou falha de conexão com o daemon,
# abra o Docker Desktop, aguarde status Running e reabra o PowerShell
docker info
```

### Verificação rápida:

```powershell
docker info
docker run --rm hello-world
```

## 4) macOS via Docker
```bash
cd <root-dir>/01-setup_env
chmod +x install_ros2_macos_docker.sh
./install_ros2_macos_docker.sh
```

### Saída esperada: 
Criação do script auxiliar (helper) `start_ros2_docker.sh` na pasta do projeto.

Se ocorrer `brew: command not found` durante a instalação, instale o Homebrew e execute o script novamente:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Comandos pós-instalação:

```bash
# Aguarde o Docker Desktop/Engine ficar pronto antes de executar o script auxiliar (helper)
# Se a CLI responder mas o daemon estiver indisponível, abra o Docker Desktop,
# aguarde status Running e rode "docker info" novamente
docker info
```

### Verificação rápida:

```bash
docker info
docker run --rm hello-world
```
