from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
from DAL import init_db, get_all_projects, add_project as dal_add_project

app = Flask(__name__)
app.secret_key = "change-me"  # replace in production

# Initialize the database
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/resume")
def resume():
    return render_template("resume.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        flash("Thanks! Contact form received.", "success")
    return render_template("contact.html")

@app.route("/projects", methods=["GET"])
def projects():
    projects = get_all_projects()
    return render_template("projects.html", projects=projects)

# Use endpoint name 'add_project' everywhere
@app.route("/projects/add", methods=["GET", "POST"], endpoint="add_project")
def add_project():
    if request.method == "POST":
        title = (request.form.get("title") or "").strip()
        description = (request.form.get("description") or "").strip()
        imagefilename = None
        image = request.files.get("image")
        if image and image.filename:
            filename = secure_filename(image.filename)
            image.save(os.path.join("static", "images", filename))
            imagefilename = filename
        # Basic validation
        if len(title) < 2 or len(description) < 10:
            flash("Please provide a valid title (≥ 2 chars) and description (≥ 10 chars).", "error")
            return redirect(url_for("add_project"))
        dal_add_project(title, description, imagefilename)
        flash("Project added!", "success")
        return redirect(url_for("projects"))
    return render_template("add_project.html")

@app.route("/clear_projects")
def clear_projects():
    # Clear all projects from the database
    import sqlite3
    from DAL import DB_PATH
    conn = sqlite3.connect(DB_PATH)
    try:
        with conn:
            conn.execute("DELETE FROM projects")
    finally:
        conn.close()
    flash("All projects cleared!", "success")
    return redirect(url_for("projects"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
