from flask import Flask, request, jsonify
from rdbms.database import Database

app = Flask(__name__)
db = Database()

db.create_table(
    "users",
    {"id": "INT", "name": "TEXT"},
    primary_key="id"
)

@app.route("/users", methods=["POST"])
def create_user():
    db.insert("users", request.json)
    return {"status": "created"}

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(db.select("users"))

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    db.update("users", ("id", user_id), request.json)
    return {"status": "updated"}

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    db.delete("users", ("id", user_id))
    return {"status": "deleted"}

app.run(debug=True)
