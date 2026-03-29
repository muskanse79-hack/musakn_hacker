from flask import Flask, render_template, request
import os
from datetime import datetime

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    video = request.files.get('video')
    if video:
        filename = f"vid_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mkv"
        save_path = os.path.join(UPLOAD_FOLDER, filename)
        video.save(save_path)
        return f"Saved: {filename}"
    return "No file", 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=2222)
