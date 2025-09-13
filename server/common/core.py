from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_restless import APIManager
from sqlalchemy.sql import text
from .config import mysql


app = Flask(__name__)

CORS(app)
app.config[
    "SQLALCHEMY_DATABASE_URI"
] = f"mysql+mysqlconnector://{mysql['user']}:{mysql['password']}@{mysql['host']}:{mysql['port']}/{mysql['db']}"

db = SQLAlchemy(app)
with app.app_context():
    db.create_all() 
    #db.session.execute(text("ALTER TABLE jobs ADD FULLTEXT(title, description, career_level, level, pay_frequency, location, requirements, residency_requirement)"))
    #db.session.execute(text("ALTER TABLE housing ADD FULLTEXT(address, borough, postcode, project)"))
    #db.session.execute(text("ALTER TABLE healthcare ADD FULLTEXT(name, ftype, classification, address, city, state)"))
    manager = APIManager(app, session=db.session)

