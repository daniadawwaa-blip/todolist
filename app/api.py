from flask import Flask, request, jsonify, render_template

from main import (
    create_todo,
    get_all_todos,
    get_todo_by_id,
    update_todo,
    delete_todo
)

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/todos", methods=["GET"])
def todos():

    data = get_all_todos()

    return jsonify(data)


@app.route("/todos/<int:id>", methods=["GET"])
def todo(id):

    data = get_todo_by_id(id)

    if data:

        return jsonify(data)

    return jsonify({"error":"Not found"}),404


@app.route("/todos", methods=["POST"])
def add_todo():

    data = request.json

    if not data:

        return jsonify({"error":"Task required"}),400

    todo_id = create_todo(data["task"])

    return jsonify({"id":todo_id})


@app.route("/todos/<int:id>", methods=["PUT"])
def edit_todo(id):

    data = request.json

    update_todo(id,data["task"])

    return jsonify({"message":"updated"})


@app.route("/todos/<int:id>", methods=["DELETE"])
def remove_todo(id):

    delete_todo(id)

    return jsonify({"message":"deleted"})


if __name__ == "__main__":

    app.run(debug=True)