from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(f):
    @wraps(f)
    def decorated_functions(*args, **kwargs):
        if "user_id" not in session: 
            flash("Please log in to continue", "warning")
            return redirect(url_for("main.login"))
        else:
            return f(*args, **kwargs)

    return decorated_functions

def admin_required(f):
    @wraps(f)
    def decorated_functions(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue", "warning")
            return redirect(url_for("main.login"))
        if session.get("role") != "admin":
            flash("Admin permissions required", "warning")
            return redirect(url_for("main.catalogue"))
        return f(*args, **kwargs)
    return decorated_functions
