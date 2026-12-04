#!/bin/bash

apt update -y

apt install -y \
docker.io \
git \
nginx

systemctl enable docker
systemctl start docker

cd /home/ubuntu

git clone https://github.com/sharooshan/cloud-automation-platform.git

cd /home/ubuntu/cloud-automation-platform/docker

docker build -t cloud-platform .

docker run -d \
  --restart always \
  --name cloud-platform \
  -p 5000:5000 \
  cloud-platform

cat > /etc/nginx/sites-available/default << 'EOF'
server {
    listen 80;

    location / {
        proxy_pass http://127.0.0.1:5000;

        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

systemctl restart nginx
systemctl enable nginx