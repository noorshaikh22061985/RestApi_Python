from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample data
employees = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Alice"}
]

# GET API
@app.route('/employees', methods=['GET'])
def get_employees():
    return jsonify(employees)

# POST API
@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.json
    employees.append(data)
    return jsonify({"message": "Employee added", "data": data}), 201

# PUT API (Update Full Record)
@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    data = request.json
    for emp in employees:
        if emp["id"] == id:
            emp["name"] = data["name"]
            return jsonify({"message": "Employee updated", "data": emp})
    return jsonify({"message": "Employee not found"}), 404

# PATCH API (Partial Update)
@app.route('/employees/<int:id>', methods=['PATCH'])
def patch_employee(id):
    data = request.json
    for emp in employees:
        if emp["id"] == id:
            emp.update(data)
            return jsonify({"message": "Employee patched", "data": emp})
    return jsonify({"message": "Employee not found"}), 404

# DELETE API
@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    global employees
    employees = [emp for emp in employees if emp["id"] != id]
    return jsonify({"message": "Employee deleted"})

if __name__ == '__main__':
    app.run(debug=True)