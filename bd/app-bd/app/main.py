import mariadb
import sys

# --- 1. OBTENER LA CONEXIÓN ---
def obtener_conexion():
    """Establece y retorna el objeto de conexión."""
    try:
        conn = mariadb.connect(
            user='usuario',
            password='usuario',
            host='localhost',
            port=3306,
            database='equipo6'
        )
        return conn
    except mariadb.Error as e:
        print(f"❌ Error crítico de conexión: {e}")
        sys.exit(1)

# --- 2. EL CURSOR Y LÓGICA DE CONSULTA ---
def mostrar_tabla(nombre_tabla):
    """Usa el cursor para obtener y mostrar datos en pantalla."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    try:
        cursor.execute(f"SELECT * FROM {nombre_tabla}")
        
        columnas = [col[0] for col in cursor.description]
        print(f"\n>>> TABLA: {nombre_tabla.upper()} <<<")
        print(" | ".join(columnas))
        print("-" * 40)
        
        filas = cursor.fetchall()
        if not filas:
            print("La tabla está vacía.")
        for fila in filas:
            print(" | ".join(map(str, fila)))
            
    except mariadb.Error as e:
        print(f"❌ Error al leer la tabla: {e}")
    finally:
        cursor.close()
        conexion.close()

def agregar_cliente():
    """Calcula el siguiente código e inserta un nuevo cliente."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    try:
        # 1. Obtener el último código para la secuencia
        cursor.execute("SELECT MAX(cod_cliente) FROM CLIENTE")
        resultado = cursor.fetchone()
        
        # Si no hay registros, empezamos en 1. Si hay, sumamos 1 al máximo.
        ultimo_cod = resultado[0]
        nuevo_cod = 1 if ultimo_cod is None else ultimo_cod + 1
        
        print(f"\nRegistrando cliente con código automático: {nuevo_cod}")
        
        # 2. Pedir datos al usuario
        nombre = input("Nombre del cliente: ")
        apellido = input("Apellido del cliente: ")
        direccion = input("Direccion del cliente: ")
        telefono = input("Telefono del cliente: ")
        
        # 3. Insertar incluyendo el código generado
        query = "INSERT INTO CLIENTE (cod_cliente, nombre, apellidos, direccion, telefono) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (nuevo_cod, nombre, apellido, direccion, telefono))
        
        conexion.commit()
        print(f"✅ Cliente '{nombre} {apellido}' (ID: {nuevo_cod}) agregado exitosamente.")

    except mariadb.Error as e:
        print(f"❌ Error al insertar cliente: {e}")
    finally:
        cursor.close()
        conexion.close()

# --- 3. EL MENÚ PARA VER CONTENIDO ---
def ejecutar_menu():
    while True:
        print("\n" + "="*30)
        print("  Tienda Virtual ")
        print("="*30)
        print("1. Ver tabla de CLIENTE")
        print("2. Ver tabla de COMPRA")
        print("3. Ver tabla de PRODUCTO")
        print("4. Ver tabla de PROVEEDOR")
        print("5. Ver tabla de SUMINISTRA")
        print("6. Agregar CLIENTE")
        print("7. Salir")
        
        opcion = input("\nSeleccione opción: ")

        if opcion == "1":
            mostrar_tabla("CLIENTE")

        elif opcion == "2":
            mostrar_tabla("COMPRA")

        elif opcion == "3":
            mostrar_tabla("PRODUCTO")

        elif opcion == "4":
            mostrar_tabla("PROVEEDOR")

        elif opcion == "5":
            mostrar_tabla("SUMINISTRA")

        elif opcion == "6":
            agregar_cliente()

        elif opcion == "7":
            print("Cerrando aplicación...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    ejecutar_menu()
