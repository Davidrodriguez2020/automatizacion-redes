import json
from pathlib import Path

from flask import Flask, jsonify, request

app = Flask(__name__)

RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)


def cargar_dispositivos():
    """Lee los dispositivos almacenados en JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


def validar_payload_dispositivo(datos):
    """Valida que el cuerpo sea un objeto JSON con campos obligatorios no vacíos."""
    if not isinstance(datos, dict):
        return "Se requiere un objeto JSON válido"

    campos = ["nombre", "tipo", "ip", "estado"]
    for campo in campos:
        if campo not in datos:
            return f"Falta el campo obligatorio: {campo}"
        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return f"El campo {campo} no puede estar vacío"

    return None


@app.errorhandler(404)
def recurso_no_encontrado(error):
    return jsonify({
        "error": "Recurso no encontrado",
        "mensaje": "La ruta o el dispositivo solicitado no existe"
    }), 404


@app.errorhandler(405)
def metodo_no_permitido(error):
    return jsonify({
        "error": "Método no permitido",
        "mensaje": "El método HTTP utilizado no está permitido para este endpoint"
    }), 405


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    }), 200


@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo.get("id") == id:
            return jsonify(dispositivo), 200
    return jsonify({"error": "Dispositivo no encontrado"}), 404


@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json(silent=True)
    error = validar_payload_dispositivo(nuevo)
    if error:
        return jsonify({"error": error}), 400

    dispositivos = cargar_dispositivos()
    nuevo_id = max(
        (d.get("id", 0) for d in dispositivos if isinstance(d.get("id"), int)),
        default=0
    ) + 1

    registro = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"].strip(),
        "tipo": nuevo["tipo"].strip(),
        "ip": nuevo["ip"].strip(),
        "estado": nuevo["estado"].strip()
    }
    dispositivos.append(registro)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": registro
    }), 201


@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    dispositivo_objetivo = next(
        (d for d in dispositivos if d.get("id") == id),
        None
    )
    if dispositivo_objetivo is None:
        return jsonify({"error": "Dispositivo no encontrado"}), 404

    datos = request.get_json(silent=True)
    error = validar_payload_dispositivo(datos)
    if error:
        return jsonify({"error": error}), 400

    dispositivo_objetivo["nombre"] = datos["nombre"].strip()
    dispositivo_objetivo["tipo"] = datos["tipo"].strip()
    dispositivo_objetivo["ip"] = datos["ip"].strip()
    dispositivo_objetivo["estado"] = datos["estado"].strip()
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo actualizado correctamente",
        "dispositivo": dispositivo_objetivo
    }), 200


@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for i, dispositivo in enumerate(dispositivos):
        if dispositivo.get("id") == id:
            dispositivos.pop(i)
            guardar_dispositivos(dispositivos)
            return jsonify({"mensaje": "Dispositivo eliminado correctamente"}), 200

    return jsonify({"error": "Dispositivo no encontrado"}), 404


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )