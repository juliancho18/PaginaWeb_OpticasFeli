from flask import Flask, render_template

app = Flask(__name__, static_folder="static", template_folder="templates")

# No caché en dev
app.config.update(
    TEMPLATES_AUTO_RELOAD=True,
    SEND_FILE_MAX_AGE_DEFAULT=0
)

@app.after_request
def add_no_cache_headers(resp):
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/agendar")
def agendar():
    return "Agenda tu consulta (placeholder)."

@app.route("/servicios")
def servicios():
    return render_template("inicio_abogados.html")

@app.route("/fundacion")
def fundacion():
    return render_template("fundacion.html")  # ruta original

# >>> Ruta nueva para el smoke test <<<
@app.route("/fundacion2")
def fundacion2():
    return render_template("fundacion.html")

@app.route("/privacidad")
def privacidad():
    return "Política de privacidad (placeholder)."

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5055, debug=True)
