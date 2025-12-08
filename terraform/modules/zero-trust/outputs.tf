output "private_subnet_id" {
  value = aws_subnet.private.id
}
output "bastion_subnet_id" {
  value = aws_subnet.bastion.id
}
output "bastion_sg_id" {
  value = aws_security_group.bastion_sg.id
}
output "private_sg_id" {
  value = aws_security_group.private_sg.id
}
