script: |
  mkdir -p /opt/cloud-automation-platform

  cd /opt/cloud-automation-platform

  if [ ! -d .git ]; then
    git clone https://github.com/sharooshan/cloud-automation-platform.git .
  else
    git pull origin main
  fi

  cd docker

  docker compose down || true

  docker compose up -d --build

  docker ps