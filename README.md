
# 🛒 TiendaVirtual

Proyecto web de una tienda virtual simple desarrollada con **Flask (Python)**. Permite ver productos, agregarlos al carrito y administrar el inventario desde un panel de administración.

---

## 🧰 Tecnologías usadas

- Python 3.10+
- Flask
- HTML5 + CSS3
- JSON (como base de datos simple)
- Font Awesome (íconos)
- Bootstrap (opcional para estilos)

---

## 📦 Estructura del proyecto

```
TiendaVirtual/
│
├── app.py                  # Archivo principal de Flask
├── productos.json          # Base de datos de productos
├── static/                 # Archivos estáticos (CSS, imágenes, etc.)
│   └── IMG/
│   └── style.css
│   └── scripts.js
├── templates/              # Archivos HTML (Jinja2)
│   ├── index.html
│   ├── carrito.html
│   ├── admin.html
│   ├── agregar.html
├── venv/                   # Entorno virtual (opcional)
└── README.md               # Manual de instalación
```

---

## ✅ Requisitos previos

- Tener instalado Python 3.10 o superior.
- Tener `pip` (administrador de paquetes de Python).
- Editor de código (Visual Studio Code recomendado).
- (Opcional) Tener Git instalado.

---

## 🚀 Instalación paso a paso

### 1. Clonar o descargar el repositorio

```bash
git clone https://github.com/tuusuario/TiendaVirtual.git
cd TiendaVirtual
```

> O simplemente descarga y descomprime el ZIP del proyecto.

---

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

---

### 3. Activar el entorno virtual

#### En Windows:

```bash
venv\Scripts\activate
```

#### En macOS / Linux:

```bash
source venv/bin/activate
```

---

### 4. Instalar dependencias

```bash
pip install flask
```

---

### 5. Ejecutar el servidor

```bash
python app.py
```

Luego abre tu navegador en:

```
http://127.0.0.1:5000
```

---

## 📂 Agregar productos

Puedes agregar productos desde el panel de administración (`/admin`) usando el botón **Agregar nuevo producto**. Se guarda automáticamente en el archivo `productos.json`.

---

## 🧹 Cierre del proyecto

Para detener el servidor, presiona `CTRL+C` en la terminal.

Para desactivar el entorno virtual:

```bash
deactivate
```

---

## 📌 Notas adicionales

- Las imágenes deben estar alojadas en línea o ubicadas dentro de `/static/IMG/`.
- Este proyecto es educativo. No está optimizado para producción.
- Si quieres desplegarlo, considera usar **Render**, **Railway**, o **Heroku** y migrar a una base de datos real como SQLite o PostgreSQL.

---

## 👨‍💻 Autor

Julieth Amanda Cisneros Guatibonza
Proyecto académico con Flask.
2025

---
