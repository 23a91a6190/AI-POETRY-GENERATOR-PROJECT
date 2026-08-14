import os
import tempfile

from flask import Flask, render_template, request, send_file
from poetry import generate_poem

from database import (
    create_database,
    save_poem,
    get_all_poems,
    clear_history,
    delete_poem
)

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

# Create database when application starts
create_database()


@app.route("/", methods=["GET", "POST"])
def home():

    poem = ""

    if request.method == "POST":

        theme = request.form["theme"].strip()
        emotion = request.form["emotion"]
        style = request.form["style"]
        length = request.form["length"]

        if theme == "":
            poem = "Please enter a poem theme."

        else:
            try:
                poem = generate_poem(
                    theme,
                    emotion,
                    style,
                    length
                )

                save_poem(
                    theme,
                    emotion,
                    style,
                    length,
                    poem
                )

            except Exception as e:
                poem = f"Error:\n\n{str(e)}"

    poems = get_all_poems()

    return render_template(
        "index.html",
        poem=poem,
        poems=poems
    )


@app.route("/download_txt", methods=["POST"])
def download_txt():

    poem = request.form["poem"]

    fd, filepath = tempfile.mkstemp(suffix=".txt")
    os.close(fd)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(poem)

    response = send_file(
        filepath,
        as_attachment=True,
        download_name="poem.txt",
        mimetype="text/plain"
    )

    try:
        os.remove(filepath)
    except OSError:
        pass

    return response


@app.route("/download_pdf", methods=["POST"])
def download_pdf():

    poem = request.form["poem"]

    fd, filepath = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)

    doc = SimpleDocTemplate(filepath)
    styles = getSampleStyleSheet()

    story = []

    for line in poem.split("\n"):
        if line.strip():
            story.append(Paragraph(line, styles["BodyText"]))
        else:
            story.append(Paragraph("<br/>", styles["BodyText"]))

    doc.build(story)

    response = send_file(
        filepath,
        as_attachment=True,
        download_name="poem.pdf",
        mimetype="application/pdf"
    )

    try:
        os.remove(filepath)
    except OSError:
        pass

    return response


@app.route("/clear_history", methods=["POST"])
def clear_poems():

    clear_history()

    return render_template(
        "index.html",
        poem="",
        poems=get_all_poems()
    )


@app.route("/delete_poem/<int:poem_id>", methods=["POST"])
def remove_poem(poem_id):

    delete_poem(poem_id)

    return render_template(
        "index.html",
        poem="",
        poems=get_all_poems()
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=False
    )