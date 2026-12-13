from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
    
@app.route("/ikinci-asama")
def second_puzzle():
    return render_template("duck.html")
    
if __name__ == "__main__":
    app.run(debug=True)
