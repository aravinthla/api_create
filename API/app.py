from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = "12345"

def valid_key():
    return request.headers.get("key") == API_KEY


@app.route("/")
def home():
    return "API Working"


@app.route("/one")
def one():
    if not valid_key():
        return "Invalikkkkd Key"
    return "Route One"


@app.route("/two")
def two():
    if not valid_key():
        return "Invalid Key"
    return "Route Two"


@app.route("/three")
def three():
    if not valid_key():
        return "Invalid Key"
    return "Route Three"


@app.route("/four")
def four():
    if not valid_key():
        return "Invalid Key"
    return "Route Four"


if __name__ == "__main__":
    app.run(debug=True)
