from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "clave_secreta"

usuarios = {}

@app.route("/")
def home():
    if "usuario" in session:
        return redirect(url_for("inicio"))
    return redirect(url_for("login"))

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        color = request.form["color"]
        usuarios[username] = {"password": password, "color": color}
        return redirect(url_for("login"))

    return render_template("index.html", titulo="Registro", pagina="registro")

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "12345678":
            session["usuario"] = {"nombre": "admin", "color": "#87CEEB"}
            return redirect(url_for("inicio"))

        if username in usuarios and usuarios[username]["password"] == password:
            session["usuario"] = {"nombre": username, "color": usuarios[username]["color"]}
            return redirect(url_for("inicio"))

        error = "Credenciales inválidas."

    return render_template("index.html", titulo="Login", pagina="login", error=error)

@app.route("/inicio")
def inicio():
    if "usuario" not in session:
        return redirect(url_for("login"))
    usuario = session["usuario"]
    return render_template("index.html", titulo="Inicio", pagina="inicio", 
                           usuario=usuario["nombre"], color_fondo=usuario["color"])

@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)