# ASCII_Video — ASCII Art Video Maker

Turn any short video into a stunning **Black & White** or **Color** ASCII art video directly in your browser — with **original audio preserved** and a modern dark neon UI.

---

## Features

- **Two Output Modes**
  - **Black & White** — Classic crisp monochrome ASCII rendering.
  - **Color** — Colors every ASCII character using the original video frame's RGB/BGR values.
- **Original Audio Preserved** — Automatically keeps the source audio track (AAC) when present.
- **Modern Neon UI** — Glassmorphic green-to-purple gradient-border card over custom anime neon artwork (`static/bg.jpg`), responsive across desktop and mobile.
- **Drag & Drop + Live Preview** — Preview the selected video thumbnail, file size, and duration before converting (with instant warning if the clip exceeds 30 seconds).
- **Real-Time Processing Feedback** — Button spinner, live elapsed timer, and animated progress bar during conversion.
- **Auto Cleanup** — Uploaded source files are deleted immediately after processing; converted outputs older than 1 hour are automatically removed.
- **CLI Support** — Convert videos directly from the terminal with `ascii_video.py`.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Video Processing | OpenCV (`opencv-python`), NumPy |
| Glyph Rendering | Pillow (`PIL`) |
| Video/Audio Encoding | FFmpeg via `imageio-ffmpeg` (`libx264` + `aac`) |
| Frontend | HTML5, CSS3, Vanilla JavaScript |

---

## Project Structure

```text
ascii-video-creater/
├── app.py                  # Flask server (upload, validation, conversion, cleanup)
├── ascii_video.py          # Core ASCII video converter (also usable via CLI)
├── requirements.txt        # Python dependencies
├── .gitignore              # Excludes uploads/, outputs/, __pycache__/, etc.
├── templates/
│   └── index.html          # Main web UI page
├── static/
│   ├── style.css           # Neon glassmorphic styling & responsive layout
│   ├── script.js           # Drag-and-drop, preview, timer, fetch & download logic
│   └── bg.jpg              # Background artwork
├── uploads/                # Temporary uploaded videos (auto-created, deleted after use)
└── outputs/                # Generated ASCII MP4 files (auto-created, cleaned after 1 hr)
```

---

## Limits & Supported Formats

| Setting | Value |
|---|---|
| Supported formats | `.mp4`, `.mov`, `.avi`, `.mkv`, `.webm` |
| Max video duration | `30` seconds |
| Max upload size | `50 MB` |
| Output format | H.264 MP4 (`yuv420p`) + AAC audio |
| Character width | `140` columns (configurable in `ascii_video.py`) |
| Character ramp | `" .,:;i1tfLCG08@"` (dark → bright) |

---

## Local Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/Abhi-web/ascii-video-creater.git
cd ascii-video-creater
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** On Windows, make sure Python is installed with **"Add Python to PATH"** checked. `imageio-ffmpeg` bundles an FFmpeg binary automatically, so no separate FFmpeg install is required.

### 4. Start the server
```bash
python app.py
```

### 5. Open in your browser
```text
http://127.0.0.1:5000
```

1. Drop or select a video file (max 30s / 50 MB).
2. Choose **Black & White** or **Color**.
3. Click **Convert to ASCII**.
4. Preview the result and click **Download video** (`ascii_bw_video.mp4` or `ascii_color_video.mp4`).

Press `Ctrl + C` in the terminal to stop the server.

---

## CLI Usage (Without Web UI)

You can run the converter directly from the command line:

```bash
# Black & White ASCII video
python ascii_video.py input.mp4 output_bw.mp4

# Color ASCII video
python ascii_video.py --color input.mp4 output_color.mp4
```

---

## API Reference

### `GET /`
Serves the main web application (`templates/index.html`).

### `POST /convert`
Converts an uploaded video into an ASCII art MP4.

- **Content-Type:** `multipart/form-data`
- **Form Fields:**
  - `video` *(required)* — video file (`.mp4`, `.mov`, `.avi`, `.mkv`, `.webm`, max 50 MB, max 30s)
  - `mode` *(optional)* — `"bw"` or `"color"` (defaults to `"bw"`)

**Success Response (`200 OK`):**
```json
{
  "url": "/outputs/<job_id>.mp4"
}
```

**Error Responses:**
- `400 Bad Request` — missing file, unsupported format, unreadable video, or duration over 30 seconds
- `413 Payload Too Large` — file exceeds 50 MB
- `500 Internal Server Error` — conversion failure

### `GET /outputs/<name>`
Serves a generated `.mp4` file from the `outputs/` directory.

---

## How It Works

1. **Font & Tile Caching** — Loads a monospace font (`consolab.ttf`, `consola.ttf`, `DejaVuSansMono-Bold.ttf`, `Menlo.ttc`, or Pillow's default font) and pre-renders every character in `CHARS` once as a grayscale NumPy tile for fast frame generation.
2. **Contrast Enhancement** — Each frame is converted to grayscale, resized to `140 × rows`, and enhanced with CLAHE (`clipLimit=2.0`, `tileGridSize=(8, 8)`) so details stay sharp.
3. **ASCII Frame Assembly** — Pixel brightness selects the character tile index; NumPy reshapes all tiles into a full frame in a single vectorized pass.
4. **Colorization (Color Mode)** — Resizes the original BGR frame to the character grid, repeats each pixel color across its glyph cell, and multiplies it by the glyph mask (`uint16 // 255`).
5. **FFmpeg Piping** — Raw frames (`gray` or `bgr24`) are streamed straight into FFmpeg via `stdin` and muxed with the original audio track (`-map 1:a?`, `-c:v libx264`, `-crf 30`, `-pix_fmt yuv420p`, `-c:a aac`, `-shortest`).

---

## Storage & Privacy

- **Local temporary storage only:** No database or external cloud storage is used.
- **`uploads/`** — Source video is deleted immediately in a `finally` block once conversion finishes or fails.
- **`outputs/`** — Converted MP4 files stay on the server disk temporarily and any file older than **1 hour (3600s)** is automatically deleted when the next conversion request arrives.
- Both `uploads/` and `outputs/` are excluded from Git via `.gitignore`.

---

## Customization

Edit constants at the top of `ascii_video.py` and `app.py`:

| File | Constant | Default | Description |
|---|---|---|---|
| `ascii_video.py` | `COLUMNS` | `140` | ASCII grid width (higher = sharper, slower) |
| `ascii_video.py` | `CHARS` | `" .,:;i1tfLCG08@"` | Character ramp from dark to bright |
| `ascii_video.py` | `load_font(size=12)` | `12` | Monospace glyph pixel size |
| `app.py` | `MAX_SECONDS` | `30` | Maximum allowed video length |
| `app.py` | `MAX_CONTENT_LENGTH` | `50 * 1024 * 1024` | Maximum upload file size (50 MB) |
| `app.py` | `ALLOWED` | `.mp4 .mov .avi .mkv .webm` | Allowed file extensions |

---

## Deployment Notes

- This project uses OpenCV + FFmpeg, so it requires a Python server environment (**Render**, **Railway**, **Hugging Face Spaces**, or a **VPS**) rather than static/serverless platforms like Vercel or Netlify.
- For production, run with a WSGI server such as **Gunicorn** instead of Flask's development server:
  ```bash
  pip install gunicorn
  gunicorn -w 2 --timeout 180 app:app
  ```
- On free ephemeral cloud tiers, files in `outputs/` are cleared when the container restarts. For persistent storage or scaling across multiple servers, upload converted outputs to cloud object storage (e.g., **Cloudflare R2**, **AWS S3**, **Backblaze B2**, or **Supabase Storage**).
- For high concurrent traffic, add a background task queue (e.g., **Celery** or **RQ** with Redis) so simultaneous video conversions do not overload CPU/RAM.

---

## Troubleshooting

- **Conversion feels slow:** Lower `COLUMNS` in `ascii_video.py` (for example from `140` to `100`) or use shorter clips.
- **`DejaVuSansMono` / font fallback on Linux:** Install `fonts-dejavu-core` (`sudo apt install fonts-dejavu-core`) for crisp monospace rendering on Linux servers.
- **Browser shows old UI after updating:** Do a hard refresh (`Ctrl + F5` on Windows, `Cmd + Shift + R` on macOS).
- **Large files rejected (`413`):** Keep uploads under `50 MB` or raise `MAX_CONTENT_LENGTH` in `app.py`.

---

## Author

Made with care by **Abhishek Kushwaha** — [GitHub](https://github.com/Abhi-web)
