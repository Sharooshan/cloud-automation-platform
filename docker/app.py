import flask

app = flask.Flask(__name__)

@app.route("/")
def home():
    return "Cloud Automation Platform - CI CD Deployed Automatically Through GitHub Actions Deploy NOW "
   

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)