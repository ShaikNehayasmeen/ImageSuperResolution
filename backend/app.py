from flask import Flask, request, send_file
from flask_cors import CORS
import os
from inference import upscale_image

app = Flask(__name__)
CORS(app)  # ✅ Fixes CORS issue

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/upscale", methods=["POST"])
def upscale():
    file = request.files["image"]

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, "sr_" + file.filename)

    file.save(input_path)
    upscale_image(input_path, output_path)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
