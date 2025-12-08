resource "aws_instance" "this" {
  ami                    = var.ami_id
  instance_type          = "t3.micro"
  subnet_id              = var.subnet_id
  vpc_security_group_ids = [var.security_group_id]
  iam_instance_profile   = var.instance_profile

  metadata_options {
    http_tokens = "required"
  }

  root_block_device {
    encrypted = true
  }
}
