from flask import Flask
import random
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Application Running"

@app.route("/slow")
def slow():
    time.sleep(5)
    return "Slow API"

@app.route("/error")
def error():
    return 1 / 0

@app.route("/random")
def random_api():
    return {"number": random.randint(1,100)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
