from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from utils import db
from models import User, Category, Product, Order, Order_item
import os

load_dotenv()  # must come before any os.environ[] calls
app = Flask(__name__)
# Set SQLALCHEMY_DATABASE_URI to connect to your local PostgreSQL 'store_db'
# Use os.environ[] for required values — crashes loudly if missing
app.config['SECRET_KEY'] = os.environ['SECRET_KEY']
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
 
# Use os.getenv() with a default for optional values
app.config['DEBUG'] = os.getenv('DEBUG', 'False') == 'True'

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})


import routes  
