#!/bin/bash

apt update -y
apt install -y docker.io git

systemctl enable docker
systemctl start docker

cd /home/ubuntu

git clone https://github.com/sharooshan/cloud-automation-platform.git

cd cloud-automation-platform/docker

docker build -t cloud-platform .

docker run -d \
  --restart always \
  --name cloud-platform \
  -p 5000:5000 \
  cloud-platform