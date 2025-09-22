from flask import Flask, render_template, request

app = Flask(__name__)

# Rota / (Home)
@app.route("/")
def home():
    return render_template("home.html")

# Rota /index
@app.route("/index")
def index():
    return render_template("index.html")

# Rota /resultado
@app.route("/resultado", methods=["POST"])
def resultado():
    n1 = int(request.form["num1"])
    n2 = int(request.form["num2"])
    soma = n1 + n2
    return render_template("resultado.html", num1 = n1, num2 = n2, soma = soma)

# rota /autor
@app.route("/autor")
def autor():
    return render_template("autor.html")

# Execução
if __name__ == "__main__":
    app.run(debug = True)
    