import os
from pathlib import Path
import requests
from flask import Flask, request, jsonify, send_from_directory, Response

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
BOT_API_URL = os.getenv("BOT_API_URL", "").rstrip("/")
app = Flask(__name__, static_folder=None)

@app.get("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")

@app.get("/<path:filename>")
def assets(filename):
    return send_from_directory(STATIC_DIR, filename)

@app.get("/health")
def health():
    return jsonify({"ok": True, "service": "789CLUB Mini App web"})

@app.get("/api/qr")
def proxy_qr():
    if not BOT_API_URL:
        return jsonify({"ok": False, "error": "WEB chưa được cấu hình BOT_API_URL"}), 503
    try:
        upstream = requests.get(BOT_API_URL + "/api/qr", timeout=15)
        return Response(
            upstream.content,
            status=upstream.status_code,
            content_type=upstream.headers.get("Content-Type", "image/png"),
        )
    except requests.RequestException:
        return jsonify({"ok": False, "error": "Không lấy được ảnh QR từ BOT"}), 502

@app.route("/api/me", methods=["GET"])
def proxy_me():
    if not BOT_API_URL:
        return jsonify({"ok": False, "error": "WEB chưa được cấu hình BOT_API_URL"}), 503
    init_data = request.headers.get("X-Telegram-Init-Data", "")
    if not init_data:
        return jsonify({"ok": False, "error": "Hãy mở Mini App từ Telegram"}), 401
    try:
        upstream = requests.get(
            BOT_API_URL + "/api/me",
            headers={"X-Telegram-Init-Data": init_data},
            timeout=15,
        )
        return Response(upstream.content, status=upstream.status_code, content_type=upstream.headers.get("Content-Type", "application/json"))
    except requests.RequestException:
        return jsonify({"ok": False, "error": "Không kết nối được BOT API. Kiểm tra BOT_API_URL và trạng thái BOT."}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
