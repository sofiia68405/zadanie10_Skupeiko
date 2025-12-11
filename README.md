# Zadanie 10 – Rate limiting dla API (Flask + Flask-Limiter)

## Autor

**Nazwisko:** Skupeiko

## Opis

Projekt implementuje ograniczanie liczby zapytań (**rate limiting**) dla API
w oparciu o:

- **Python + Flask**
- **Flask-Limiter**

Funkcjonalności:

- Maksymalnie **10 requestów na minutę per IP** (domyślnie, konfigurowalne).
- Zwracanie **HTTP 429 (Too Many Requests)** po przekroczeniu limitu.
- Nagłówek **`X-RateLimit-Remaining`** informujący o liczbie pozostałych requestów.
- **Whitelist IP** – możliwość wyłączenia limitu dla wybranych adresów IP
  (np. `127.0.0.1` / `localhost`).
- Wygodny **dekorator/middleware** do stosowania limitów na endpointach.
- Limit konfigurowalny przez **zmienną środowiskową**.
- **Testy automatyczne** sprawdzające działania limitu.

---

## Wymagania

- Python 3 (na macOS zwykle `python3`)
- `pip`
- System: przetestowane na macOS (terminal)

---

## Instalacja (macOS)

W terminalu:

```bash
cd zadanie10_Skupeiko

# (Opcjonalnie) utwórz wirtualne środowisko
python3 -m venv venv
source venv/bin/activate

# Instalacja zależności
pip install -r requirements.txt

