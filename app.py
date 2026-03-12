from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("jenkin.html")


@app.route("/contact")
def contact():
    return render_template("sign.html")


@app.route("/services")
def services():
    return render_template("cont.html")

@app.route("/blog")
def blog():
    return render_template("cloud.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

   
