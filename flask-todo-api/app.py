from flask import Flask, jsonify, request

app = Flask(__name__)

# 1. Tu base de datos en memoria
todos = [
    { "done": True, "label": "Sample Todo 1" },
    { "done": True, "label": "Sample Todo 2" }
]

# 2. El endpoint GET (Paso 5)
@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos), 200

# 3. El endpoint POST (Pega el código aquí mismo)
@app.route('/todos', methods=['POST'])
def add_new_todo():
    request_body = request.get_json(force=True)
    todos.append(request_body)
    return jsonify(todos), 200

# 4. El endpoint DELETE (Paso 7)
@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_todo(position):
    try:
        todos.pop(position)
        return jsonify(todos), 200
    except IndexError:
        return jsonify({"error": "La posición indicada no existe"}), 404

# 5. El arranque del servidor (Siempre debe ir al final del archivo)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3245, debug=True)

