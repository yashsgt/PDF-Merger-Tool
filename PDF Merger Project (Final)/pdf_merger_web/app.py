from flask import Flask, render_template, request, send_file
from PyPDF2 import PdfWriter
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/merge", methods=["POST"])
def merge():
    files = request.files.getlist("pdf_files")

    if not files or files[0].filename == "":
        return "No files selected"

    merger = PdfWriter()

    for file in files:
        if file.filename.endswith(".pdf"):
            merger.append(file)

    unique_name = f"Merged_{uuid.uuid4().hex}.pdf"
    output_path = os.path.join(UPLOAD_FOLDER, unique_name)

    merger.write(output_path)
    merger.close()

    return send_file(
        output_path,
        as_attachment=True,
        download_name="Merged_File.pdf",
        mimetype="application/pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)