import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Vluksm3026*",  # Deja vacío si así te funcionó antes
            database="tienda"
        )
        return conexion
    except Error as e:
        print(f"Error al conectar: {e}")
        return None

def crear_producto(nombre, precio, stock):
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        # Esta línea fallaba porque MySQL no tenía la columna 'stock'
        sql = "INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)"
        valores = (nombre, precio, stock)
        try:
            cursor.execute(sql, valores)
            conn.commit()
            print(f"✅ Producto '{nombre}' agregado correctamente.")
        except Error as e:
            print(f"❌ Error al insertar: {e}")
        finally:
            cursor.close()
            conn.close()

def leer_productos():
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos")
        for fila in cursor.fetchall():
            print(f"ID: {fila[0]} | Nombre: {fila[1]} | Precio: {fila[2]} | Stock: {fila[3]}")
        cursor.close()
        conn.close()

# --- PRUEBA ---
if __name__ == "__main__":
    print("--- Iniciando Operaciones CRUD ---")
    crear_producto("Laptop Gamer", 1200.50, 5)
    crear_producto("Teclado", 80.00, 10)
    
    print("\nInventario:")
    leer_productos()