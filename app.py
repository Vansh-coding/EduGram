from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "demo_secret"

# In-memory "database" (resets when server restarts)
users = {}
quizzes = {
    1: {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    }
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        if username not in users:
            users[username] = {"points": 0, "level": 1}
        session["username"] = username
        return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))
    user = users[session["username"]]
    return render_template("dashboard.html", user=user)

@app.route("/quiz/<int:quiz_id>", methods=["GET", "POST"])
def quiz(quiz_id):
    if "username" not in session:
        return redirect(url_for("login"))

    quiz = quizzes[quiz_id]
    user = users[session["username"]]

    if request.method == "POST":
        selected = request.form.get("answer")
        correct = (selected == quiz["answer"])
        if correct:
            user["points"] += 10
            if user["points"] >= user["level"] * 50:
                user["level"] += 1
        return render_template("result.html", correct=correct, quiz=quiz, user=user)

    return render_template("quiz.html", quiz=quiz)
if __name__ == "__main__":
    app.run(debug=True, port=5078)
