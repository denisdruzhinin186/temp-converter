import math

from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False  # чтобы русский текст отображался нормально

SCALES = ("C", "F", "K")


def convert(value, source, target):
    """Переводит температуру из одной шкалы в другую."""
    if source not in SCALES or target not in SCALES:
        raise ValueError("Шкала должна быть C, F или K")
    if not math.isfinite(value):
        raise ValueError("Значение должно быть конечным числом")

    # Сначала переводим всё в градусы Цельсия
    if source == "C":
        celsius = value
    elif source == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if round(celsius, 6) < -273.15:
        raise ValueError("Температура ниже абсолютного нуля")

    # Затем из Цельсия в нужную шкалу
    if target == "C":
        result = celsius
    elif target == "F":
        result = celsius * 9 / 5 + 32
    else:
        result = celsius + 273.15

    return round(result, 2)


@app.after_request
def allow_cors(response):
    # Разрешаем запросы со страницы Swagger UI
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


@app.get("/")
def index():
    return jsonify(message="Конвертер температур", example="/convert?value=100&from=C&to=F")


@app.get("/convert")
def convert_route():
    try:
        value = float(request.args.get("value", ""))
    except ValueError:
        return jsonify(error="Параметр value должен быть числом"), 400

    source = request.args.get("from", "").upper()
    target = request.args.get("to", "").upper()

    try:
        result = convert(value, source, target)
    except ValueError as error:
        return jsonify(error=str(error)), 400

    return jsonify(value=value, source=source, target=target, result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
