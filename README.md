# ASCII Video Maker

## Chalane ke steps
1. Python install karo (python.org). Windows par "Add Python to PATH" tick karo.
2. Zip extract karo aur `ascii-website` folder Antigravity me kholo.
3. Terminal me (usi folder me):

       pip install -r requirements.txt
       python app.py

4. Browser me kholo: http://127.0.0.1:5000
5. Video daalo, "Convert to ASCII" dabao, phir download karo.

Band karne ke liye terminal me Ctrl+C.

## Files
- app.py - server (upload aur convert)
- ascii_video.py - video ko ASCII banata hai
- templates/index.html - page
- static/style.css - design
- static/script.js - drag-and-drop aur button

## Note
Ye abhi sirf aapke computer par chalti hai. Sab customers ke liye ise online
host karna hoga (aur ek saath kai videos ke liye queue lagani hogi).
