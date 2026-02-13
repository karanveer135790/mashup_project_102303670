from flask import Flask, render_template, request
import os
import zipfile
import yagmail

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    singer = request.form["singer"]
    number = request.form["number"]
    duration = request.form["duration"]
    email = request.form["email"]

    output_file = "result.mp3"

    # run CLI only when form submitted
    os.system(f'python 102303670.py "{singer}" {number} {duration} {output_file}')

    zip_name = "result.zip"

    with zipfile.ZipFile(zip_name, "w") as z:
        z.write(f"outputs/{output_file}")

    yag = yagmail.SMTP("yourgmail@gmail.com", "APP_PASSWORD")

    yag.send(
        to=email,
        subject="Mashup File",
        contents="Your mashup is attached",
        attachments=zip_name
    )

    return "Mashup sent successfully!"


if __name__ == "__main__":
    app.run(debug=True)