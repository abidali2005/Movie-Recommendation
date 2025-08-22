from flask import Blueprint, request, jsonify
from app import bcrypt, get_db_connection
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash , generate_password_hash

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    hashed_password = generate_password_hash(data["password"], method="pbkdf2:sha256")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
        (data["username"], data["email"], hashed_password),
    )
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "User registered successfully"}), 201


# ✅ Login
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or not data.get("identifier") or not data.get("password"):
        return jsonify({"error": "Identifier (username/email) and password required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    # Try matching either email OR username
    cur.execute("""
        SELECT id, username, email, password 
        FROM users 
        WHERE email = %s OR username = %s;
    """, (data["identifier"], data["identifier"]))

    user = cur.fetchone()
    cur.close()
    conn.close()

    if user and check_password_hash(user[3], data["password"]):
        # user[0] = id, user[1] = username, user[2] = email
        access_token = create_access_token(identity={"id": user[0], "username": user[1], "email": user[2]})
        return jsonify({
            "message": "Login successful",
            "access_token": access_token,
            "user": {
                "id": user[0],
                "username": user[1],
                "email": user[2]
            }
        }), 200

    return jsonify({"error": "Invalid credentials"}), 401

# ✅ Protected route
@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT username, email FROM users WHERE id = %s;", (user_id,))
    user = cur.fetchone()
    cur.close()
    conn.close()

    return jsonify({"username": user[0], "email": user[1]})
