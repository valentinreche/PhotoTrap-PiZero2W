from flask import Flask, render_template, send_from_directory, request, jsonify, send_file
import os, shutil, zipfile, io
from datetime import datetime

app = Flask(__name__)

MEDIA_FOLDER = "media"
TRASH_FOLDER = "trash"
IMAGE_EXT = (".jpg", ".jpeg", ".png")
VIDEO_EXT = (".mp4", ".webm", ".h264", ".avi")

os.makedirs(MEDIA_FOLDER, exist_ok=True)
os.makedirs(TRASH_FOLDER, exist_ok=True)

def file_info(folder, name):
    s = os.stat(os.path.join(folder, name))
    return {
        "name": name,
        "size": f"{s.st_size/1024:.0f} KB",
        "date": datetime.fromtimestamp(s.st_mtime).strftime("%d/%m/%Y %H:%M"),
        "is_video": name.lower().endswith(VIDEO_EXT),
    }

@app.route("/")
def index():
    files = sorted(os.listdir(MEDIA_FOLDER), reverse=True)
    media = [file_info(MEDIA_FOLDER, f) for f in files if f.lower().endswith(IMAGE_EXT + VIDEO_EXT)]
    return render_template("index.html", media=media)

@app.route("/trash")
def trash():
    files = sorted(os.listdir(TRASH_FOLDER), reverse=True)
    media = [file_info(TRASH_FOLDER, f) for f in files if f.lower().endswith(IMAGE_EXT + VIDEO_EXT)]
    return render_template("trash.html", media=media)

@app.route("/media/<filename>")
def serve_media(filename):
    return send_from_directory(MEDIA_FOLDER, filename)

@app.route("/trash-media/<filename>")
def serve_trash(filename):
    return send_from_directory(TRASH_FOLDER, filename)

@app.route("/api/trash", methods=["POST"])
def move_to_trash():
    moved = []
    for name in request.json.get("files", []):
        safe = os.path.basename(name)
        src = os.path.join(MEDIA_FOLDER, safe)
        if os.path.exists(src):
            shutil.move(src, os.path.join(TRASH_FOLDER, safe))
            moved.append(safe)
    return jsonify(moved=moved)

@app.route("/api/restore", methods=["POST"])
def restore():
    restored = []
    for name in request.json.get("files", []):
        safe = os.path.basename(name)
        src = os.path.join(TRASH_FOLDER, safe)
        if os.path.exists(src):
            shutil.move(src, os.path.join(MEDIA_FOLDER, safe))
            restored.append(safe)
    return jsonify(restored=restored)

@app.route("/api/delete", methods=["POST"])
def delete():
    deleted = []
    for name in request.json.get("files", []):
        safe = os.path.basename(name)
        path = os.path.join(TRASH_FOLDER, safe)
        if os.path.exists(path):
            os.remove(path)
            deleted.append(safe)
    return jsonify(deleted=deleted)

@app.route("/api/download", methods=["POST"])
def download():
    files = [os.path.basename(n) for n in request.json.get("files", [])]
    folder = TRASH_FOLDER if request.json.get("folder") == "trash" else MEDIA_FOLDER
    if len(files) == 1:
        return send_file(os.path.join(folder, files[0]), as_attachment=True)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in files:
            path = os.path.join(folder, name)
            if os.path.exists(path):
                zf.write(path, name)
    buf.seek(0)
    return send_file(buf, mimetype="application/zip", as_attachment=True,
                     download_name=f"phototrap_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
