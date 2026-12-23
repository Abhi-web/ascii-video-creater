import time
import uuid
from pathlib import Path

import cv2
from flask import Flask, jsonify, render_template, request, send_from_directory

from ascii_video import convert_image as make_ascii_image
from ascii_video import main as make_ascii

BASE = Path(__file__).parent
UPLOADS = BASE / "uploads"
OUTPUTS = BASE / "outputs"
UPLOADS.mkdir(exist_ok=True)
OUTPUTS.mkdir(exist_ok=True)

ALLOWED_VIDEO = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
ALLOWED_IMAGE = {".jpg", ".jpeg", ".png", ".webp"}
DETAIL_COLUMNS = {"low": 140, "medium": 200, "high": 260}
MAX_SECONDS = 30

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB


def clean_old_files():
    """Delete results older than 1 hour."""
    now = time.time()
    for pattern in ("*.mp4", "*.png", "*.txt"):
        for f in OUTPUTS.glob(pattern):
            if now - f.stat().st_mtime > 3600:
                f.unlink(missing_ok=True)


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/convert")
def convert():
    clean_old_files()
    file = request.files.get("video") or request.files.get("file")
    if not file or not file.filename:
        return jsonify(error="Pehle video ya image select karo."), 400
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_VIDEO and ext not in ALLOWED_IMAGE:
        return jsonify(error="Sirf MP4, MOV, AVI, MKV, WEBM video ya JPG, PNG, WEBP image."), 400

    color = request.form.get("mode", "bw") == "color"
    job = uuid.uuid4().hex
    src = UPLOADS / f"{job}{ext}"
    file.save(src)

    if ext in ALLOWED_IMAGE:
        out_png = OUTPUTS / f"{job}.png"
        out_txt = OUTPUTS / f"{job}.txt"
        detail = request.form.get("detail", "medium").lower()
        columns = DETAIL_COLUMNS.get(detail, 200)
        try:
            make_ascii_image(str(src), str(out_png), str(out_txt), color=color, columns=columns)
        except Exception:
            app.logger.exception("Image conversion failed")
            out_png.unlink(missing_ok=True)
            out_txt.unlink(missing_ok=True)
            return jsonify(error="Image convert nahi ho payi. Dusri image try karo."), 500
        finally:
            src.unlink(missing_ok=True)
        return jsonify(
            kind="image",
            url=f"/outputs/{out_png.name}",
            text_url=f"/outputs/{out_txt.name}",
            mode="color" if color else "bw",
        )

    out = OUTPUTS / f"{job}.mp4"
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
        make_ascii(str(src), str(out), color=color)
    except Exception:
        app.logger.exception("Conversion failed")
        out.unlink(missing_ok=True)
        return jsonify(error="Video convert nahi ho paya. Dusra video try karo."), 500
    finally:
        src.unlink(missing_ok=True)
    return jsonify(kind="video", url=f"/outputs/{out.name}", mode="color" if color else "bw")


@app.errorhandler(413)
def too_big(_):
    return jsonify(error="File 50 MB se badi hai."), 413


@app.get("/outputs/<name>")
def result(name):
    return send_from_directory(OUTPUTS, name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
