import os
import time
import pandas as pd
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename

from ocr_engine import extract_text, draw_boxes

app = Flask(__name__)

UPLOAD_FOLDER = "Uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]
    language = request.form.get("language", "en")

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    start_time = time.time()

    rows, summary = extract_text(filepath, language)

    summary["processing_time"] = round(time.time() - start_time, 2)
    summary["file_name"] = filename

    return jsonify({
        "rows": rows,
        "summary": summary,
        "image": draw_boxes(filepath, language)
    })


@app.route("/download_excel", methods=["POST"])
def download_excel():

    rows = request.get_json()["rows"]

    excel_file = os.path.join(
        app.config["UPLOAD_FOLDER"],
        "ocr_result.xlsx"
    )

    pd.DataFrame(rows).to_excel(
        excel_file,
        index=False
    )

    return send_file(
        excel_file,
        as_attachment=True
    )

if __name__ == "__main__":
    import socket
    import threading
    import webbrowser

    def open_browser():
        while True:
            try:
                socket.create_connection(("127.0.0.1", 5000), timeout=1).close()
                break
            except OSError:
                time.sleep(0.5)
        webbrowser.open("http://127.0.0.1:5000")

    # Stops a second tab opening when debug mode reloads
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        threading.Thread(target=open_browser, daemon=True).start()

    app.run(debug=True)