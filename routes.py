# routes.py (or add to app.py)
from dataclasses import field

from flask import jsonify, request
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash
from app import app, db
from models import Product, Category, Order, Order_item, User

# USERS ROUTES ------------------------------------------
# GET /users
@app.route('/users', methods=['GET'])
def get_users():
    # TODO: Query all users, return as JSON list
    users = db.session.scalars(db.select(User)).all()
    if not users:
        return jsonify({"error" : "data users empty"}), 404
    return jsonify([user.to_dict() for user in users]), 200

# POST /users/register
@app.route('/users/register', methods=['POST'])
def register_user():
    data = request.get_json(silent=True)
    
    # Validate required fields
    required_fields = ['username', 'email', 'password']
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # password hash is sent from client    
    new_user = User(
        username=data.get('username'),
        email=data.get('email'),
        password_hash=generate_password_hash(data['password'])
    )
    
    try:
        db.session.add(new_user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Username or email already exists"}), 409
    except Exception:
        db.session.rollback()
        return jsonify({"error": "could not register user"}), 500
    
    return jsonify({
        "message": "User registered successfully",
        "user": new_user.to_dict()
    }), 201

# GET /users/id
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    # TODO: Fetch user by ID; return 404 if not found
    data = db.session.get(User, user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    return jsonify(data.to_dict()), 200

# PUT /users/id
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json(silent=True)
    # TODO: Fetch user, update fields from data, commit, return updated user
    data = db.session.get(User, user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    data.username = data.get('username', data.username)
    data.email = data.get('email', data.email)
    try :  
        db.session.commit()
    except Exception as e :
        db.session.rollback()
        print(f"Error : {e}")
        return jsonify({'status': 'error', 'message': 'cannot update, Server Error'}), 500
    return jsonify(data.to_dict()), 200

# DELETE /users/id
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    # TODO: Fetch user  , delete from session, commit, return confirmation
    data = db.session.get(User, user_id)
    if not data:
        return jsonify({"error": "User not found"}), 404
    
    count = Order.query.filter_by(user_id=user_id).count()
    if count > 0:
        return jsonify({"error": f"Cannot delete — {count} order(s) are still linked to this user."}), 400
    
    try:
        db.session.delete(data)
        db.session.commit()
    # except IntegrityError as ie:
    #     db.session.rollback()
    #     print(ie) 
    #     return jsonify({'status': 'error', 'message': 'user is still referenced, integrity error'}), 409
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': 'cannot delete, SQLAlchemyError'}), 500
    except Exception:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': 'cannot delete, Server Error'}), 500
    
    return jsonify({"message": "User deleted successfully"}), 200

@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()

    email    = data.get('email')    if data else None
    password = data.get('password') if data else None
    if not email or not password:
        return jsonify({"error": "email and password are required"}), 400

    user = User.query.filter_by(email=email).first()

    if user is None or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid email or password"}), 401

    return jsonify({
        "message" : "Successfully login",
        "info":user.to_dict()
    }), 200

# PRODUCTS ROUTES ------------------------------------------
# GET /products
@app.route('/products', methods=['GET'])
def get_products():
    products = db.session.scalars(db.select(Product)).all()
    if not products:
        return jsonify({"error": "No products found"}), 404
    return jsonify([product.to_dict() for product in products]), 200

# POST /products
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error":"request body must be JSON"}), 400
    
    name = data.get('name')
    if name is None:
        return jsonify({"error":"name is required"}), 400
    if not isinstance(name, str) or not name.strip() :
        return jsonify({"error":"name cannot be empty"}), 400
    
    price = data.get('price')
    if price is None:
        return jsonify({"error": "price is required"}), 400
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        return jsonify({"error": "price must be a number"}), 400
    if price < 0 :
        return jsonify({"error": "price must be 0 or greater"}), 422
    
    stock = data.get('stock')
    if 'stock' in data:
        if not isinstance(stock, int) or isinstance(stock, bool) :
            return jsonify({"error": "stock must be an integer"}), 400,
        if stock < 0 :
            return jsonify({"error": "stock must be 0 or greater"}), 422
        
    new_product = Product(
        category_id=data.get('category_id', None),
        name = name.strip(),
        price = price,
        stock = stock
    )
    
    try:
        db.session.add(new_product)
        db.session.commit()
    except IntegrityError as ie :
        db.session.rollback()
        print(f"error saving new product to database\n{ie}")
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error saving product to db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"error saving product to db\n{e}")
        return jsonify({"status": "error", "message": "Error creating product"}), 500
    
    return jsonify({
        "message": "Product is added successfully",
        "product": new_product.to_dict()
    }), 201

# GET /products/id
@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    data = db.session.get(Product, product_id)
    if not data:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(data.to_dict()), 200

# PUT /products/id
@app.route('/products/<int:product_id>', methods = ['PUT'])
def update_product(product_id) :
    product = db.session.get(Product, product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    old_product = product.to_dict()
    
    data = request.get_json(silent=True)
    if not data :
        return jsonify({"error":"request body must be JSON"}), 400
    
    if data.get('name') is not None:
        product.name = data.get('name')
    if data.get('price') is not None :
        product.price = data.get('price')
    if data.get('stock') is not None :
        product.stock = data.get('stock')
    if data.get('category_id') is not None :
        category_id = data.get('category_id')
        category = Category.query.get(category_id)
        if category is None :
            return jsonify ({"error":"category not found"})
        product.category_id = category_id
    
    try:
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error saving product to db\n{ie}")       
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error saving product to db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"Error updating product: {e}")
        return jsonify({"status": "error", "message": "Error updating product"}), 500
    
    return jsonify ({
        "status":"product is updated successfully",
        "info": {
            "old" : old_product,
            "new" : product.to_dict()
        }
    }), 200
        

# DELETE /products/id
@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = db.session.get(Product, product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    deleted_product = product.to_dict()
    
    try:
        db.session.delete(product)
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error delete product from db\n{ie}")       
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error delete product from db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"Error deleting product: {e}")
        return jsonify({"status": "error", "message": "Error deleting product"}), 500
    
    return jsonify({
        "message": "Product deleted successfully",
        "deleted": deleted_product
    }), 200

# CATEGORIES ROUTES ------------------------------------------
# GET /categories
@app.route('/categories', methods=['GET'])
def get_categories():
    categories = db.session.scalars(db.select(Category)).all()
    if not categories:
        return jsonify({"error": "No categories found"}), 404
    return jsonify([category.to_dict() for category in categories]), 200

# POST /categories
@app.route('/categories', methods=['POST'])
def create_category() :
    data = request.get_json(silent=True)
    
    name  = data.get('name')
    if name is not None:
        if not isinstance(name, str) or not name.strip():
            return "name cannot be empty", 400
        if len(name.strip()) > 100:
            return "name cannot exceed 100 characters", 422
        
    new_category = Category(
        name=name 
    )
    
    try:
        db.session.add(new_category)
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error saving category to db\n{ie}")    
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error saving category to db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"error saving category to db\n{e}")
        return jsonify({"status": "error", "message": "Error creating category"}), 500
    
    return jsonify({
        "message": "Category created successfully",
        "category": new_category.to_dict()
    }), 201

# GET /categories/id
@app.route('/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    category = db.session.get(Category, category_id)
    if not category:
        return jsonify({"error": "Category not found"}), 404
    return jsonify({
        "category":category.to_dict(),
        "products": [
            {
                "id": product.id,
                "name": product.name,
                "price": product.price
            } for product in category.products
        ]
        }), 200

# DELETE /categories/id
@app.route('/categories/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    category =  db.session.get(Category, category_id)
    if not category:
        return jsonify({"error": "Category not found"}), 404
    
    try:
        db.session.delete(category)
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error delete category from db\n{ie}")
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error delete category from db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"error deleting category from db\n{e}")
        return jsonify({"status": "error", "message": "Error deleting category"}), 500
    
    return jsonify({
        "message": "Category deleted successfully",
        "category": category.to_dict()
    }), 200
    
@app.route('/categories/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    category = db.session.get(Category, category_id)
    if not category :
        return jsonify ({"error":"category not found"}), 404
    old_category = category.to_dict()   
    
    data = request.get_json(silent=True)
    if not data:
        return jsonify ({"error":"Data is missing"}), 400
    
    if 'name' in data:
        name = data['name']
        if not isinstance(name, str) or not name.strip():
            return jsonify({"error": "name cannot be empty"}), 400
        category.name = name.strip()
        
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Category name already exists"}), 409
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Database error"}), 500
    except Exception:
        db.session.rollback()
        return jsonify({"error": "Server error"}), 500

    return jsonify({
        "message": "Category update successfully",
        "info": {
            "Old": old_category,
            "New": category.to_dict()
        },
    }), 200

            
# ORDER ROUTES ------------------------------------------
# GET /orders
@app.route('/orders', methods=['GET'])
def get_orders():
    orders = db.session.scalars(db.select(Order)).all()
    if not orders :
        return jsonify ({"error":"no orders found" }), 404
    return jsonify([order.to_dict() for order in orders]), 200 

# GET /orders/id
@app.route('/orders/<int:order_id>', methods = ['GET'])
def get_order(order_id):
    order = db.session.get(Order, order_id)
    if not order :
        return jsonify({"error":"order not found"}), 404
    #return jsonify([order.to_dict()]), 200
    return jsonify({
        "created_at": order.created_at.isoformat() if order.created_at else None,
        "id": order.id,
        "status": order.status,
        "total": order.total,
        "user": {
            "id": order.user.id,
            "username": order.user.username,
            "email": order.user.email,
        } if order.user else None,
    }), 200
    
# POST /orders
@app.route('/orders', methods = ['POST'])
def create_order() :
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error":"Data is missing"})
    
    required = ['user_id', 'total', 'status']
    missing = [f for f in required if data.get(f) in (None, '')]
    if missing:
        return f"Missing required fields {missing}", 400
    
    status = data.get('status')
    if status is not None:
        if not isinstance(status, str) or not status.strip():
            return "status cannot be empty", 400
        if len(status.strip()) > 20:
            return "name cannot exceed 20 characters", 422
    
    total = data.get('total')
    if total is not None:
        if not isinstance(total, (int, float)) or isinstance(total, bool):
            return "total must be a number", 400
        if total < 0:
            return "total must be 0 or greater", 422
    
    user_id = data.get('user_id')
    if user_id is not None:
        if not isinstance(user_id, (int)):
            return "user_id must be an integer", 400
        if user_id < 1:
            return "user_id must be 1 or greater", 422
        
    new_order = Order(
        user_id = user_id, 
        total = total,
        status = status
    )
    try:
        db.session.add(new_order)
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error saving order to db\n{ie}")
        # if (ie.orig, UniqueViolation):
        #     return jsonify({"status": "error", "message": "Duplicate entry"}), 500
        # else:    
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error saving order to db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"error saving order to db\n{e}")
        return jsonify({"status": "error", "message": "Error creating order"}), 500
        
    return({
        "message":"Order is added successfully",
        "order": new_order.to_dict()
    }), 201
    
# DELETE /orders
@app.route('/orders/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    order = db.session.get(Order, order_id)
    if not order:
        return jsonify({"error": "order not found"}), 404
    
    try:
        db.session.delete(order)
        db.session.commit()
    except IntegrityError as ie:
        db.session.rollback()  
        print(f"error delete order from db\n{ie}")
        return jsonify({"status": "error", "message": "Integrity error"}), 409
    except SQLAlchemyError as se:
        db.session.rollback()
        print(f"error delete order from db\n{se}") 
        return jsonify({"status": "error", "message": "SQLAlchemyError error"}), 500
    except Exception as e:
        db.session.rollback()
        print(f"error deleting order from db\n{e}")
        return jsonify({"status": "error", "message": "Error deleting order"}), 500
    
    
    return jsonify({
        "message": "order deleted successfully",
        "category": order.to_dict()
    }), 200
    
    

    

