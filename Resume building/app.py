from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/screening")
def screening():
    return render_template("register.html")


@app.route("/screen", methods=["POST"])
def screen():

    name = request.form["name"]
    email = request.form["email"]
    qualification = request.form["qualification"]
    experience = request.form["experience"]
    skills = request.form["skills"]
    jobrole = request.form["jobrole"]

    resume_skills = [s.strip().lower() for s in skills.split(",")]

    jobs = {
        "python developer": ["python", "django", "sql"],
        "java developer": ["java", "spring", "sql"],
        "web developer": ["html", "css", "javascript"],
        "data analyst": ["python", "excel", "sql"]
    }

    required_skills = jobs.get(jobrole.lower(), [])

    if not required_skills:
        return "Invalid Job Role"

    matched = 0
    missing = []

    for skill in required_skills:
        if skill in resume_skills:
            matched += 1
        else:
            missing.append(skill)

    score = (matched / len(required_skills)) * 100

    if score >= 80:
        result = "Selected"
    elif score >= 60:
        result = "Shortlisted"
    elif score >= 40:
        result = "Screening"
    else:
        result = "Not Eligible"

    return render_template(
        "result.html",
        name=name,
        email=email,
        qualification=qualification,
        experience=experience,
        jobrole=jobrole,
        score=score,
        result=result,
        missing=missing
    )


if __name__ == "__main__":
    app.run(debug=True)