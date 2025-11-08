from flask import Flask, render_template

app = Flask(__name__)

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')

# Ejecutar el servidor
if __name__ == '__main__':
    app.run(debug=True)
