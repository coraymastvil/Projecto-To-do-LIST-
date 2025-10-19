import sqlite3
from sqlite3 import Connection, Error

def conectar_bd(nombre_archivo: str) -> Connection | None:
    """Establece una conexión con la base de datos SQLite."""
    conexion = None
    try:
        conexion = sqlite3.connect(nombre_archivo)
    except Error as e:
        print(f"⚠️ No se pudo conectar a la base de datos: {e}")
    return conexion

def crear_tabla(conexion: Connection):
    """Crea la tabla 'tareas' si aún no existe."""
    try:
        sentencia_sql = """
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            completada BOOLEAN NOT NULL DEFAULT 0
        );
        """
        cursor_db = conexion.cursor()
        cursor_db.execute(sentencia_sql)
        conexion.commit()
    except Error as e:
        print(f"Error al crear la tabla: {e}")
