import json

# ==============================
# Clase Producto
# ==============================

class Producto:
    def _init_(self, id_producto, nombre, cantidad, precio):
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Métodos getters
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_cantidad(self):
        return self.__cantidad

    def get_precio(self):
        return self.__precio

    # Métodos setters
    def set_cantidad(self, nueva_cantidad):
        self.__cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        self.__precio = nuevo_precio

    # Convertir objeto a diccionario (para guardar en JSON)
    def to_dict(self):
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }


# ==============================
# Clase Inventario
# ==============================

class Inventario:
    def _init_(self):
        # Diccionario para almacenar productos
        # Clave = ID del producto
        # Valor = Objeto Producto
        self.productos = {}

    # Añadir producto
    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            print("⚠️ Ya existe un producto con ese ID.")
        else:
            self.productos[producto.get_id()] = producto
            print("✅ Producto añadido correctamente.")

    # Eliminar producto
    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("🗑 Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    # Actualizar producto
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id_producto].set_precio(precio)
            print("🔄 Producto actualizado.")
        else:
            print("❌ Producto no encontrado.")

    # Buscar por nombre
    def buscar_por_nombre(self, nombre):
        encontrados = []
        for producto in self.productos.values():
            if nombre.lower() in producto.get_nombre().lower():
                encontrados.append(producto)

        if encontrados:
            for p in encontrados:
                print(f"ID: {p.get_id()} | Nombre: {p.get_nombre()} | "
                      f"Cantidad: {p.get_cantidad()} | Precio: ${p.get_precio()}")
        else:
            print("❌ No se encontraron productos con ese nombre.")

    # Mostrar todos
    def mostrar_todos(self):
        if not self.productos:
            print("📦 Inventario vacío.")
        else:
            for p in self.productos.values():
                print(f"ID: {p.get_id()} | Nombre: {p.get_nombre()} | "
                      f"Cantidad: {p.get_cantidad()} | Precio: ${p.get_precio()}")

    # Guardar en archivo
    def guardar_en_archivo(self, archivo):
        with open(archivo, "w") as f:
            json.dump(
                {id: prod.to_dict() for id, prod in self.productos.items()},
                f,
                indent=4
            )
        print("💾 Inventario guardado correctamente.")

    # Cargar desde archivo
    def cargar_desde_archivo(self, archivo):
        try:
            with open(archivo, "r") as f:
                datos = json.load(f)
                for id, info in datos.items():
                    producto = Producto(
                        info["id"],
                        info["nombre"],
                        info["cantidad"],
                        info["precio"]
                    )
                    self.productos[id] = producto
            print("📂 Inventario cargado correctamente.")
        except FileNotFoundError:
            print("⚠️ No existe archivo previo. Se creará uno nuevo.")


# ==============================
# Menú Interactivo
# ==============================

def menu():
    inventario = Inventario()
    inventario.cargar_desde_archivo("inventario.json")

    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Guardar y salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.añadir_producto(producto)

        elif opcion == "2":
            id_producto = input("Ingrese ID a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("Ingrese ID a actualizar: ")
            cantidad = input("Nueva cantidad (Enter para omitir): ")
            precio = input("Nuevo precio (Enter para omitir): ")

            inventario.actualizar_producto(
                id_producto,
                int(cantidad) if cantidad else None,
                float(precio) if precio else None
            )

        elif opcion == "4":
            nombre = input("Ingrese nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            inventario.guardar_en_archivo("inventario.json")
            print("👋 Saliendo del sistema...")
            break

        else:
            print("❌ Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu()