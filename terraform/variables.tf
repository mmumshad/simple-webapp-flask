variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "simple-webapp-flask"
}

variable "container_port" {
  description = "Application container port"
  type        = number
  default     = 5000
}
