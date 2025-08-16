from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json, os

app = Flask(__name__)
app.secret_key = 'secreto'

def cargar_productos():
    with open('productos.json', encoding="utf-8") as f:
        return json.load(f)

def guardar_productos(productos):
    with open('productos.json', 'w', encoding="utf-8") as f:
        json.dump(productos, f, indent=4)

@app.route('/')
def index():
    productos = cargar_productos()
    return render_template('index.html', productos=productos)

@app.route('/carrito')
def carrito():
    carrito = session.get('carrito', [])
    return render_template('carrito.html', carrito=carrito)

@app.route('/agregar_carrito/<int:id>')
def agregar_carrito(id):
    productos = cargar_productos()
    producto = next((p for p in productos if p["id"] == id), None)
    if producto:
        session.setdefault('carrito', []).append(producto)
        session.modified = True
    return redirect(url_for('index'))

@app.route('/eliminar_carrito/<int:index>')
def eliminar_carrito(index):
    if 'carrito' in session and 0 <= index < len(session['carrito']):
        session['carrito'].pop(index)
        session.modified = True
    return redirect(url_for('carrito'))

@app.route('/admin')
def admin():
    productos = cargar_productos()
    return render_template('admin.html', productos=productos)

@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        productos = cargar_productos()
        nuevo = {
            "id": max([p["id"] for p in productos] or [0]) + 1,
            "nombre": request.form['nombre'],
            "precio": float(request.form['precio']),
            "imagen": request.form['imagen']
        }
        productos.append(nuevo)
        guardar_productos(productos)
        return redirect(url_for('admin'))
    return render_template('agregar.html')

@app.route('/eliminar_producto/<int:id>')
def eliminar_producto(id):
    productos = cargar_productos()
    productos = [p for p in productos if p["id"] != id]
    guardar_productos(productos)
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)
