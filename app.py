import time
import uuid
from pathlib import Path

import cv2
from flask import Flask, jsonify, render_template, request, send_from_directory

from ascii_video import main as make_ascii

BASE = Path(__file__).parent
UPLOADS = BASE / "uploads"
OUTPUTS = BASE / "outputs"
UPLOADS.mkdir(exist_ok=True)
OUTPUTS.mkdir(exist_ok=True)

ALLOWED = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
MAX_SECONDS = 30

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB


def clean_old_files():
    """Delete results older than 1 hour."""
    for f in OUTPUTS.glob("*.mp4"):
        if time.time() - f.stat().st_mtime > 3600:
            f.unlink(missing_ok=True)


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/convert")
def convert():
    clean_old_files()
    file = request.files.get("video")
    if not file or not file.filename:
        return jsonify(error="Pehle video select karo."), 400
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED:
        return jsonify(error="Sirf MP4, MOV, AVI, MKV ya WEBM video."), 400

    job = uuid.uuid4().hex
    src = UPLOADS / f"{job}{ext}"
    out = OUTPUTS / f"{job}.mp4"
    file.save(src)
    try:
        video = cv2.VideoCapture(str(src))
        fps = video.get(cv2.CAP_PROP_FPS)
        frames = video.get(cv2.CAP_PROP_FRAME_COUNT)
        ok, _ = video.read()
        video.release()
        if not ok:
            return jsonify(error="Ye video file khul nahi rahi."), 400
        if fps > 0 and frames / fps > MAX_SECONDS:
            return jsonify(error=f"Video {MAX_SECONDS} second se chhota rakho."), 400
        color = request.form.get("mode", "bw") == "color"
        make_ascii(str(src), str(out), color=color)
    except Exception:
        app.logger.exception("Conversion failed")
        out.unlink(missing_ok=True)
        return jsonify(error="Video convert nahi ho paya. Dusra video try karo."), 500
    finally:
        src.unlink(missing_ok=True)
    return jsonify(url=f"/outputs/{out.name}")


@app.errorhandler(413)
def too_big(_):
    return jsonify(error="File 50 MB se badi hai."), 413


@app.get("/outputs/<name>")
def result(name):
    return send_from_directory(OUTPUTS, name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
