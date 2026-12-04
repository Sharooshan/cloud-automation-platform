output "public_ip" {
  value = aws_instance.cloud_platform.public_ip
}

output "elastic_ip" {
  value = aws_eip.cloud_platform_eip.public_ip
}

