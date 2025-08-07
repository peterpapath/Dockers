from . import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash



class Person(db.Model):
    __tablename__ = 'people'

    pid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer)
    job = db.Column(db.Text)



    def __repr__(self):
        return f'Person: {self.name},Age: {self.age}'


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    uid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), default='user')
    description = db.Column(db.Text)
    
    def __repr__(self):
        return f'User: {self.username}'

    def get_id(self):
        return str(self.uid)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)
