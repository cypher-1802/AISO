data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }
}

module "vpc" {
  source   = "../modules/vpc-secure"
  vpc_cidr = "10.0.0.0/16"
}

module "zero_trust" {
  source           = "../modules/zero-trust"
  vpc_id           = module.vpc.vpc_id
  allowed_ssh_cidr = "0.0.0.0/0"
}

module "iam" {
  source    = "../modules/iam-secure"
  role_name = "aiso-secure-role"
}

resource "aws_iam_instance_profile" "ec2_profile" {
  name = "aiso-instance-profile"
  role = module.iam.role_name
}

module "ec2" {
  source            = "../modules/ec2-secure"
  ami_id            = data.aws_ami.amazon_linux.id
  subnet_id         = module.zero_trust.private_subnet_id
  security_group_id = module.zero_trust.private_sg_id
  instance_profile  = aws_iam_instance_profile.ec2_profile.name
}

resource "aws_instance" "bastion" {
  ami                    = data.aws_ami.amazon_linux.id
  instance_type          = "t3.micro"
  subnet_id              = module.zero_trust.bastion_subnet_id
  vpc_security_group_ids = [module.zero_trust.bastion_sg_id]
  associate_public_ip_address = true
}
