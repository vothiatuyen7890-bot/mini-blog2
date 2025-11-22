from flask import Flask, render_template, request, redirect, url_for, session, flash
import os, sqlite3

app = Flask(__name__)
app.secret_key = "secretkey"
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db()
    users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    files = len(os.listdir(UPLOAD_FOLDER))
    return render_template("index.html", users=users, files=files)

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = get_db()
        conn.execute("INSERT INTO users(username,password) VALUES(?,?)", (username,password))
        conn.commit()
        return redirect("/")
    return render_template("register.html")

@app.route("/upload", methods=["GET","POST"])
def upload():
    if request.method == "POST":
        f = request.files["file"]
        f.save(os.path.join(UPLOAD_FOLDER, f.filename))
        return redirect("/")
    return render_template("upload.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
