import os
from datetime import timedelta

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///tasks.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = 'super-secret-key-change-it-in-production-long-key-12345678'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    SWAGGER = {
        'title': 'SecureTask API',
        'uiversion': 3
    }