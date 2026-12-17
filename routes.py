# routes.py (or add to app.py)
from flask import jsonify, request
from app import app, db
from models import Products, Categories, Orders, Order_items, Users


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

# GET one user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    # TODO: Fetch user by ID; return 404 if not found
    data = Users.query.get(user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    return jsonify(data.to_dict()), 200

# PUT — update a user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    # TODO: Fetch user, update fields from data, commit, return updated user
    data = Users.query.get(user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    data.username = data.get('username', data.username)
    data.email = data.get('email', data.email)  
    db.session.commit()
    return jsonify(data.to_dict()), 200

# DELETE — remove a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    # TODO: Fetch user  , delete from session, commit, return confirmation
    data = Users.query.get(user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    db.session.delete(data)
    db.session.commit()
    return jsonify({"message": "User deleted successfully"}), 200
