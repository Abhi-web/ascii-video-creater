

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5A0,50:00C9FF,100:8A2BE2&height=220&section=header&text=ASCII%20VIDEO&fontSize=65&fontColor=ffffff&fontAlignY=38&desc=Turn%20Videos%20%26%20Photos%20Into%20Living%20ASCII%20Art&descAlignY=60&animation=fadeIn" width="100%" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00F5A0&center=true&vCenter=true&width=750&lines=Transform+Videos+%26+Photos+Into+ASCII+Art;HD+ASCII+Portrait+Generator+(PNG+%2B+TXT);Black+%26+White+%7C+Full+Color;Original+Audio+Preserved;Powered+By+Python+%26+FFmpeg" />

<br/><br/>

<a href="https://ascii-video-creater.onrender.com">
<img src="https://img.shields.io/badge/🚀_LIVE_DEMO-TRY_NOW-00F5A0?style=for-the-badge&labelColor=101010" />
</a>

<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/badge/GITHUB-VIEW_SOURCE-8A2BE2?style=for-the-badge&logo=github&labelColor=101010" />
</a>

<br/><br/>

<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/stars/Abhi-web/ascii-video-creater?style=for-the-badge&color=00F5A0&labelColor=101010" />
</a>
<a href="https://github.com/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/forks/Abhi-web/ascii-video-creater?style=for-the-badge&color=8A2BE2&labelColor=101010" />
</a>
<a href="https://img.shields.io/github/license/Abhi-web/ascii-video-creater">
<img src="https://img.shields.io/github/license/Abhi-web/ascii-video-creater?style=for-the-badge&color=00C9FF&labelColor=101010" />
</a>

<br/><br/>

### 🌐 LIVE APPLICATION

<a href="https://ascii-video-creater.onrender.com">
<strong>https://ascii-video-creater.onrender.com</strong>
</a>

<br/>

**A powerful browser-based ASCII video & image portrait converter.**

Convert ordinary videos and photos into crisp, high-clarity ASCII art in
**Black & White or Full Color**, with original audio preserved for videos and downloadable **PNG + TXT** for portraits.

<br/>

[🚀 Launch Application](https://ascii-video-creater.onrender.com)
&nbsp; • &nbsp;
[📂 Explore Repository](https://github.com/Abhi-web/ascii-video-creater)
&nbsp; • &nbsp;
[🐛 Report Bug](https://github.com/Abhi-web/ascii-video-creater/issues)

</div>

---

## ✨ What is ASCII Video?

ASCII Video transforms your regular videos and images into artistic text-based visuals.

Every frame or image is recreated using carefully selected ASCII characters based on pixel brightness and original RGB colors.

The result? A unique retro-terminal-inspired visual experience.

<div align="center">

| ⚫ Black & White | 🌈 Full Color |
|:---:|:---:|
| Classic monochrome ASCII | RGB colored characters |
| Sharp text-based visuals | Original frame colors |

<br/>

**One tool. Two creative experiences.**

</div>

---

## 🎬 Project Preview

<div align="center">

<!-- Replace with your actual demo GIF -->

<img src="static/demo.gif" width="95%" alt="ASCII Video and Image Converter Demo"/>

**From ordinary media to extraordinary ASCII art!**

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

- Real-time processing feedback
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

- JPG, JPEG, PNG & WEBP support
- Low (140), Medium (200), High (260) detail
- Tight glyph spacing
- Edge sharpening
- HD PNG download
- Copy or download TXT
- Automatic EXIF rotation

</td>
<td>

### 🎯 Smart Auto-Detection

- Separate Video & Image tabs
- Automatic file type detection
- Live thumbnail preview
- File size and duration preview
- Image resolution preview
- Vibrant HSV color enhancement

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

```mermaid
flowchart TD
    A["📁 Upload Video or Image"] --> B{"File Type?"}

    B -->|"Video"| C["🎞️ Extract Frames"]
    C --> D["🖼️ Resize & Enhance"]
    D --> E["🔠 Map Pixels to ASCII"]
    E --> F{"Select Mode"}

    F -->|"B&W"| G["⚫ Grayscale ASCII"]
    F -->|"Color"| H["🌈 RGB ASCII"]

    G --> I["🎬 FFmpeg Encoding"]
    H --> I

    I --> J["🎵 Merge Original Audio"]
    J --> K["📥 Download ASCII MP4"]

    B -->|"Image"| L["📐 EXIF Fix & Resize"]
    L --> M["✨ Sharpen & Enhance Contrast"]
    M --> N["🔠 Generate ASCII Portrait"]
    N --> O["📥 Download PNG / TXT"]
```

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

**Windows (PowerShell):**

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

1. Select the **Video to ASCII** tab.
2. Upload or drag and drop a supported video.
3. Preview the thumbnail, size and duration.
4. Select Black & White or Color mode.
5. Click **Convert to ASCII**.
6. Preview and download your ASCII MP4.

### 🖼️ Image Portrait to ASCII

1. Select the **Image Portrait** tab.
2. Upload a JPG, PNG or WEBP image.
3. Preview the photo and resolution.
4. Choose Black & White or Color mode.
5. Select your preferred portrait detail:
   - Low: 140 columns
   - Medium: 200 columns
   - High: 260 columns
6. Click **Create ASCII Portrait**.
7. Download HD PNG, copy ASCII text or download TXT.

---

## 📏 Supported Formats & Limits

| Configuration | Supported Value |
|:---|:---|
| Video formats | MP4, MOV, AVI, MKV, WEBM |
| Image formats | JPG, JPEG, PNG, WEBP |
| Maximum video duration | 30 seconds |
| Maximum upload size | 50 MB |
| Output video | H.264 MP4 |
| Video audio | AAC |
| Output image | HD PNG |
| Text output | TXT |
| Video character width | 140 columns |
| Portrait detail presets | 140 / 200 / 260 |

---

## 🖥️ CLI Usage

Convert videos and images directly from your terminal.

### Video — Black & White

```bash
python ascii_video.py input.mp4 output_bw.mp4
```

### Video — Full Color

```bash
python ascii_video.py --color input.mp4 output_color.mp4
```

### Image — Black & White

```bash
python ascii_video.py portrait.jpg portrait_bw.png
```

### Image — Full Color

```bash
python ascii_video.py --color portrait.jpg portrait_color.png
```

---

## 🔐 Privacy & Storage

- No database required.
- No external cloud storage.
- Uploaded source files are deleted after processing.
- Generated MP4, PNG and TXT files are automatically cleaned up after one hour when a conversion request triggers cleanup.
- Temporary directories are excluded from Git.

---

## 🌐 Deployment

This project requires a Python-compatible server environment.

### Supported Deployment Platforms

<div align="center">

<img src="https://skillicons.dev/icons?i=render,railway,aws,docker&theme=dark" />

</div>

- Render
- Railway
- Hugging Face Spaces
- VPS

### Production Server

Use Gunicorn instead of Flask's development server.

```bash
pip install gunicorn

gunicorn -w 2 --timeout 180 app:app
```

**Note:** Free cloud instances may sleep during inactivity. Temporary files on ephemeral storage may also disappear after a restart.

---

## 🗺️ Roadmap

- [x] Black & White ASCII video
- [x] Full Color ASCII video
- [x] Original audio preservation
- [x] Browser-based video upload
- [x] Image to ASCII portraits
- [x] PNG and TXT export
- [x] Multiple portrait detail levels
- [ ] More character styles and fonts
- [ ] Additional image export options
- [ ] Batch image conversion
- [ ] Advanced video customization

---

## 👨‍💻 About the Developer

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&height=3" width="100%"/>

### Abhishek Kushwaha

**Python Developer | Web Developer | Creative Builder**

Building creative tools with Python and modern web technologies.

<a href="https://github.com/Abhi-web">
<img src="https://img.shields.io/badge/GitHub-Abhi--web-181717?style=for-the-badge&logo=github"/>
</a>

<br/><br/>

<a href="https://ascii-video-creater.onrender.com">
<img src="https://img.shields.io/badge/🚀_TRY_THE_LIVE_DEMO-00F5A0?style=for-the-badge&labelColor=101010"/>
</a>

<br/><br/>

**⭐ If you like this project, don't forget to give it a star!**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5A0,50:00C9FF,100:8A2BE2&height=120&section=footer" width="100%"/>

</div>

