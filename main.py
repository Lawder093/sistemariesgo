"""Servidor Flask del sistema profesional de compras y riesgo crediticio."""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify, render_template

from modules.analisis import build_dashboard


BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"))


@app.route("/")
def index() -> str:
    return render_template("index.html")


@app.route("/api/dashboard")
def api_dashboard():
    return jsonify(build_dashboard())


if __name__ == "__main__":
    app.run(debug=True)
