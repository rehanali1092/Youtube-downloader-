from flask import Flask, render_template, request, jsonify
import threading
import uuid
import os
import yt_dlp

app = Flask(__name__)
progress_data = {}

DOWNLOAD_DIR = os.path.join(os.getcwd(), 'downloads')
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_video(url, format_code, download_id, is_playlist=False):
    output_template = os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s')

    ydl_opts = {
        'format': format_code,
        'outtmpl': output_template,
        'noplaylist': not is_playlist,
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,
        'progress_hooks': [lambda d: progress_hook(d, download_id)],
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoRemuxer',
            'preferedformat': 'mp4'
        }]
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if 'entries' in info:
                total = len(info['entries'])
                progress_data[download_id]['total_videos'] = total
                for idx, entry in enumerate(info['entries'], 1):
                    progress_data[download_id]['current_video'] = f"{entry['title']} ({idx}/{total})"
                    ydl.download([entry['webpage_url']])
            else:
                progress_data[download_id]['current_video'] = info['title']
                ydl.download([url])
            progress_data[download_id]['status'] = 'finished'
    except Exception as e:
        progress_data[download_id]['status'] = 'error'
        progress_data[download_id]['error'] = str(e)

def progress_hook(d, download_id):
    if d['status'] == 'downloading':
        progress_data[download_id].update({
            'status': 'downloading',
            'downloaded_bytes': d.get('downloaded_bytes', 0),
            'total_bytes': d.get('total_bytes', 1)
        })
    elif d['status'] == 'finished':
        progress_data[download_id]['status'] = 'processing'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_formats', methods=['POST'])
def get_formats():
    return jsonify({
        'formats': [
            {'format_id': 'bestvideo+bestaudio/best', 'label': 'Best (video+audio, auto)'},
            {'format_id': 'bestvideo[height=360]+bestaudio/best[height=360]', 'label': '360p (video+audio)'},
            {'format_id': 'bestvideo[height=480]+bestaudio/best[height=480]', 'label': '480p (video+audio)'},
            {'format_id': 'bestvideo[height=720]+bestaudio/best[height=720]', 'label': '720p (video+audio)'},
            {'format_id': 'bestvideo[height=1080]+bestaudio/best[height=1080]', 'label': '1080p (video+audio)'},
        ]
    })

@app.route('/download', methods=['POST'])
def download():
    url = request.form['url']
    format_code = request.form['format']
    is_playlist = request.form.get('playlist') == 'on'

    download_id = str(uuid.uuid4())
    progress_data[download_id] = {'status': 'starting'}

    thread = threading.Thread(target=download_video, args=(url, format_code, download_id, is_playlist))
    thread.start()

    return jsonify({'download_id': download_id})

@app.route('/progress/<download_id>')
def progress(download_id):
    return jsonify(progress_data.get(download_id, {'status': 'not_found'}))

if __name__ == '__main__':
    app.run(debug=True)