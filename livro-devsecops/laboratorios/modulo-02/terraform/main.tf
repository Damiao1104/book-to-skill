terraform {
  # Qualquer 1.x a partir de 1.9. O mesmo arquivo funciona com OpenTofu 1.8+.
  required_version = ">= 1.9, < 2.0"
}

variable "cidr_administrativo" {
  type    = string
  default = "192.0.2.0/24"
  validation {
    condition = (
      can(cidrnetmask(var.cidr_administrativo)) &&
      try(tonumber(split("/", var.cidr_administrativo)[1]) >= 24, false)
    )
    error_message = "Use um CIDR IPv4 valido com prefixo entre /24 e /32."
  }
}

variable "criptografia_exigida" {
  type    = bool
  default = true
  validation {
    condition     = var.criptografia_exigida
    error_message = "A intencao deve exigir criptografia."
  }
}

resource "terraform_data" "intencao" {
  input = {
    cidr_administrativo  = var.cidr_administrativo
    criptografia_exigida = var.criptografia_exigida
    finalidade           = "exercicio-local-sem-recursos-cloud"
  }
}

output "intencao_validada" {
  value = terraform_data.intencao.output
}
