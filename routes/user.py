import jwt
import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User, db
from app import app
from flask import request, jsonify

@app.route("/register", methods=["POST"])
def register_user():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        app.logger.info("data not sufficient")
        return jsonify({"error": "username and password required"}), 400

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "User already exists"}), 409

    hashed_password = generate_password_hash(data["password"])
    app.logger.info(f"Hashed pwd:{hashed_password}")

    new_user = User(
        username=data["username"],
        password=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    app.logger.info(f"user created, id:{new_user.id}")
    return jsonify({"message": "User created"}), 201

@app.route("/login", methods=["POST"])
def login_user():
    data = request.get_json()
    app.logger.info(f"data body: {data}")

    if not data or not data.get("username") or not data.get("password"):
        app.logger.info("data not sufficient")
        return jsonify({"error": "username and password required"}), 400

    user = User.query.filter_by(username=data["username"]).first()
    if not user:
        return jsonify({"error": "User doesnt exists"}), 404

    input_hashed_password = generate_password_hash(data["password"])
    app.logger.info(f"Hashed pwd:{input_hashed_password}")

    if not check_password_hash(user.password, data["password"]):
        return jsonify({"error": "access denied"}), 403
    
    token = jwt.encode(
        {
            "user_id": user.id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        },
        app.config["SECRET_KEY"],
        algorithm="HS256"
    )

    response = jsonify({"message": "Login successful", "token": token})
    response.headers["Authorization"] = f"Bearer {token}"

    return response, 200
