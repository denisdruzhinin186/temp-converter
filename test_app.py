import pytest

from app import app, convert


@pytest.mark.parametrize("value, source, target, expected", [
    (100, "C", "F", 212),
    (32, "F", "C", 0),
    (0, "C", "K", 273.15),
    (273.15, "K", "C", 0),
    (-459.67, "F", "K", 0),
    (25, "C", "C", 25),
])
def test_convert(value, source, target, expected):
    assert convert(value, source, target) == expected


@pytest.mark.parametrize("value, source, target", [
    (1, "X", "C"),            # неизвестная шкала
    (1, "C", "X"),
    (-1, "K", "C"),           # ниже абсолютного нуля
    (float("nan"), "C", "F"),  # не число
])
def test_convert_errors(value, source, target):
    with pytest.raises(ValueError):
        convert(value, source, target)


def test_index():
    response = app.test_client().get("/")
    assert response.status_code == 200


def test_api_ok():
    response = app.test_client().get("/convert?value=100&from=c&to=f")
    assert response.status_code == 200
    assert response.get_json()["result"] == 212


@pytest.mark.parametrize("query", [
    "value=abc&from=C&to=F",
    "from=C&to=F",
    "value=10&from=C",
])
def test_api_bad_request(query):
    response = app.test_client().get("/convert?" + query)
    assert response.status_code == 400
    assert "error" in response.get_json()
