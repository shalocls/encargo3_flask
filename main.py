from flask import Flask, render_template, request, url_for, abort

app = Flask(__name__)

historial = []

@app.route("/")
def index():
    return render_template("index.html", historial=historial)

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        try:
            n1 = float(request.form["nota1"])
            n2 = float(request.form["nota2"])
            n3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])
        except:
            abort(400)

        if not (10 <= n1 <= 70 and 10 <= n2 <= 70 and 10 <= n3 <= 70 and 0 <= asistencia <= 100):
            abort(400)

        promedio = round((n1 + n2 + n3) / 3, 2)
        estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"

        historial.append(f"Ejercicio 1 → {estado} (Promedio {promedio})")

        return render_template(
            "resultado.html",
            titulo="Resultado Ejercicio 1",
            lineas=[
                f"Promedio: {promedio}",
                f"Asistencia: {asistencia}%",
                f"Estado: {estado}"
            ]
        )

    return render_template("ejercicio1.html")

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        n1 = request.form["nombre1"]
        n2 = request.form["nombre2"]
        n3 = request.form["nombre3"]

        if len({n1.lower(), n2.lower(), n3.lower()}) != 3:
            abort(400)

        mayor = max([n1, n2, n3], key=len)
        cantidad = len(mayor)

        historial.append(f"Ejercicio 2 → {mayor} ({cantidad} caracteres)")

        return render_template(
            "resultado.html",
            titulo="Resultado Ejercicio 2",
            lineas=[
                f"Nombre más largo: {mayor}",
                f"Cantidad de caracteres: {cantidad}"
            ]
        )

    return render_template("ejercicio2.html")

if __name__ == "__main__":
    app.run(debug=True)
