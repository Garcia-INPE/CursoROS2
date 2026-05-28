#requires -Version 5.1
$ErrorActionPreference = 'Stop'

# Script de setup para usar ROS 2 via Docker no Windows.
# Imagem oficial ROS no Docker Hub: https://hub.docker.com/_/ros
# Exemplo de tag usada aqui: ros:kilted-ros-base

$ROS_DOCKER_IMAGE = if ($env:ROS_DOCKER_IMAGE) { $env:ROS_DOCKER_IMAGE } else { 'ros:kilted-ros-base' }
$WorkspaceDir = if ($env:WORKSPACE_DIR) { $env:WORKSPACE_DIR } else { (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path }
$ContainerName = if ($env:CONTAINER_NAME) { $env:CONTAINER_NAME } else { 'curso_ros2' }

Write-Host '[1/4] Instalando Docker Desktop (winget)'
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
  throw 'winget nao encontrado. Instale o App Installer da Microsoft Store e tente novamente.'
}

# Instala ou atualiza Docker Desktop.
winget install -e --id Docker.DockerDesktop --accept-source-agreements --accept-package-agreements | Out-Host

Write-Host '[2/4] Verificando CLI Docker'
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
  Write-Host 'Docker CLI nao encontrado no PATH. Reinicie o terminal apos abrir o Docker Desktop.'
  exit 1
}

Write-Host '[3/4] Baixando imagem ROS 2 do container'
Write-Host 'Fonte da imagem: https://hub.docker.com/_/ros'
docker pull $ROS_DOCKER_IMAGE

Write-Host '[4/4] Criando script helper de execucao'
New-Item -ItemType Directory -Force -Path $WorkspaceDir | Out-Null

$helperScript = Join-Path $WorkspaceDir 'start_ros2_docker.ps1'
$helperContent = @"
`$ErrorActionPreference = 'Stop'
docker run --rm -it `
  --name $ContainerName `
  --net=host `
  -v ${WorkspaceDir}:/work `
  -w /work `
  $ROS_DOCKER_IMAGE `
  bash
"@
Set-Content -Path $helperScript -Value $helperContent -Encoding UTF8

Write-Host 'Setup concluido.'
Write-Host "Para abrir o ambiente ROS 2 no Docker: $helperScript"
Write-Host 'Se o Docker Desktop acabou de instalar, abra-o e aguarde ficar Running antes de executar o script auxiliar (helper).'
