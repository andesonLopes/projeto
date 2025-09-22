from flask import Flask

app = Flask(__name__)

#rota
@app.route("/")
def homepage():
    return "Meu site flask"

if __name__ == "__main__":
    app.run()