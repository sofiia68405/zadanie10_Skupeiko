import os
import sys
import pytest

# Добавляем корень проекта (где лежит app.py) в sys.path,
# чтобы можно было сделать "from app import app"
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from app import app


@pytest.fixture
def client():
    """
    Клиент тестовый Flask для отправки HTTP-запросов в тестах.
    """
    with app.test_client() as client:
        yield client


def test_rate_limit_headers_present(client):
    """
    Проверяем, что в ответе есть заголовок X-RateLimit-Remaining.
    """
    response = client.post("/ask", environ_base={"REMOTE_ADDR": "10.0.0.1"})
    assert response.status_code == 200
    assert "X-RateLimit-Remaining" in response.headers


def test_rate_limit_enforced_after_10_requests(client):
    """
    Проверяем, что 11-й запрос с одного IP получает код 429.
    """
    ip = "10.0.0.2"

    # Первые 10 запросов -> 200 OK
    for _ in range(10):
        res = client.post("/ask", environ_base={"REMOTE_ADDR": ip})
        assert res.status_code == 200

    # 11-й запрос -> 429 Too Many Requests
    res = client.post("/ask", environ_base={"REMOTE_ADDR": ip})
    assert res.status_code == 429


def test_whitelist_ip_is_not_limited(client):
    """
    Проверяем, что IP в белом списке не ограничивается.
    """
    from app import app as flask_app

    # Добавляем IP в whitelist
    whitelist = flask_app.config["WHITELIST_IPS"]
    whitelist.add("127.0.0.1")

    # Делаем больше 10 запросов с этого IP — все должны быть 200 OK
    for _ in range(15):
        res = client.post("/ask", environ_base={"REMOTE_ADDR": "127.0.0.1"})
        assert res.status_code == 200

