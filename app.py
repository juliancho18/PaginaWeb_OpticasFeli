from flask import Flask, render_template, request
import os

app = Flask(__name__, static_folder="static", template_folder="templates")

# =========================
# CONFIG: desactivar caché en desarrollo
# =========================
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


# =========================
# RUTA HOME
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# INICIO ABOGADOS (CARRUSEL)
# =========================
@app.route("/inicio-abogados")
def inicio_abogados():
    return render_template("inicio_abogados.html")


# Puedes mantener también /servicios apuntando a la misma página
@app.route("/servicios")
def servicios():
    # Página de inicio de abogados con carrusel de servicios
    return render_template("inicio_abogados.html")


# =========================
# FUNDACIÓN
# =========================
@app.route("/fundacion")
def fundacion():
    return render_template("fundacion.html")  # ruta original


@app.route("/fundacion2")
def fundacion2():
    return render_template("fundacion.html")


# =========================
# PÁGINA DE PRIVACIDAD / MARCO LEGAL
# =========================
@app.route("/marco-legal")
def marco_legal():
    return render_template("marco_legal.html")


@app.route("/privacidad")
def privacidad():
    # Alias que apunta al mismo contenido de marco legal
    return render_template("marco_legal.html")


# =========================
# PÁGINA DE ACCESO DENEGADO
# =========================
@app.route("/acceso-denegado")
def acceso_denegado():
    return render_template("acceso_denegado.html")


# =========================
# RUTAS DE CADA SERVICIO
# =========================
@app.route("/penal")
def penal():
    return render_template("penal.html")


@app.route("/laboral")
def laboral():
    return render_template("laboral.html")


@app.route("/familia")
def familia():
    return render_template("familia.html")


@app.route("/administrativo")
def administrativo():
    return render_template("administrativo.html")


@app.route("/civil")
def civil():
    return render_template("civil.html")


# ⚠️ Nuevo: ruta para MERCANTIL, usada en el carrusel
@app.route("/mercantil")
def mercantil():
    # Crea templates/mercantil.html para que esta ruta muestre su página propia
    return render_template("mercantil.html")


# =========================
# CONTACTANOS
# =========================
@app.route("/contactanos", methods=["GET"])
def contactanos():
    # Página con el formulario de contacto
    return render_template("contactanos.html")


@app.route("/enviar-contacto", methods=["POST"])
def enviar_contacto():
    # Tomar datos del formulario
    nombre = request.form.get("nombre")
    email = request.form.get("email")
    telefono = request.form.get("telefono")
    area = request.form.get("area")
    mensaje = request.form.get("mensaje")
    autorizacion = request.form.get("autorizacion_datos") == "on"

    # --- Aquí puedes luego conectar BD, email, etc. ---
    print("=== Nuevo contacto recibido ===")
    print(f"Nombre: {nombre}")
    print(f"Email: {email}")
    print(f"Teléfono: {telefono}")
    print(f"Área: {area}")
    print(f"Mensaje: {mensaje}")
    print(f"Aceptó tratamiento de datos: {autorizacion}")
    print("================================")

    # Muestra página de agradecimiento
    return render_template("gracias.html", nombre=nombre)


# =========================
# RUTAS AUXILIARES PARA LOS CHIPS DEL HERO
# =========================
@app.route("/equipo")
def equipo():
    # Cuando tengas equipo.html, cambia el return
    return "Página de equipo (en construcción)."


@app.route("/ubicanos")
def ubicanos():
    # Cuando tengas ubicacion.html, cambia el return
    return render_template("ubicacion.html") if os.path.exists(
        os.path.join(app.template_folder, "ubicacion.html")
    ) else "Página de ubicación (en construcción)."


@app.route("/lineas-atencion")
def lineas_atencion():
    # Cuando tengas lineas_atencion.html, cambia el return
    return render_template("lineas_atencion.html") if os.path.exists(
        os.path.join(app.template_folder, "lineas_atencion.html")
    ) else "Líneas de atención (en construcción)."


# =========================
# ARRANQUE DE LA APP
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
