from flask import Flask, render_template, request, redirect, session
import os

app = Flask(__name__)
app.secret_key = "westindiatoursecret"

# Temporary memory storage (Render free instance)
data_store = {
    "instruction": "",
    "seats": [""] * 44,
    "loading": [""] * 7
}

@app.route("/")
def home():
    if "admin" in session:
        return redirect("/dashboard")
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    password = request.form.get("password")
    if password == "admin123":
        session["admin"] = True
        return redirect("/dashboard")
    return "Wrong Password"

@app.route("/dashboard")
def dashboard():
    if "admin" not in session:
        return redirect("/")
    return render_template("dashboard.html", data=data_store)

@app.route("/save", methods=["POST"])
def save():
    if "admin" not in session:
        return redirect("/")
    data_store["instruction"] = request.form.get("instruction")
    data_store["seats"] = request.form.getlist("seats")
    data_store["loading"] = request.form.getlist("loading")
    return redirect("/dashboard")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run()