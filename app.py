# servicios.py

from servicios import *
from archivos import *

inventario = []

def menu():
    while True:
        print("\n=== MENÚ ===")
        print("1. Agregar")
        print("2. Mostrar")
        print("3. Buscar")
        print("4. Actualizar")
        print("5. Eliminar")
        print("6. Estadísticas")
        print("7. Guardar CSV")
        print("8. Cargar CSV")
        print("9. Salir")

        opcion = input("Seleccione: ")

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                agregar_producto(inventario, nombre, precio, cantidad)

            elif opcion == "2":
                mostrar_inventario(inventario)

            elif opcion == "3":
                nombre = input("Buscar: ")
                p = buscar_producto(inventario, nombre)
                print(p if p else "No encontrado")

            elif opcion == "4":
                nombre = input("Producto: ")
                precio = float(input("Nuevo precio: "))
                cantidad = int(input("Nueva cantidad: "))
                if actualizar_producto(inventario, nombre, precio, cantidad):
                    print("Actualizado")
                else:
                    print("No encontrado")

            elif opcion == "5":
                nombre = input("Eliminar: ")
                print("Eliminado" if eliminar_producto(inventario, nombre) else "No encontrado")

            elif opcion == "6":
                stats = calcular_estadisticas(inventario)
                if stats:
                    print(f"Unidades: {stats['unidades']}")
                    print(f"Valor total: {stats['valor']}")
                    print(f"Más caro: {stats['caro']['nombre']}")
                    print(f"Mayor stock: {stats['stock']['nombre']}")
                else:
                    print("Inventario vacío")

            elif opcion == "7":
                ruta = input("Ruta archivo: ")
                guardar_csv(inventario, ruta)

            elif opcion == "8":
                ruta = input("Ruta archivo: ")
                nuevos = cargar_csv(ruta)

                if nuevos:
                    decision = input("¿Sobrescribir? (S/N): ").lower()
                    if decision == "s":
                        inventario.clear()
                        inventario.extend(nuevos)
                    else:
                        inventario.extend(nuevos)

            elif opcion == "9":
                print("Adiós")
                break

            else:
                print("Opción inválida")

        except Exception:
            print("Error en los datos, intenta nuevamente")


menu()