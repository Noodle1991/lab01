from flask import Flask, Response

app = Flask(__name__)


@app.route("/")
def index():
    text = "hello appsec world"
    colors = ["red", "green", "orange", "blue", "purple"]

    result = ""

    for i, char in enumerate(text):
        color = colors[i % len(colors)]
        result += f'<span style="color:{color}">{char}</span>'

    html = f"""
    <html>
        <head><title>Lab05</title></head>
        <body style="font-family: monospace; font-size: 24px;">
            {result}
        </body>
    </html>
    """

    return Response(html, mimetype="text/html")


@app.route("/api")
def api():
    return {"message": "hello appsec world"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
