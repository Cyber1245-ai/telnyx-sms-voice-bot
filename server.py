#!/usr/bin/env python3
"""
Flask webhook server for receiving Telnyx inbound events.
Run with: python server.py
"""

from flask import Flask, request, jsonify
from bot.webhooks import handle_event, verify_signature
from config import PORT

app = Flask(__name__)


@app.route("/webhook", methods=["POST"])
def webhook():
    """Handle inbound Telnyx webhook events."""
    signature = request.headers.get("telnyx-signature-ed25519", "")
    payload_body = request.get_data()

    if not verify_signature(payload_body, signature):
        return jsonify({"error": "Invalid signature"}), 403

    payload = request.get_json(force=True)
    result = handle_event(payload)
    return jsonify(result), 200


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    print(f"Starting webhook server on port {PORT}...")
    app.run(host="0.0.0.0", port=PORT, debug=False)
