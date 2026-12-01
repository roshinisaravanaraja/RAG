import os
import uuid

from flask import Flask, request, render_template
from werkzeug.utils import secure_filename

from phase1.document_loader import load_document
from phase1.text_splitter import split_text
from phase1.vector_store import store_chunks
from phase2.query import process_query

app = Flask(__name__)

UPLOAD_FOLDER = "data/uploads"
ALLOWED_EXTENSIONS = {"pdf", "txt"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        file = request.files.get("file")

        if not file or file.filename == "":
            message = "Please select a file."

        elif not allowed_file(file.filename):
            message = "Only PDF and TXT files are allowed."

        else:
            filename = secure_filename(file.filename)

            unique_id = uuid.uuid4().hex[:8]
            stored_filename = f"{unique_id}_{filename}"

            file_path = os.path.join(
                UPLOAD_FOLDER, stored_filename
            )

            file.save(file_path)

            try:
                text = load_document(file_path)

                if not text.strip():
                    message = "No readable text found."

                else:
                    chunks = split_text(text)

                    count = store_chunks(chunks, unique_id)

                    message = (
                        f"Success! {count} chunks stored in ChromaDB."
                    )

            except Exception as e:
                message = f"Processing error: {e}"

    return render_template(
        "index.html",
        message=message
    )


@app.route("/ask", methods=["POST"])
def ask():

    question = request.form.get("question", "").strip()

    if not question:
        return render_template(
            "index.html",
            error="Please enter a question."
        )

    try:
        result = process_query(question)

        return render_template(
            "index.html",
            question=question,
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception as e:
        return render_template(
            "index.html",
            question=question,
            error=f"Error: {e}"
        )


if __name__ == "__main__":
    app.run(debug=True)