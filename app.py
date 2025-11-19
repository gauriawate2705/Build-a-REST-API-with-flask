from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory data store (replace with DB in real apps)
items = {}


# --------------------------
# GET: Retrieve all items
# --------------------------
@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(items), 200


# --------------------------
# POST: Create a new item
# --------------------------
@app.route('/items', methods=['POST'])
def add_item():
    data = request.get_json()

    if not data or "id" not in data or "name" not in data:
        return jsonify({"error": "Invalid data"}), 400

    item_id = data["id"]
    items[item_id] = {
        "name": data["name"],
        "description": data.get("description", "")
    }
    return jsonify({"message": "Item added", "item": items[item_id]}), 201


# --------------------------
# PUT: Update an existing item
# --------------------------
@app.route('/items/<item_id>', methods=['PUT'])
def update_item(item_id):
    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()
    items[item_id].update(data)

    return jsonify({"message": "Item updated", "item": items[item_id]}), 200


# --------------------------
# DELETE: Remove an item
# --------------------------
@app.route('/items/<item_id>', methods=['DELETE'])
def delete_item(item_id):
    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404

    deleted_item = items.pop(item_id)
    return jsonify({"message": "Item deleted", "item": deleted_item}), 200


# --------------------------
# Run server
# --------------------------
if __name__ == '__main__':
    app.run(debug=True)
