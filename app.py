from flask import Flask, render_template, request, redirect, url_for, flash
import os
import re
import smtplib
from email.message import EmailMessage

app = Flask(__name__, static_folder="static", template_folder="templates")

# =========================
# CONFIG: desactivar caché en desarrollo
# =========================
app.config.update(
    TEMPLATES_AUTO_RELOAD=True,
    SEND_FILE_MAX_AGE_DEFAULT=0
)

# ✅ Necesario para flash()
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-change-this-secret")

@app.after_request
def add_no_cache_headers(resp):
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp

# =========================
# SMTP CONFIG (variables de entorno)
# =========================
SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")
SMTP_TLS  = os.getenv("SMTP_TLS", "1") == "1"

MAIL_TO   = os.getenv("MAIL_TO", "info@clan.gov.co")
MAIL_FROM = os.getenv("MAIL_FROM", SMTP_USER if SMTP_USER else "no-reply@clan.gov.co")

PHONE_RE = re.compile(r"^[0-9+\-\s()]{7,20}$")

def send_contact_email(nombre: str, telefono: str, correo: str, mensaje: str) -> None:
    """Envía correo por SMTP a info@clan.gov.co (o MAIL_TO)."""
    if not SMTP_HOST:
        raise RuntimeError("SMTP_HOST no está configurado")

    msg = EmailMessage()
    msg["Subject"] = f"[Fundación CLAN] Nuevo contacto: {nombre}"
    msg["From"] = MAIL_FROM
    msg["To"] = MAIL_TO
    msg["Reply-To"] = correo

    body = (
        "Nuevo mensaje desde Fundación (web)\n\n"
        f"Nombre: {nombre}\n"
        f"Teléfono: {telefono}\n"
        f"Correo: {correo}\n\n"
        "Mensaje:\n"
        f"{mensaje}\n"
    )
    msg.set_content(body)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=25) as server:
        if SMTP_TLS:
            server.starttls()
        if SMTP_USER and SMTP_PASS:
            server.login(SMTP_USER, SMTP_PASS)
        server.send_message(msg)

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

@app.route("/servicios")
def servicios():
    return render_template("inicio_abogados.html")

# =========================
# FUNDACIÓN
# =========================
@app.route("/fundacion", methods=["GET"])
def fundacion():
    return render_template("fundacion.html")

@app.route("/fundacion2")
def fundacion2():
    return render_template("fundacion.html")

# ✅ ENDPOINT ROBUSTO PARA FORMULARIO FUNDACIÓN
@app.route("/fundacion/contacto", methods=["POST"])
def fundacion_contacto():
    # Honeypot anti-bots (si llega lleno, ignoramos)
    if (request.form.get("website") or "").strip():
        return redirect(url_for("fundacion") + "#contacto")

    nombre = (request.form.get("nombre") or "").strip()
    telefono = (request.form.get("telefono") or "").strip()
    correo = (request.form.get("correo") or "").strip()
    mensaje = (request.form.get("mensaje") or "").strip()

    if not all([nombre, telefono, correo, mensaje]):
        flash("Por favor completa todos los campos.", "error")
        return redirect(url_for("fundacion") + "#contacto")

    if len(nombre) > 90 or len(correo) > 120 or len(mensaje) > 1200:
        flash("Algunos campos exceden el tamaño permitido.", "error")
        return redirect(url_for("fundacion") + "#contacto")

    if not PHONE_RE.match(telefono):
        flash("El teléfono tiene un formato inválido.", "error")
        return redirect(url_for("fundacion") + "#contacto")

    try:
        send_contact_email(nombre, telefono, correo, mensaje)
        flash("Mensaje enviado correctamente. Te contactaremos pronto.", "success")
    except Exception as e:
        # En producción: loggear e (archivo / logger), aquí lo dejamos simple
        flash("No fue posible enviar el mensaje. Revisa la configuración SMTP.", "error")

    return redirect(url_for("fundacion") + "#contacto")

# =========================
# PÁGINA DE PRIVACIDAD / MARCO LEGAL
# =========================
@app.route("/marco-legal")
def marco_legal():
    return render_template("marco_legal.html")

@app.route("/privacidad")
def privacidad():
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

@app.route("/mercantil")
def mercantil():
    return render_template("mercantil.html")

# =========================
# CONTACTANOS (página y endpoint antiguo)
# =========================
@app.route("/contactanos", methods=["GET"])
def contactanos():
    return render_template("contactanos.html")

@app.route("/enviar-contacto", methods=["POST"])
def enviar_contacto():
    nombre = request.form.get("nombre")
    email = request.form.get("email")
    telefono = request.form.get("telefono")
    area = request.form.get("area")
    mensaje = request.form.get("mensaje")
    autorizacion = request.form.get("autorizacion_datos") == "on"

    print("=== Nuevo contacto recibido ===")
    print(f"Nombre: {nombre}")
    print(f"Email: {email}")
    print(f"Teléfono: {telefono}")
    print(f"Área: {area}")
    print(f"Mensaje: {mensaje}")
    print(f"Aceptó tratamiento de datos: {autorizacion}")
    print("================================")

    return render_template("gracias.html", nombre=nombre)

# =========================
# RUTAS AUXILIARES PARA LOS CHIPS DEL HERO
# =========================
@app.route("/equipo")
def equipo():
    return "Página de equipo (en construcción)."

@app.route("/ubicanos")
def ubicanos():
    return render_template("ubicacion.html") if os.path.exists(
        os.path.join(app.template_folder, "ubicacion.html")
    ) else "Página de ubicación (en construcción)."

@app.route("/lineas-atencion")
def lineas_atencion():
    return render_template("lineas_atencion.html") if os.path.exists(
        os.path.join(app.template_folder, "lineas_atencion.html")
    ) else "Líneas de atención (en construcción)."

# =========================
# DEBUG: imprime rutas (útil para validar endpoint)
# =========================
print("\n=== RUTAS DISPONIBLES ===")
for r in app.url_map.iter_rules():
    print(r.endpoint, " -> ", r.rule, " methods=", sorted(list(r.methods)))
print("========================\n")

# =========================
# ARRANQUE DE LA APP
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
