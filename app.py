"""Tiny Flask API to convert units of length, weight and temperature."""
from flask import Flask, jsonify, request

app = Flask(__name__)

# Factores a la unidad base (metro / gramo)
LENGTH = {"m": 1, "km": 1000, "cm": 0.01, "mi": 1609.34, "ft": 0.3048}
WEIGHT = {"g": 1, "kg": 1000, "lb": 453.592, "oz": 28.3495}


@app.route("/convert/length")
def convert_length():
    value = float(request.args["value"])
    result = value * LENGTH[request.args["from"]] / LENGTH[request.args["to"]]
    return jsonify(result=round(result, 6))


@app.route("/convert/weight")
def convert_weight():
    value = float(request.args["value"])
    result = value * WEIGHT[request.args["from"]] / WEIGHT[request.args["to"]]
    return jsonify(result=round(result, 6))


@app.route("/convert/temperature")
def convert_temperature():
    value = float(request.args["value"])
    src, dst = request.args["from"].upper(), request.args["to"].upper()
    celsius = {"C": value, "F": (value - 32) / 1.8, "K": value - 273.15}[src]
    result = {"C": celsius, "F": celsius * 1.8 + 32, "K": celsius + 273.15}[dst]
    return jsonify(result=round(result, 4))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
