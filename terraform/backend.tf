terraform {
  backend "s3" {
    bucket       = "flask-tfstate-209197638033-us-east-1"
    key          = "ecs/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true
  }
}
