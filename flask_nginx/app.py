from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask behind Nginx"

@app.route("/health")
def health():
    return {"status": "ok"}
