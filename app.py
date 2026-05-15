from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# ✅ Instagram route MUST be above app.run()
@app.route("/instagram")
def instagram():
    return render_template("insta.html")


if __name__ == "__main__":
    app.run(debug=True)