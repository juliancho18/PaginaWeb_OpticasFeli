from flask import Flask, render_template, request, redirect, url_for
import os
import smtplib
from email.message import EmailMessage

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# =========================
# CONFIG DEV (sin caché)
# =========================
app.config.update(
    TEMPLATES_AUTO_RELOAD=True,
    SEND_FILE_MAX_AGE_DEFAULT=0
)

@app.after_request
def disable_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


# =========================
# HOME / LANDING
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# RUTAS PROGRAMAS (TEMPLATES)
# =========================
@app.route("/programas/enfermeria")
def programa_enfermeria():
    return render_template("enfermeria.html")

@app.route("/programas/farmacia")
def programa_farmacia():
    return render_template("farmacia.html")

@app.route("/programas/aux-administrativo")
def programa_aux_admin():
    return render_template("aux-admin.html")

@app.route("/programas/administrativo-salud")
def programa_admin_salud():
    return render_template("admin-salud.html")

@app.route("/programas/cocina")
def programa_cocina():
    return render_template("cocina.html")

@app.route("/programas/mercadeo-ventas")
def programa_mercadeo_ventas():
    return render_template("mercadeo-ventas.html")


# =========================
# ENVÍO DE INSCRIPCIÓN (MODAL)
# =========================
@app.route("/enviar-inscripcion", methods=["POST"])
def enviar_inscripcion():
    nombre = request.form.get("nombre", "").strip()
    correo = request.form.get("correo", "").strip()
    programa = request.form.get("programa", "").strip()

    # Validación mínima
    if not nombre or not correo or not programa:
        return redirect(url_for("home"))

    # Config SMTP desde variables de entorno
    SMTP_HOST = os.getenv("SMTP_HOST")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER = os.getenv("SMTP_USER")
    SMTP_PASS = os.getenv("SMTP_PASS")

    if not all([SMTP_HOST, SMTP_USER, SMTP_PASS]):
        # En dev, simplemente no enviamos correo
        print("⚠️ SMTP no configurado (variables SMTP_HOST/SMTP_USER/SMTP_PASS)")
        return redirect(url_for("home"))

    # Construcción del correo
    msg = EmailMessage()
    msg["Subject"] = "Nueva inscripción – Fundación CLAN"
    msg["From"] = SMTP_USER
    msg["To"] = "wmartinez0.01666@gmail.com"
    msg["Reply-To"] = correo

    msg.set_content(
        f"""
Nueva inscripción desde la landing Fundación CLAN

Nombre: {nombre}
Correo: {correo}
Programa de interés: {programa}
"""
    )

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=25) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
    except Exception as e:
        print("❌ Error enviando correo:", e)

    return redirect(url_for("home"))


# =========================
# HEALTH CHECK
# =========================
@app.route("/health")
def health():
    return {"status": "ok"}


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
