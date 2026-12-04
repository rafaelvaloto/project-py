from flask import Blueprint, jsonify, request

bp = Blueprint("items", __name__)

ITEMS = {}
_next_id = 1


@bp.get("/items")
def list_items():
    return jsonify(list(ITEMS.values()))


@bp.get("/items/<int:item_id>")
def get_item(item_id):
    item = ITEMS.get(item_id)
    if item is None:
        return jsonify(error="not found"), 404
    return jsonify(item)


@bp.post("/items")
def create_item():
    global _next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("name"):
        return jsonify(error="'name' is required"), 400
    item = {"id": _next_id, "name": data["name"]}
    ITEMS[_next_id] = item
    _next_id += 1
    return jsonify(item), 201


@bp.delete("/items/<int:item_id>")
def delete_item(item_id):
    if ITEMS.pop(item_id, None) is None:
        return jsonify(error="not found"), 404
    return "", 204
