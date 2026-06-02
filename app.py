from flask import Flask, request, render_template_string
import ollama

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Chatbot</title>
</head>
<body>
    <h1>My Local AI Chatbot</h1>

    <form method="POST">
        <input name="prompt" placeholder="Ask something..." required>
        <button type="submit">Send</button>
    </form>

    {% if response %}
        <h3>AI Response:</h3>
        <p>{{ response }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_input = request.form["prompt"]

        result = ollama.chat(
            model="tinyllama",
            messages=[{"role": "user", "content": user_input}]
        )

        response = result["message"]["content"]

    return render_template_string(HTML, response=response)

if __name__ == "__main__":
    app.run(debug=True)