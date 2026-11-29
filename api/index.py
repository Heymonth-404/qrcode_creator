
from flask import Flask, request, send_file, jsonify
import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H
)
from io import BytesIO
import re

app = Flask(__name__)

@app.route("/api/", methods=["POST"])
@app.route("/api", methods=["POST"])
def generate_qr():

    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    foreground = data.get("foreground", "#000000")
    background = data.get("background", "#FFFFFF")
    size = data.get("size", 10)
    correction = data.get("correction", "H")

    if not text:
        return jsonify({"error": "Please enter some text"}), 400

    if len(text) > 2000:
        return jsonify({"error": "Text is too long"}), 400

    if not isinstance(foreground, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", foreground):
        return jsonify({"error": "Invalid foreground colour"}), 400

    if not isinstance(background, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", background):
        return jsonify({"error": "Invalid background colour"}), 400

    try:
        size = int(size)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid QR size"}), 400

    if not 5 <= size <= 20:
        return jsonify({"error": "QR size must be between 5 and 20"}), 400

    levels = {
        "L": ERROR_CORRECT_L,
        "M": ERROR_CORRECT_M,
        "Q": ERROR_CORRECT_Q,
        "H": ERROR_CORRECT_H
    }

    if correction not in levels:
        return jsonify({"error": "Invalid error correction level"}), 400

    qr = qrcode.QRCode(
        version=None,
        error_correction=levels[correction],
        box_size=size,
        border=4
    )

    qr.add_data(text)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color=foreground,
        back_color=background
    )

    output = BytesIO()
    image.save(output, format="PNG")
    output.seek(0)

    return send_file(
        output,
        mimetype="image/png",
        download_name="qr-studio.png"
    )
