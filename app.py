from flask import Flask, request, render_template_string
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("verisocial_model.pkl")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>VeriSocial AI</title>
    <style>
        body {
            background: #101d35;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 40px;
        }
        .box {
            background: #ffffff;
            color: #172b4d;
            padding: 30px;
            border-radius: 15px;
            max-width: 400px;
            margin: auto;
        }
        input {
            padding: 12px;
            margin: 10px;
            width: 80%;
        }
        button {
            background: #2878e5;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <h1>VeriSocial AI</h1>
    <p>AI-powered social account analysis</p>

    <div class="box">
        <h2>Analyze an account</h2>
        <form method="POST">
            <input name="followers" type="number"
                   placeholder="Number of followers" required>
            <input name="following" type="number"
                   placeholder="Number of following" required>
            <input name="posts" type="number"
                   placeholder="Number of posts" required>
            <button type="submit">Analyze Account</button>
        </form>

        {% if result %}
            <h2>Prediction: {{ result }}</h2>
            <p>This is an AI-generated estimate, not a verified account status.</p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        account = pd.DataFrame({
            "followers": [int(request.form["followers"])],
            "following": [int(request.form["following"])],
            "posts": [int(request.form["posts"])]
        })

        result = model.predict(account)[0]

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run()
