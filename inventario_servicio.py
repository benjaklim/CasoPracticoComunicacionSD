from flask import Flask, jsonify, request

app = Flask(__name__)

inventario = {
    "producto1": 10,
    "producto2": 0,
    "producto3": 5
}

@app.route('/api/inventario/verificar', methods=['GET'])
def verificar_disponibilidad():
    producto = request.args.get('producto')
    cantidad = inventario.get(producto, 0)
    disponible = cantidad > 0
    return jsonify({
        "producto": producto,
        "disponible": disponible,
        "stock": cantidad
    })

if __name__ == '__main__':
    app.run(port=5001)
