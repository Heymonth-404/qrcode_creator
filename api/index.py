from flask import Flask, request, send_file, jsonify
import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H,
)
from io import BytesIO
import re

app = Flask(__name__)

MAX_TEXT_LENGTH = 2000
HEX_COLOUR = re.compile(r"^#[0-9a-fA-F]{6}$")
ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}


def validation_error(message):
    return jsonify({"error": message}), 400


def build_qr_payload(data):
    qr_type = data.get("type", "text")

    if qr_type == "wifi":
        ssid = str(data.get("ssid", "")).strip()
        password = str(data.get("password", "")).strip()
        security = str(data.get("security", "WPA")).strip().upper()

        if not ssid:
            return None, "Please enter a Wi-Fi network name"
        if security not in {"WPA", "WEP", "NOPASS"}:
            return None, "Invalid Wi-Fi security type"
        if security != "NOPASS" and not password:
            return None, "Please enter a Wi-Fi password"

        def escape(value):
            return value.replace("\\", "\\\\").replace(";", "\\;").replace(":", "\\:")

        payload = f"WIFI:T:{security};S:{escape(ssid)};P:{escape(password)};;"
        return payload, None

    if qr_type == "contact":
        name = str(data.get("name", "")).strip()
        phone = str(data.get("phone", "")).strip()
        email = str(data.get("email", "")).strip()

        if not name:
            return None, "Please enter a contact name"

        payload = "BEGIN:VCARD\nVERSION:3.0\n"
        payload += f"FN:{name}\n"
        if phone:
            payload += f"TEL:{phone}\n"
        if email:
            payload += f"EMAIL:{email}\n"
        payload += "END:VCARD"
        return payload, None

    text = str(data.get("text", "")).strip()
    if not text:
        return None, "Please enter some text"
    return text, None


@app.route("/api/", methods=["POST"])
@app.route("/api", methods=["POST"])
def generate_qr():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return validation_error("Request body must be valid JSON")

    payload, error = build_qr_payload(data)
    if error:
        return validation_error(error)

    if len(payload) > MAX_TEXT_LENGTH:
        return validation_error("QR content is too long")

    foreground = data.get("foreground", "#000000")
    background = data.get("background", "#FFFFFF")

    if not isinstance(foreground, str) or not HEX_COLOUR.fullmatch(foreground):
        return validation_error("Invalid foreground colour")
    if not isinstance(background, str) or not HEX_COLOUR.fullmatch(background):
        return validation_error("Invalid background colour")

    try:
        size = int(data.get("size", 10))
    except (ValueError, TypeError):
        return validation_error("Invalid QR size")

    if not 5 <= size <= 20:
        return validation_error("QR size must be between 5 and 20")

    correction = data.get("correction", "H")
    if correction not in ERROR_LEVELS:
        return validation_error("Invalid error correction level")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_LEVELS[correction],
        box_size=size,
        border=4,
    )
    qr.add_data(payload)
    qr.make(fit=True)

    image = qr.make_image(fill_color=foreground, back_color=background)

    output = BytesIO()
    image.save(output, format="PNG")
    output.seek(0)

    return send_file(
        output,
        mimetype="image/png",
        as_attachment=True,
        download_name="qr-studio.png",
    )


if __name__ == "__main__":
    app.run(debug=True)
