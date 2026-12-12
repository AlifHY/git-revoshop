# routes.py (or add to app.py)
from flask import jsonify, request
from app import app, db
from models import Product, Category, Order, Order_items, Users

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    # TODO: Query all users, return as JSON list
    users = Users.query.all()
    return jsonify([user.to_dict() for user in users]), 200

# POST — create a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    # TODO: Create a User instance from 'data', add to session, commit, return 201
    new_user = Users(
        username=data.get('username'),
        email=data.get('email'),
        password_hash=data.get('password_hash')
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.to_dict()), 201

