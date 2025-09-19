from flask import Flask

app = Flask(__name__)

@app.route("/")
def add_func():
    a = 12
    b = 13
    c = a+b
    return str(c)

