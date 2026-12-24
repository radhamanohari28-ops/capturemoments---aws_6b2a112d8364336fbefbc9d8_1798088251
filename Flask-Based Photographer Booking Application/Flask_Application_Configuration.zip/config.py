"""Flask configuration loaded from environment variables."""
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE_ME_FOR_LOCAL_DEVELOPMENT")
    AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
    DYNAMODB_BOOKINGS_TABLE = os.getenv("DYNAMODB_BOOKINGS_TABLE", "CHANGE_ME")
    DYNAMODB_PHOTOGRAPHERS_TABLE = os.getenv("DYNAMODB_PHOTOGRAPHERS_TABLE", "CHANGE_ME")
    DYNAMODB_CLIENTS_TABLE = os.getenv("DYNAMODB_CLIENTS_TABLE", "CHANGE_ME")
    SNS_TOPIC_ARN = os.getenv("SNS_TOPIC_ARN", "")
