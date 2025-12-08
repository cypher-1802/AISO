def enforce_policies(prompt: str):
    return """
resource "aws_instance" "secure_vm" {
  ami           = data.aws_ami.amazon_linux.id
  instance_type = "t3.micro"

  metadata_options {
    http_tokens = "required"
  }

  root_block_device {
    encrypted = true
  }
}
"""
