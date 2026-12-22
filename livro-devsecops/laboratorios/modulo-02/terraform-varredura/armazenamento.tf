# Arquivo SOMENTE para varredura estatica (capitulo 2.2).
# Nao execute terraform apply: ele descreve recursos reais de nuvem
# e contem, de proposito, uma configuracao insegura e uma corrigida.

terraform {
  required_version = ">= 1.9, < 2.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

# Versao insegura: grupo de seguranca aberto para a internet na porta SSH.
resource "aws_security_group" "admin_inseguro" {
  name        = "admin-inseguro"
  description = "Exemplo inseguro para o laboratorio"

  ingress {
    description = "SSH aberto"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Versao corrigida: SSH apenas a partir da faixa administrativa.
resource "aws_security_group" "admin_restrito" {
  name        = "admin-restrito"
  description = "SSH somente da faixa administrativa"

  ingress {
    description = "SSH da faixa administrativa"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["192.0.2.0/24"]
  }
}
