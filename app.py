from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Startup Idea Generator</h2>
    <form action="/result" method="post">

        Your Name:<br>
        <input type="text" name="name"><br><br>

        Interest Field:<br>
        <input type="text" name="field"><br><br>

        <input type="submit" value="Generate Idea">

    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    field = request.form["field"].lower()

    if "ai" in field:
        idea = "AI-powered Study Assistant for students."
    elif "health" in field:
        idea = "Personal Fitness Tracker with diet recommendations."
    elif "education" in field:
        idea = "Smart Learning Platform with personalized courses."
    elif "environment" in field:
        idea = "App that tracks and reduces carbon footprint."
    elif "finance" in field:
        idea = "Budget management app for students."
    else:
        idea = "Online platform connecting freelancers with startups."

    return f"""
    <h2>Startup Idea Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Interest Field:</b> {field}</p>
    <p><b>Suggested Startup Idea:</b> {idea}</p>
    <br>
    <a href="/">Try Again</a>
    """

if __name__ == "__main__":
    app.run(port=5005)
