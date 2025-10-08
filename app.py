from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/agendar")
def agendar():
    return "Agenda tu consulta (placeholder)."

@app.route("/servicios")
def servicios():
    return render_template("inicio_abogados.html")   # nombre del archivo de la página de servicios

@app.route("/fundacion")
def fundacion():
    return render_template("fundacion.html")   # nombre del archivo de la página de fundacion

@app.route("/privacidad")
def privacidad():
    return "Política de privacidad (placeholder)."

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5055, debug=False, use_reloader=False)
