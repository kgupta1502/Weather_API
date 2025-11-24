from flask import Flask, jsonify, request
app = Flask(__name__)

students = [
    {"id": 1, "name": "Krishna", "age": 22, "grade": "A"},
    {"id": 2, "name": "Aryaman", "age": 21, "grade": "B+"},
    {"id": 3, "name": "Sarim", "age": 23, "grade": "A-"}
]

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/student/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        return jsonify(student)
    else:
        return jsonify({"error": "Student not found"}), 404

if __name__ == '__main__':
    app.run(port=5001, debug=True)
