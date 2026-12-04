resource "aws_eip" "cloud_platform_eip" {

  domain = "vpc"

  tags = {
    Name = "cloud-platform-eip"
  }
}

resource "aws_eip_association" "cloud_platform_eip_assoc" {

  instance_id   = aws_instance.cloud_platform.id
  allocation_id = aws_eip.cloud_platform_eip.id
}