from flask import Flask, jsonify, request

app = Flask(__name__)

# Our local data (acts like a database)
users = [
    {"id": 1, "name": "Jeya", "role": "Developer"},
    {"id": 2, "name": "Alex", "role": "Tester"}
]

#GET
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

#POST
@app.route("/users", methods=["POST"])
def add_user():
    new_user = request.json
    users.append(new_user)
    return jsonify({"message": "User added", "user": new_user}), 201

#PUT
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    for user in users:
        if user["id"] == user_id:
            user.update(request.json)
            return jsonify({"message": "User updated", "user": user})
    return jsonify({"error": "User not found"}), 404

#DELETE
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
