from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__, template_folder='templates', static_folder='static')
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.db"
app.secret_key = 'asdasd'
db = SQLAlchemy(app)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fromm = db.Column(db.String(20), nullable=False)
    to = db.Column(db.String(20), nullable=False)
    inmessage = db.Column(db.String(2000))
    time = db.Column(db.String(30), nullable=True)
 
class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20),  nullable=False)
    email = db.Column(db.String(120), nullable=False)
    about = db.Column(db.String(500), nullable=False)
    theme = db.Column(db.String(30), nullable=False)

class Profile(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password = db.Column(db.String(20), nullable=False)
    admin = db.Column(db.String(20), nullable=False)
    job = db.Column(db.String(20))


class Reqests(db.Model):
    __tablename__ = 'leave_request'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    about = db.Column(db.String(500), nullable=False)
    theme = db.Column(db.String(30), nullable=False)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20))
    description = db.Column(db.String(200))
    price = db.Column(db.Integer)
    image = db.Column(db.String(120))