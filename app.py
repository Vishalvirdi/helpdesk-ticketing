from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Helpdesk Ticketing System: setup works"


if __name__ == "__main__":
    app.run(debug=True)
