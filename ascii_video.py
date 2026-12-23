"""Turn a video or image into ASCII art (videos keep their sound).
Install:  pip install opencv-python pillow numpy imageio-ffmpeg
Run:      python ascii_video.py [--color] input.mp4 output.mp4
          python ascii_video.py [--color] input.jpg output.png
"""
import os
import subprocess
import sys
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

CHARS = " .,:;i1tfLCG08@"   # video ramp (dark -> bright)
PORTRAIT_CHARS = " .:-=+*#%@"  # crisp high-clarity portrait ramp
DEFAULT_VIDEO_COLS = "96" if os.environ.get("RENDER") else "140"
COLUMNS = max(60, min(220, int(os.environ.get("ASCII_COLUMNS", DEFAULT_VIDEO_COLS))))  # more = sharper, slower
IMAGE_COLUMNS = 200        # default portrait image width
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def load_font(size=12):
    for name in ("consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf", "Menlo.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def build_tiles(size=12, chars=CHARS, tight=False):
    font = load_font(size)
    cw = max(1, round(font.getlength("M")))
    if tight:
        bbox = font.getbbox("@")
        ch = max(1, (bbox[3] - bbox[1]) + 1)
        y_off = -bbox[1]
    else:
        ch = max(1, sum(font.getmetrics()) - 1)
        y_off = 0
    tiles = []
    for c in chars:
        tile = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(tile).text((0, y_off), c, fill=255, font=font)
        tiles.append(np.array(tile))
    return np.stack(tiles), cw, ch


def frame_to_ascii(frame_bgr, columns, rows, tiles, cw, ch, clahe, color=False):
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    small = cv2.resize(gray, (columns, rows), interpolation=cv2.INTER_AREA)
    small = clahe.apply(small)  # sharper contrast
    index = small.astype(int) * (len(CHARS) - 1) // 255
    mask = tiles[index].transpose(0, 2, 1, 3).reshape(rows * ch, columns * cw)
    if color:
        small_bgr = cv2.resize(frame_bgr, (columns, rows), interpolation=cv2.INTER_AREA)
        color_grid = np.repeat(np.repeat(small_bgr, ch, axis=0), cw, axis=1)
        art = (color_grid.astype(np.uint16) * mask[:, :, None] // 255).astype(np.uint8)
        return art, index
    return mask, index


def convert_image(src, out, txt_out=None, color=False, columns=IMAGE_COLUMNS):
    """Convert a photo into a crisp, high-clarity ASCII art PNG (and optional .txt file)."""
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        rgb = np.array(im)
    frame_bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    h, w = frame_bgr.shape[:2]
    columns = max(60, min(320, int(columns)))

    tiles, cw, ch = build_tiles(size=12, chars=PORTRAIT_CHARS, tight=True)
    rows = max(2, round(h / w * columns * cw / ch))

    # Crisp edge sharpening + clean black floor (keeps dark backgrounds noise-free)
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    small_g = cv2.resize(gray, (columns, rows), interpolation=cv2.INTER_AREA).astype(np.float32)
    blur = cv2.GaussianBlur(small_g, (0, 0), 0.9)
    sharp = np.clip(small_g * 1.45 - blur * 0.45, 0, 255)
    lo = float(np.percentile(sharp, 2))
    hi = max(lo + 120.0, float(np.percentile(sharp, 99.5)))
    norm = np.clip((sharp - lo) / (hi - lo), 0.0, 1.0)
    norm = np.where(norm < 0.055, 0.0, norm ** 0.78)
    index = np.clip((norm * (len(PORTRAIT_CHARS) - 1)).astype(int), 0, len(PORTRAIT_CHARS) - 1)
    mask = tiles[index].transpose(0, 2, 1, 3).reshape(rows * ch, columns * cw)

    if color:
        small_bgr = cv2.resize(frame_bgr, (columns, rows), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.2, 0, 255)
        hsv[:, :, 2] = np.clip(((hsv[:, :, 2] / 255.0) ** 0.56) * 255.0 * 1.28, 0, 255)
        lifted = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        color_grid = np.repeat(np.repeat(lifted, ch, axis=0), cw, axis=1)
        art = (color_grid.astype(np.uint16) * mask[:, :, None] // 255).astype(np.uint8)
        out_img = Image.fromarray(cv2.cvtColor(art, cv2.COLOR_BGR2RGB), mode="RGB")
    else:
        out_img = Image.fromarray(mask, mode="L")
    out_img.save(out, format="PNG")

    if txt_out:
        lines = ["".join(PORTRAIT_CHARS[i] for i in row) for row in index]
        Path(txt_out).write_text("\n".join(lines), encoding="utf-8")

    print(f"Saved {out} ({columns}x{rows} chars)")


def main(src, out, color=False, columns=COLUMNS):
    video = cv2.VideoCapture(src)
    if not video.isOpened():
        raise ValueError("Video open nahi hua")
    fps = video.get(cv2.CAP_PROP_FPS) or 30
    w = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    tiles, cw, ch = build_tiles(size=12)
    rows = max(2, round(h / w * columns * cw / ch))
    size = (columns * cw // 2 * 2, rows * ch // 2 * 2)  # MP4 needs even numbers

    pix_fmt = "bgr24" if color else "gray"
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

    ffmpeg = subprocess.Popen(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", pix_fmt, "-s", f"{size[0]}x{size[1]}",
         "-r", str(fps), "-i", "-", "-i", src,
         "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
         "-preset", "ultrafast", "-tune", "zerolatency", "-threads", "1",
         "-crf", "28", "-pix_fmt", "yuv420p", "-c:a", "aac",
         "-movflags", "+faststart", "-shortest", out],
        stdin=subprocess.PIPE)

    count = 0
    try:
        while True:
            ok, frame = video.read()
            if not ok:
                break
            art, _ = frame_to_ascii(frame, columns, rows, tiles, cw, ch, clahe, color=color)
            ffmpeg.stdin.write(art[:size[1], :size[0]].tobytes())
            count += 1
            if count % 100 == 0:
                print(f"{count} frames done")
    except Exception:
        ffmpeg.kill()
        ffmpeg.wait()
        raise
    finally:
        video.release()
        if ffmpeg.stdin and not ffmpeg.stdin.closed:
            try:
                ffmpeg.stdin.close()
            except OSError:
                pass

    if ffmpeg.wait() != 0:
        raise RuntimeError("Video ban nahi paya")
    print(f"Saved {out} ({count} frames)")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--color"]
    if len(args) != 2:
        sys.exit("Usage: python ascii_video.py [--color] input.(mp4|jpg|png) output.(mp4|png)")
    is_color = "--color" in sys.argv[1:]
    if Path(args[0]).suffix.lower() in IMAGE_EXTS:
        convert_image(args[0], args[1], color=is_color)
    else:
        main(args[0], args[1], color=is_color)
