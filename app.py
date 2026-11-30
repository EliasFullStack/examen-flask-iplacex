from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    nombre = ""
    edad = ""
    cantidad = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "").strip()
        cantidad = request.form.get("cantidad", "").strip()

        if not nombre or not edad or not cantidad:
            error = "Debes completar todos los campos."
        else:
            try:
                edad_int = int(edad)
                cantidad_int = int(cantidad)

                if edad_int < 0:
                    error = "La edad no puede ser negativa."
                elif cantidad_int < 0:
                    error = "La cantidad de tarros no puede ser negativa."
                else:
                    PRECIO_TARRO = 9000
                    total_sin_descuento = cantidad_int * PRECIO_TARRO

                    if 18 <= edad_int <= 30:
                        porcentaje = 0.15
                    elif edad_int > 30:
                        porcentaje = 0.25
                    else:
                        porcentaje = 0.0

                    descuento = total_sin_descuento * porcentaje
                    total_pagar = total_sin_descuento - descuento

                    resultado = {
                        "nombre": nombre,
                        "total_sin_descuento": f"${total_sin_descuento:,.0f}".replace(",", "."),
                        "descuento": f"${descuento:,.0f}".replace(",", "."),
                        "total_pagar": f"${total_pagar:,.0f}".replace(",", "."),
                        "porcentaje": int(porcentaje * 100),
                    }

            except ValueError:
                error = "La edad y la cantidad deben ser números enteros."

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error,
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
    )

USUARIOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"},
}

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    error = None
    nombre = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip().lower()
        contrasena = request.form.get("contrasena", "")

        usuario = USUARIOS.get(nombre)

        if usuario and usuario["password"] == contrasena:
            mensaje = f"Bienvenido {usuario['rol']} {nombre}"
        else:
            error = "Usuario o contraseña incorrectos"

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        error=error,
        nombre=nombre,
    )


if __name__ == "__main__":
    app.run(debug=True)