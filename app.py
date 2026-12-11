from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from PIL import Image
import numpy as np
import tensorflow as tf
import os

# ----------------------------------
# Initialize Flask App
# ----------------------------------
app = Flask(__name__, static_folder="static")
CORS(app)

# ----------------------------------
# Load Trained Model
# ----------------------------------
model = tf.keras.models.load_model("digit_model.h5")
print("Model loaded successfully!")

# ----------------------------------
# Image Preprocessing Function
# ----------------------------------
def preprocess_image(image):
    """
    Converts uploaded image to 28x28 grayscale suitable for MNIST model
    """
    # Convert to grayscale
    img = image.convert("L")

    # Resize to MNIST size
    img = img.resize((28, 28))

    # Convert to numpy array
    img = np.array(img)

    # Normalize (0–1)
    img = img / 255.0

    # Auto invert if background is white
    if np.mean(img) > 0.5:
        img = 1 - img

    # Reshape for CNN model
    img = img.reshape(1, 28, 28, 1)

    return img

# ----------------------------------
# Home Route
# ----------------------------------
@app.route("/")
def home():
    return send_from_directory("static", "index.html")

# ----------------------------------
# Prediction Route with validation
# ----------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]

        # Open Image
        image = Image.open(file.stream)

        # Preprocess
        processed_img = preprocess_image(image)

        # Predict
        prediction = model.predict(processed_img)

        digit = int(np.argmax(prediction))
        confidence = float(np.max(prediction) * 100)

        print("Prediction Probabilities:", prediction)

        # -------------------
        # Invalid image check
        # -------------------
        CONFIDENCE_THRESHOLD = 50  # % confidence
        if confidence < CONFIDENCE_THRESHOLD:
            return jsonify({
                "digit": None,
                "confidence": round(confidence, 2),
                "error": "Invalid image. Not a handwritten digit."
            })

        # Valid prediction
        return jsonify({
            "digit": digit,
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500

# ----------------------------------
# Run App
# ----------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)