from flask import Flask, render_template
import os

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
# HEALTH CHECK (opcional)
# =========================
@app.route("/health")
def health():
    return {"status": "ok"}


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )
