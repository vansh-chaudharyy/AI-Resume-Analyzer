from flask import Flask, render_template, request, send_file, session
import os
from pypdf import PdfReader
from analyzer import analyze_resume, generate_suggestions
from reportlab.pdfgen import canvas


app = Flask(__name__)

app.secret_key = "resume-ai-secret-key"


UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER



@app.route("/")
def home():

    return render_template("index.html")



@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]


    if file:

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )


        file.save(filepath)


        reader = PdfReader(filepath)

        text = ""


        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"



        analysis = analyze_resume(text)



        suggestions = generate_suggestions(
            analysis["missing_skills"]
        )



        session["score"] = analysis["score"]

        session["found_skills"] = analysis["found_skills"]

        session["missing_skills"] = analysis["missing_skills"]

        session["suggestions"] = suggestions



        return render_template(
            "result.html",
            score=analysis["score"],
            found_skills=analysis["found_skills"],
            missing_skills=analysis["missing_skills"],
            suggestions=suggestions
        )


    return "No file selected"




@app.route("/download")
def download():

    pdf_path = "resume_report.pdf"


    score = session.get("score", 0)

    found_skills = session.get(
        "found_skills",
        []
    )

    missing_skills = session.get(
        "missing_skills",
        []
    )

    suggestions = session.get(
        "suggestions",
        []
    )


    pdf = canvas.Canvas(pdf_path)


    pdf.setFont(
        "Helvetica-Bold",
        16
    )


    pdf.drawString(
        50,
        750,
        "AI Resume Analysis Report"
    )


    pdf.setFont(
        "Helvetica",
        12
    )


    y = 700


    pdf.drawString(
        50,
        y,
        f"Resume Score: {score}%"
    )


    y -= 40


    pdf.drawString(
        50,
        y,
        "Skills Found:"
    )


    y -= 25


    for skill in found_skills:

        pdf.drawString(
            70,
            y,
            "✓ " + skill
        )

        y -= 20



    y -= 20


    pdf.drawString(
        50,
        y,
        "Skills Missing:"
    )


    y -= 25


    for skill in missing_skills:

        pdf.drawString(
            70,
            y,
            "✗ " + skill
        )

        y -= 20



    y -= 20


    pdf.drawString(
        50,
        y,
        "AI Suggestions:"
    )


    y -= 25


    for suggestion in suggestions:

        pdf.drawString(
            70,
            y,
            "• " + suggestion
        )

        y -= 20



    pdf.save()


    return send_file(
        pdf_path,
        as_attachment=True
    )




if __name__ == "__main__":

    app.run(debug=True)