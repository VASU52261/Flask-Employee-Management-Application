
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Sample employee data
employees = [
    {"id": 1, "name": "John", "department": "IT"},
    {"id": 2, "name": "David", "department": "HR"},
    {"id": 3, "name": "Sarah", "department": "Finance"}
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/employees")
def employee_list():
    return render_template("employees.html", employees=employees)


@app.route("/add-employee", methods=["POST"])
def add_employee():
    name = request.form.get("name")
    department = request.form.get("department")

    if name and department:
        employees.append({
            "id": len(employees) + 1,
            "name": name,
            "department": department
        })

    return redirect(url_for("employee_list"))


@app.route("/api/employees")
def employee_api():
    return jsonify(employees)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Flask Employee Management"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
