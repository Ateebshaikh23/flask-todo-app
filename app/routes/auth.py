from flask import (
    render_template,
    request,
    Blueprint,
    redirect,
    url_for,
    flash,
    session,
)


auth_bp = Blueprint("auth", __name__)

USER_CREDENTIALS = {
    "username": "admin",
    "password": "123",
}


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if (
            username == USER_CREDENTIALS["username"]
            and password == USER_CREDENTIALS["password"]
        ):
            session["user"] = username
            flash("Login Successfull", " Success")
            return redirect(url_for("task.view_task"))
        else:
            flash("Invalid Credentials", " failsd")
    return render_template("login.html")


@auth_bp.route("/logout", methods=["GET", "POST"])
def logout():
    session.pop("user", None)
    flash("loged Out", "info")
    return redirect(url_for("auth.login"))
