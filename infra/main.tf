terraform {
  required_version = "1.17.3"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "6.75.0"
    }
  }
}

provider "aws" {
  region  = "ap-southeast-2"
  profile = "solvefox"
}

resource "aws_sqs_queue" "tickets" {
  name                      = "solvefox-tickets"
  message_retention_seconds = 14 * 24 * 60 * 60
}
