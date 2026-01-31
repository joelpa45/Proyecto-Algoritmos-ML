from flask import Flask, render_template, request
from procesamiento import cargar_y_preprocesar
from modelo import entrenar_modelo
from visualizacion import generar_grafico_html

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    grafico = None
    if request.method == 'POST':
        df = cargar_y_preprocesar(request.files['file'])
        X_test, y_test, y_pred = entrenar_modelo(df, request.form['algoritmo'])
        grafico = generar_grafico_html(X_test, y_test, y_pred, request.form['algoritmo'])
    return render_template('index.html', grafico=grafico)

if __name__ == '__main__':
    app.run(debug=True)