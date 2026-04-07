# 📦 Sistema de Inventario en Python

Este proyecto es una aplicación de consola desarrollada en Python que permite gestionar un inventario de productos utilizando estructuras de datos, modularización y persistencia en archivos CSV.

---

## 🚀 Funcionalidades

El sistema permite realizar las siguientes operaciones:

* ➕ Agregar productos
* 📋 Mostrar inventario
* 🔍 Buscar productos
* ✏️ Actualizar productos
* ❌ Eliminar productos
* 📊 Ver estadísticas del inventario
* 💾 Guardar inventario en archivo CSV
* 📂 Cargar inventario desde archivo CSV

---

## 🧠 Estructura del proyecto

El código está organizado en módulos para mejorar la claridad y reutilización:

```
📁 inventario/
│── app.py          # Archivo principal (menú e interacción)
│── servicios.py    # Lógica del inventario (CRUD y estadísticas)
│── archivos.py     # Manejo de archivos CSV
│── inventario.csv  # Archivo generado (opcional)
```

---

## 📌 Estructura de datos

El inventario se almacena como una lista de diccionarios:

```python
{
    "nombre": str,
    "precio": float,
    "cantidad": int
}
```

---

## ⚙️ Explicación del código

### 🔹 app.py (archivo principal)

Contiene el menú interactivo que permite al usuario seleccionar opciones.

* Usa un bucle `while` para mantener el programa activo.
* Valida entradas del usuario.
* Llama a funciones de otros módulos.

Ejemplo:

```python
agregar_producto(inventario, nombre, precio, cantidad)
```

---

### 🔹 servicios.py (lógica del sistema)

Aquí están las funciones principales:

* `agregar_producto()` → Añade un producto
* `mostrar_inventario()` → Muestra todos los productos
* `buscar_producto()` → Busca por nombre
* `actualizar_producto()` → Modifica datos
* `eliminar_producto()` → Elimina un producto

---

### 📊 Estadísticas

La función `calcular_estadisticas()` calcula:

* Unidades totales
* Valor total del inventario
* Producto más caro
* Producto con mayor stock

Usa una función lambda:

```python
subtotal = lambda p: p["precio"] * p["cantidad"]
```

---

### 🔹 archivos.py (persistencia CSV)

Permite guardar y cargar datos:

#### Guardar:

```python
guardar_csv(inventario, "inventario.csv")
```

* Crea un archivo CSV con encabezado:

```
nombre,precio,cantidad
```

#### Cargar:

```python
cargar_csv("inventario.csv")
```

* Valida datos
* Omite filas incorrectas
* Maneja errores sin cerrar el programa

---

## 🔄 Fusión de datos

Al cargar un archivo, el usuario puede:

* **Sobrescribir** el inventario actual
* **Fusionar** los datos:

  * Suma cantidades si el producto existe
  * Actualiza el precio

---

## 🛡️ Validaciones

El sistema incluye:

* Nombre solo con letras
* Precio y cantidad no negativos
* Manejo de errores con `try/except`
* Mensajes claros al usuario

---

## ▶️ Cómo ejecutar

1. Abre el proyecto en VS Code
2. Ejecuta:

```
python app.py
```

---

## 🧪 Ejemplo de uso

1. Agregar productos
2. Guardar en CSV
3. Cerrar programa
4. Volver a cargar el archivo

---

## 🧹 Buenas prácticas aplicadas

* ✔ Modularización
* ✔ Uso de funciones
* ✔ Manejo de errores
* ✔ Código legible
* ✔ Documentación con docstrings

---

## 📈 Posibles mejoras

* Interfaz gráfica (Tkinter)
* Guardar en JSON
* Búsqueda avanzada
* Ordenamiento de productos

---

## 👨‍💻 Autor

Proyecto académico de gestión de inventario en Python.
