
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5A0,50:00C9FF,100:8A2BE2&height=220&section=header&text=ASCII%20VIDEO&fontSize=65&fontColor=ffffff&fontAlignY=38&desc=Turn%20Videos%20Into%20Living%20ASCII%20Art&descAlignY=60&animation=fadeIn" width="100%" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00F5A0&center=true&vCenter=true&width=650&lines=Transform+Videos+Into+ASCII+Art;Black+%26+White+%7C+Full+Color;Original+Audio+Preserved;Powered+By+Python+%26+FFmpeg" />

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

**A powerful browser-based ASCII video converter.**

Convert ordinary videos into beautiful animated ASCII art in
**Black & White or Full Color**, while preserving original audio.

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
    A["📁 Upload Video"] --> B["🎞️ Extract Frames"]
    B --> C["🖼️ Resize & Enhance"]
    C --> D["🔠 Map Pixels to ASCII"]
    D --> E{"Select Mode"}
    E --> F["⚫ Black & White"]
    E --> G["🌈 Full Color"]
    F --> H["🎬 FFmpeg Encoding"]
    G --> H
    H --> I["🎵 Merge Original Audio"]
    I --> J["📥 Download ASCII MP4"]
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

1. Upload or drag and drop your video.
2. Preview the selected video.
3. Select Black & White or Color mode.
4. Click **Convert to ASCII**.
5. Wait for the conversion to finish.
6. Preview and download your ASCII video.

---

## 📏 Supported Formats & Limits

| Configuration | Supported Value |
|---|---|
| MP4 | ✅ |
| MOV | ✅ |
| AVI | ✅ |
| MKV | ✅ |
| WEBM | ✅ |
| Maximum duration | 30 seconds |
| Maximum upload size | 50 MB |
| Output video | H.264 MP4 |
| Audio | AAC |
| Character width | 140 columns |

---

## 🖥️ CLI Usage

Convert videos directly from your terminal.

**Black & White:**

```bash
python ascii_video.py input.mp4 output_bw.mp4
```

**Full Color:**

```bash
python ascii_video.py --color input.mp4 output_color.mp4
```

---

## 🔐 Privacy & Storage

- No database required.
- No external cloud storage.
- Uploaded source videos are deleted after processing.
- Converted videos are automatically cleaned up after one hour when a conversion request triggers cleanup.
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
