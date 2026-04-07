from servicios import *
from archivos import *
import re

inventario = []


def menu():
    print("\n--- MENÚ ---")
    print("1. Agregar")
    print("2. Mostrar")
    print("3. Buscar")
    print("4. Actualizar")
    print("5. Eliminar")
    print("6. Estadísticas")
    print("7. Guardar CSV")
    print("8. Cargar CSV")
    print("9. Salir")


while True:
    try:
        menu()
        opcion = int(input("Seleccione una opción: "))

        # ✅ AGREGAR PRODUCTO (VALIDADO)
        if opcion == 1:
            # Validar nombre (solo letras y espacios)
            while True:
                nombre = input("Nombre: ")
                if re.match(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$", nombre):
                    break
                else:
                    print(" Error: El nombre solo debe contener letras.")

            # Validar precio
            precio = float(input("Precio: "))
            if precio < 0:
                print(" Precio inválido.")
                continue

            # Validar cantidad
            cantidad = int(input("Cantidad: "))
            if cantidad < 0:
                print(" Cantidad inválida.")
                continue

            agregar_producto(inventario, nombre, precio, cantidad)

        elif opcion == 2:
            mostrar_inventario(inventario)

        elif opcion == 3:
            nombre = input("Buscar: ")
            p = buscar_producto(inventario, nombre)
            print(p if p else "No encontrado")

        elif opcion == 4:
            nombre = input("Producto: ")
            precio = input("Nuevo precio (enter para omitir): ")
            cantidad = input("Nueva cantidad (enter para omitir): ")

            actualizar_producto(
                inventario,
                nombre,
                float(precio) if precio else None,
                int(cantidad) if cantidad else None
            )

        elif opcion == 5:
            eliminar_producto(inventario, input("Nombre: "))

        elif opcion == 6:
            stats = calcular_estadisticas(inventario)
            if stats:
                print("\n--- ESTADÍSTICAS ---")
                print(f"Unidades totales: {stats['unidades_totales']}")
                print(f"Valor total: {stats['valor_total']}")
                print(f"Más caro: {stats['producto_mas_caro']['nombre']}")
                print(f"Mayor stock: {stats['producto_mayor_stock']['nombre']}")
            else:
                print("Inventario vacío.")

        elif opcion == 7:
            guardar_csv(inventario, "inventario.csv")

        elif opcion == 8:
            nuevos = cargar_csv("inventario.csv")

            if nuevos:
                decision = input("¿Sobrescribir inventario? (S/N): ").upper()

                if decision == "S":
                    inventario = nuevos
                else:
                    # fusión
                    for n in nuevos:
                        existente = buscar_producto(inventario, n["nombre"])
                        if existente:
                            existente["cantidad"] += n["cantidad"]
                            existente["precio"] = n["precio"]
                        else:
                            inventario.append(n)

        elif opcion == 9:
            print("Saliendo...")
            break

        else:
            print(" Opción inválida.")

    except ValueError:
        print(" Entrada inválida.")
    except Exception as e:
        print(f" Error inesperado: {e}")