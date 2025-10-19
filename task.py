from connect_database import conectar_bd

NOMBRE_BD = "tareas.db"

def agregar_tarea(titulo: str):
    """Inserta una nueva tarea en la base de datos."""
    conexion = conectar_bd(NOMBRE_BD)
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO tareas (titulo, completada) VALUES (?, ?)", (titulo, False))
    conexion.commit()
    conexion.close()

def obtener_tareas():
    """Recupera todas las tareas almacenadas."""
    conexion = conectar_bd(NOMBRE_BD)
    cursor = conexion.cursor()
    cursor.execute("SELECT id, titulo, completada FROM tareas")
    resultado = cursor.fetchall()
    conexion.close()
    return resultado

def modificar_tarea(tarea_id: int, nuevo_titulo: str):
    """Actualiza el título de una tarea existente."""
    conexion = conectar_bd(NOMBRE_BD)
    cursor = conexion.cursor()
    cursor.execute("UPDATE tareas SET titulo = ? WHERE id = ?", (nuevo_titulo, tarea_id))
    conexion.commit()
    conexion.close()

def eliminar_tarea(tarea_id: int):
    """Elimina una tarea por su ID."""
    conexion = conectar_bd(NOMBRE_BD)
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM tareas WHERE id = ?", (tarea_id,))
    conexion.commit()
    conexion.close()

def completar_tarea(tarea_id: int):
    """Marca una tarea como completada."""
    conexion = conectar_bd(NOMBRE_BD)
    cursor = conexion.cursor()
    cursor.execute("UPDATE tareas SET completada = 1 WHERE id = ?", (tarea_id,))
    conexion.commit()
    conexion.close()
