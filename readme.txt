YouTube Video & Playlist Downloader (Flask Web App)

This project is a simple and powerful YouTube downloader built with Python Flask, yt-dlp, and a colorful HTML + CSS interface.

It allows users to:
- Download YouTube videos or playlists
- Choose video quality up to 1080p
- Download audio as MP3
- Track real-time download progress

---------------------------------------------------

Project Structure

youtube_downloader/
│
├── app.py                ← Flask backend logic
├── main.py               ← App entry point
├── requirements.txt      ← All required packages
├── static/
│   └── style.css         ← CSS styling
├── templates/
│   └── index.html        ← Frontend UI

---------------------------------------------------

Requirements

To run this project locally, make sure you have:

- Python 3.9+
- pip (Python package installer)
- ffmpeg installed and available in your system PATH

---------------------------------------------------

Install Dependencies

pip install -r requirements.txt

---------------------------------------------------

How to Run the App

1. Clone this repo or download the ZIP.
2. Open the project folder in your terminal or VS Code.
3. Run the app with:

   python main.py

4. Open your browser and go to:

   http://127.0.0.1:5000

---------------------------------------------------

Features

- Download YouTube videos and audio
- Choose resolution (180p to 1080p)
- Download entire playlists
- Real-time download progress bar
- Merged MP4 or MP3 output

---------------------------------------------------

Notes

- Ensure ffmpeg is installed and accessible via the system PATH.
- The downloaded files will be saved in the same directory as the app.

---------------------------------------------------

Developer

Author: Rehan Ali (aka Dear Papa 😎)
Tools Used: Python, Flask, yt-dlp, HTML, CSS

---------------------------------------------------

Support

If you found this useful, feel free to star the repo and share it with others!
