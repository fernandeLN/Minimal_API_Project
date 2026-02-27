from flask import request, jsonify, render_template
from services import build_hello_message


def register_routes(app):

    @app.route("/hello", methods=["GET"])
    def hello_get():
        return render_template("hello.html")

    @app.route("/hello", methods=["POST"])
    def hello_post():
        first_name = request.form.get("first_name")
        name = request.form.get("name")

        try:
            message = build_hello_message(first_name, name)
            return render_template(
                "hello.html",
                message=message,
                first_name=first_name,
                name=name
            )
        except ValueError as error:
            return render_template(
                "hello.html",
                error=str(error),
                first_name = first_name,
                name = name
            ), 400

    @app.route("/api/hello", methods=["POST"])
    def api_hello():
        data = request.json or {}

        first_name = data.get("first_name")
        name = data.get("name")

        try:
            message = build_hello_message(first_name, name)
            return jsonify({"message": message}),200
        except ValueError as error:
            return jsonify({"error": str(error)}), 400