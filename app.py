from flask import Flask, jsonify

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "<h1>Welcome to My Python Server 🚀</h1>"

# Simple text route
@app.route('/hello')
def hello():
    return "Hello World!"

# Fake database
users = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Riva"},
    {"id": 3, "name": "Alex"}
]

# Get all users
@app.route('/api/users')
def get_users():
    return jsonify(users)

# Get user by ID
@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user)
    return jsonify({"error": "User not found"}), 404

# Run server
if __name__ == '__main__':
    app.run(debug=True)