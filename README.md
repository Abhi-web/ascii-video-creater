
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5A0,50:00C9FF,100:8A2BE2&height=220&section=header&text=ASCII%20VIDEO&fontSize=65&fontColor=ffffff&fontAlignY=38&desc=Turn%20Videos%20%26%20Photos%20Into%20Living%20ASCII%20Art&descAlignY=60&animation=fadeIn" width="100%" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00F5A0&center=true&vCenter=true&width=650&lines=Transform+Videos+%26+Photos+Into+ASCII+Art;HD+ASCII+Portrait+Generator+(PNG+%2B+TXT);Black+%26+White+%7C+Full+Color;Original+Audio+Preserved;Powered+By+Python+%26+FFmpeg" />

<br/>

<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/stars/Abhi-web/ascii-video-creater?style=for-the-badge&color=00F5A0&labelColor=101010" />
</a>
<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/forks/Abhi-web/ascii-video-creater?style=for-the-badge&color=8A2BE2&labelColor=101010" />
</a>
<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/license/Abhi-web/ascii-video-creater?style=for-the-badge&color=00C9FF&labelColor=101010" />
</a>

<br/><br/>

**A powerful browser-based ASCII video & image portrait converter.**

Convert ordinary videos and photos into crisp, high-clarity ASCII art in
**Black & White or Full Color**, with original audio preserved for videos and downloadable **PNG + copyable TXT** for portraits.

<br/>

[🚀 Explore Repository](https://github.com/Abhi-web/ascii-video-creater) 
&nbsp; • &nbsp;
[🐛 Report Bug](https://github.com/Abhi-web/ascii-video-creater/issues)

</div>

---

## ✨ What is ASCII Video?

ASCII Video transforms your regular video frames into artistic text-based visuals.

Every frame is recreated using carefully selected ASCII characters based on pixel brightness and original RGB colors.

The result? A unique retro-terminal-inspired video experience.

<div align="center">

| ⚫ Black & White | 🌈 Full Color |
|:---:|:---:|
| Classic monochrome ASCII | RGB colored characters |
| Sharp text-based visuals | Original frame colors |

</div>

---

## 🎬 Preview

<div align="center">

<!-- Replace these with your actual project screenshots/GIFs -->

<img src="static/demo.gif" width="90%" alt="ASCII Video Demo" />

**From normal video to ASCII art — instantly!**

</div>

---

## 🚀 Features

<table>
<tr>
<td width="50%">

### 🎨 Dual Rendering Modes
- Black & White ASCII
- Full RGB Color ASCII
- Custom character mapping
- Adjustable character width

</td>
<td width="50%">

### 🎵 Original Audio
- Preserves original audio
- AAC audio encoding
- H.264 MP4 output
- Synchronized video output

</td>
</tr>
<tr>
<td>

### ⚡ Live Processing
- Real-time progress feedback
- Animated loading spinner
- Elapsed time counter
- Video preview before conversion

</td>
<td>

### 💎 Modern Interface
- Neon gradient UI
- Glassmorphism effects
- Responsive design
- Drag & Drop upload

</td>
</tr>
<tr>
<td>

### 🖼️ HD Image Portraits
- Convert JPG, JPEG, PNG & WEBP
- Low (`140`), Medium (`200`), High (`260`) detail
- Tight glyph spacing & edge sharpening
- Download HD PNG + copy/download `.txt`
- Auto EXIF rotation for mobile photos

</td>
<td>

### 🎯 Smart Auto-Detection
- Switchable Video & Image tabs
- Drag & drop auto-detects file type
- Live thumbnail, size & duration/resolution preview
- Vibrant HSV color lift on dark backgrounds

</td>
</tr>
<tr>
<td>

### 🔒 Privacy First
- Temporary local storage
- Automatic source cleanup
- Output expiration
- No external cloud storage

</td>
<td>

### 💻 CLI Support
- Terminal-based conversion
- Python-powered processing
- Configurable parameters
- Reusable conversion engine

</td>
</tr>
</table>

---

## 🛠️ Tech Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,flask,opencv,html,css,js&theme=dark" />

<br/><br/>

| Technology | Purpose |
|:---|:---|
| Python 3 | Core processing |
| Flask | Backend API |
| OpenCV | Video frame processing |
| NumPy | Vectorized operations |
| Pillow | ASCII glyph rendering |
| FFmpeg | Video and audio encoding |
| HTML5 / CSS3 | Frontend interface |
| JavaScript | Interactive UI |

</div>

---

## ⚙️ How It Works

<div align="center">

```mermaid
flowchart TD
    A["📁 Upload Video or Image"] --> B{"File Type?"}
    B -->|"Video"| C["🎞️ Extract Frames"]
    C --> D["🖼️ Resize & Enhance (CLAHE)"]
    D --> E["🔠 Map Pixels to ASCII"]
    E --> F{"Select Mode"}
    F -->|"B&W"| G["⚫ Grayscale ASCII"]
    F -->|"Color"| H["🌈 RGB ASCII"]
    G --> I["🎬 FFmpeg Encode + Audio"]
    H --> I
    I --> J["📥 Download ASCII MP4"]

    B -->|"Image"| K["📐 EXIF Fix & Resize"]
    K --> L["✨ Edge Sharpen & Contrast Stretch"]
    L --> M["🔠 Tight Portrait ASCII (140/200/260)"]
    M --> N["📥 Download HD PNG / Copy TXT"]
```

</div>

---

## 📦 Project Structure

```text
ascii-video-creater/
│
├── app.py
├── ascii_video.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   ├── script.js
│   ├── bg.jpg
│   └── demo.gif
│
├── uploads/
└── outputs/
```

---

## 💻 Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/Abhi-web/ascii-video-creater.git

cd ascii-video-creater
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Windows:**

```powershell
venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Application

```bash
python app.py
```

### 5. Open Browser

```text
http://127.0.0.1:5000
```

---

## 🎮 How to Use

### 🎬 Video to ASCII
1. Select the **Video to ASCII** tab (or drag and drop any supported video).
2. Preview the selected video thumbnail, size, and duration.
3. Choose **Black & White** or **Color** mode.
4. Click **Convert to ASCII**.
5. Preview and download your ASCII MP4 (`ascii_bw_video.mp4` or `ascii_color_video.mp4`).

### 🖼️ Image Portrait to ASCII
1. Select the **Image Portrait** tab (or drag and drop any JPG, PNG, or WEBP photo).
2. Preview the photo thumbnail and resolution.
3. Choose **Black & White** or **Color** mode.
4. Pick a **Portrait Detail** level: **Low (`140`)**, **Medium (`200`)**, or **High (`260`)**.
5. Click **Create ASCII Portrait**.
6. Download the HD **PNG**, **Copy ASCII Text**, or download the **`.txt`** file.

---

## 📏 Supported Formats & Limits

| Configuration | Supported Value |
|---|---|
| Video formats | MP4, MOV, AVI, MKV, WEBM |
| Image formats | JPG, JPEG, PNG, WEBP |
| Maximum video duration | 30 seconds |
| Maximum upload size | 50 MB |
| Output video | H.264 MP4 (`yuv420p`) + AAC audio |
| Output image | Crisp PNG + `.txt` ASCII text |
| Video character width | 140 columns |
| Portrait detail presets | 140 (Low), 200 (Medium), 260 (High) |

---

## 🖥️ CLI Usage

Convert videos or photos directly from your terminal.

**Video (Black & White):**

```bash
python ascii_video.py input.mp4 output_bw.mp4
```

**Video (Full Color):**

```bash
python ascii_video.py --color input.mp4 output_color.mp4
```

**Image Portrait (Black & White):**

```bash
python ascii_video.py portrait.jpg portrait_bw.png
```

**Image Portrait (Full Color):**

```bash
python ascii_video.py --color portrait.jpg portrait_color.png
```

---

## 🔐 Privacy & Storage

- No database required.
- No external cloud storage.
- Uploaded source files are deleted immediately after processing.
- Generated `.mp4`, `.png`, and `.txt` outputs are automatically cleaned up after one hour when a conversion request triggers cleanup.
- Temporary directories are excluded from Git.

---

## 🌐 Deployment

This project requires a Python-compatible server.

Recommended platforms:

- Render
- Railway
- Hugging Face Spaces
- VPS

For production, use Gunicorn instead of Flask's development server.

```bash
pip install gunicorn

gunicorn -w 2 --timeout 180 app:app
```

---

## 👨‍💻 Author

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&height=3" width="100%"/>

### Abhishek Kushwaha

**Python Developer | Web Developer | Creative Builder**

Building creative tools with Python and modern web technologies.

<a href="https://github.com/Abhi-web">
<img src="https://img.shields.io/badge/GitHub-Abhi--web-181717?style=for-the-badge&logo=github" />
</a>

<br/><br/>

**⭐ If you like this project, don't forget to give it a star!**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5A0,50:00C9FF,100:8A2BE2&height=120&section=footer" width="100%"/>

</div>
