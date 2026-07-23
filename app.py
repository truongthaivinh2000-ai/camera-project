from flask import Flask, render_template, request
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    image = request.files["image"]
    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
    image.save(os.path.join(UPLOAD_FOLDER, filename))
    return "Uploaded"

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000, debug=True)