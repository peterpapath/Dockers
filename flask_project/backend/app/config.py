import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'SECRETKEY'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+pymysql://flaskuser:flaskpass@db:3306/auth_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
