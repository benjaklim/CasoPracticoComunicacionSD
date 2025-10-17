from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

URL_INVENTARIO = "http://localhost:5001/api/inventario/verificar"

@app.route('/api/pedidos', methods=['POST'])
def crear_pedido():
    datos = request.get_json()
    producto = datos.get("producto")

    respuesta = requests.get(URL_INVENTARIO, params={"producto": producto})
    info = respuesta.json()

    if info["disponible"]:
        return jsonify({
            "estado": "Pedido confirmado",
            "producto": producto,
            "stock_restante": info["stock"] - 1
        })
    else:
        return jsonify({
            "estado": "Producto no disponible",
            "producto": producto
        })

if __name__ == '__main__':
    app.run(port=5000)
