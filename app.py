from flask import Flask, render_template, request, flash, redirect, url_for
from add import Add
from view import view
from delete import delete
from update import update
from del_schedule import del_schedule
from File_store import shift_storing, get_dept, get_schedule, schedule_exists



app = Flask(__name__)
app.secret_key = "dev-secret-key-change-later"



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        selected_dept = request.form.get("department")
        uploaded_file = request.files.get("file")
        shift_storing(uploaded_file, selected_dept)

        if not selected_dept:
            flash("Please select a department.", "danger")
            return redirect(url_for("upload"))

        if not uploaded_file or uploaded_file.filename == "":
            flash("Please choose a file to upload.", "danger")
            return redirect(url_for("upload"))  
        if schedule_exists(selected_dept):
            flash(
                f"A schedule already exists for {selected_dept}. "
                "Delete it first, then upload the new one.",
                "danger",
            )
            return redirect(url_for("delete_schedule"))
        flash(f"File uploaded successfully for {selected_dept}!", "success")
        return redirect(url_for("upload"))

    return render_template("storing.html", departments=sorted(get_dept()))

@app.route("/delete", methods=["GET", "POST"])
def delete_schedule():
    if request.method == "POST":
            selected_dept = request.form.get("department")
            del_schedule(selected_dept)
            if not selected_dept:
                flash("Please select a department.", "danger")
                return redirect(url_for("upload"))

            flash(f"{selected_dept} Shift Schedule Deleted !", "danger")
            return redirect(url_for("delete_schedule"))
    return render_template("delete.html", departments=sorted(get_dept()))

@app.route("/add", methods=["GET", "POST"])
def add():
    name= None
    emp_id = None
    email = None
    phone = None
    role = None

    if request.method =="POST":
        name = request.form.get("user_name").strip()
        emp_id = int(request.form.get("emp_id").strip())
        email = request.form.get("email").strip()
        phone = int(request.form.get("phone").strip())
        role = request.form.get("role").strip()

        print(name, emp_id, email, phone, role)
        existing = Add(name, emp_id, email, phone, role)

        if existing:
            flash(f"Duplicate entry! Employee ID '{emp_id}' and Name '{name}' already exists.", "danger")
            return render_template("add.html")
        
        print(name, emp_id, email, phone, role)

    return render_template("add.html", name=name, emp_id=emp_id, email=email, phone=phone, role=role)


@app.route("/users", methods=["GET"])
def users_list():
    users = view()
    return render_template("view.html", users=users)

@app.route("/schedule")
def schedule_list():
    shifts, schedule = get_schedule()
    return render_template("schedule.html", shifts=shifts, schedule=schedule)

@app.route("/delete-user/<role>/<user_id>", methods=["POST"])
def delete_user(user_id, role):
    delete(role, user_id)
    return redirect(url_for("users_list"))

@app.route("/edit-user/<user_id>/<role>", methods=["POST"])
def edit_user(user_id,role):
    name = request.form.get("name", "").strip()
    emp_id = int(request.form.get("emp_id", "").strip())
    email = request.form.get("email", "").strip().lower()
    phone = int(request.form.get("phone", "").strip())
    Role = request.form.get("Role", "").strip()

    ans= update(user_id, role, name, emp_id, email, phone, Role)
    
    if ans:
        flash(f"Updated {name}({emp_id}).", "success")
        return redirect(url_for("users_list"))
        
    flash(f"Another user already has Emp ID '{emp_id}' or Name '{name}'.", "danger")
    return redirect(url_for("users_list"))

    
if __name__ == "__main__":
    app.run(debug=True)
