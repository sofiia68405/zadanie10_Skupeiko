import os
from flask import Flask, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


def create_app():
    app = Flask(__name__)

    # Konfigurowalny limit z ENV, np. "10 per minute"
    rate_limit = os.getenv("RATE_LIMIT", "10 per minute")

    # Biała lista IP z ENV, np. "127.0.0.1,::1"
    whitelist_env = os.getenv("WHITELIST_IPS", "")
    whitelist = {ip.strip() for ip in whitelist_env.split(",") if ip.strip()}

    # Włączenie nagłówków X-RateLimit-*
    app.config["RATELIMIT_HEADERS_ENABLED"] = True
    app.config["RATE_LIMIT"] = rate_limit
    app.config["WHITELIST_IPS"] = whitelist

    # Konfiguracja limitera (domyślnie 10 zapytań / minutę per IP)
    limiter = Limiter(
        app=app,
        key_func=get_remote_address,      # limit per IP
        default_limits=[rate_limit],
        storage_uri="memory://",          # można zmienić na redis://...
        headers_enabled=True
    )

    # Biała lista IP – żadne limity dla wskazanych adresów
    @limiter.request_filter
    def ip_whitelist():
        remote = get_remote_address()
        return remote in app.config["WHITELIST_IPS"]

    # Endpoint objęty limitem (middleware / dekorator)
    @app.route("/ask", methods=["POST"])
    @limiter.limit(lambda: app.config["RATE_LIMIT"])  # dekorator z limitem
    def ask():
        return jsonify({"answer": "response"})

    # Endpoint bez limitu (np. admin) – exempt
    @app.route("/admin", methods=["GET"])
    @limiter.exempt
    def admin():
        return jsonify({"status": "ok"})

    return app, limiter


# Tworzymy aplikację i limiter na potrzeby uruchomienia / testów
app, limiter = create_app()

if __name__ == "__main__":
    # Domyślnie nasłuchuje na porcie 8000
    app.run(host="0.0.0.0", port=8000)

