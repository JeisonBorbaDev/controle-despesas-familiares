import os

from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()

app = Flask(__name__)

SUPABASE_URL = os.getenv("SUPABASE_URL", "").strip()
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY", "").strip()


@app.get("/")
def index():
    """Renderiza a página principal com a configuração pública do Supabase."""
    return render_template(
        "index.html",
        supabase_url=SUPABASE_URL,
        supabase_anon_key=SUPABASE_ANON_KEY,
        supabase_configured=bool(SUPABASE_URL and SUPABASE_ANON_KEY),
    )


if __name__ == "__main__":
    try:
        port = int(os.getenv("PORT", "5000"))
    except ValueError:
        raise RuntimeError("PORT deve conter um número inteiro")

    app.run(host="0.0.0.0", port=port, debug=False)
