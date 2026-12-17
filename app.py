from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# TODO 1: Set SQLALCHEMY_DATABASE_URI to connect to your local PostgreSQL 'store_db'
# Format: postgresql://username:password@host/database_name
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg2://postgres:admin@localhost/revoshop_db'

# TODO 2: Set SQLALCHEMY_TRACK_MODIFICATIONS to False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = 'False'

# TODO 3: Initialize SQLAlchemy with the app
db = SQLAlchemy(app)
migrate = Migrate(app, db)

from models import Users, Categories, Products, Orders, Order_items
import routes  

with app.app_context():
    # Create all tables in the database (if they don't exist)
    db.create_all()