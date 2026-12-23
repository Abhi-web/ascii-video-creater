"""Turn a video into an ASCII art video (keeps the sound).
Install:  pip install opencv-python pillow numpy imageio-ffmpeg
Run:      python ascii_video.py input.mp4 output.mp4
"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CHARS = " .,:;i1tfLCG08@"   # dark -> bright
COLUMNS = 140          # more = more detail, but slower


def load_font(size=12):
    for name in ("consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf", "Menlo.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main(src, out, color=False):
    video = cv2.VideoCapture(src)
    if not video.isOpened():
        raise ValueError("Video open nahi hua")
    fps = video.get(cv2.CAP_PROP_FPS) or 30
    w = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    font = load_font()
    cw = round(font.getlength("M"))
    ch = sum(font.getmetrics()) - 1
    rows = max(2, round(h / w * COLUMNS * cw / ch))
    size = (COLUMNS * cw // 2 * 2, rows * ch // 2 * 2)  # MP4 needs even numbers

    # Draw each character once, then paste these tiles (much faster)
    tiles = []
    for c in CHARS:
        tile = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(tile).text((0, 0), c, fill=255, font=font)
        tiles.append(np.array(tile))
    tiles = np.stack(tiles)

    pix_fmt = "bgr24" if color else "gray"
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

    ffmpeg = subprocess.Popen(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", pix_fmt, "-s", f"{size[0]}x{size[1]}",
         "-r", str(fps), "-i", "-", "-i", src,
         "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "30",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out],
        stdin=subprocess.PIPE)

    count = 0
    while True:
        ok, frame = video.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        small = cv2.resize(gray, (COLUMNS, rows), interpolation=cv2.INTER_AREA)
        small = clahe.apply(small)  # sharper contrast
        index = small.astype(int) * (len(CHARS) - 1) // 255
        art = tiles[index].transpose(0, 2, 1, 3).reshape(rows * ch, COLUMNS * cw)
        if color:
            small_bgr = cv2.resize(frame, (COLUMNS, rows), interpolation=cv2.INTER_AREA)
            color_grid = np.repeat(np.repeat(small_bgr, ch, axis=0), cw, axis=1)
            art = (color_grid.astype(np.uint16) * art[:, :, None] // 255).astype(np.uint8)
        ffmpeg.stdin.write(art[:size[1], :size[0]].tobytes())
        count += 1
        if count % 100 == 0:
            print(f"{count} frames done")

    video.release()
    ffmpeg.stdin.close()
    if ffmpeg.wait() != 0:
        raise RuntimeError("Video ban nahi paya")
    print(f"Saved {out} ({count} frames)")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--color"]
    if len(args) != 2:
        sys.exit("Usage: python ascii_video.py [--color] input.mp4 output.mp4")
    main(args[0], args[1], color="--color" in sys.argv[1:])
