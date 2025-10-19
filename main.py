import typer
from connect_database import conectar_bd, crear_tabla
from task import agregar_tarea, obtener_tareas, modificar_tarea, eliminar_tarea, completar_tarea

app = typer.Typer()
NOMBRE_BD = "tareas.db"

@app.command()
def init():
    """Inicializa la base de datos."""
    conexion = conectar_bd(NOMBRE_BD)
    crear_tabla(conexion)
    typer.echo("📁 Base de datos y tabla 'tareas' listas.")

@app.command()
def create(titulo: str):
    """Agrega una nueva tarea."""
    agregar_tarea(titulo)
    typer.echo(f"🆕 Tarea '{titulo}' creada con éxito.")

@app.command()
def list():
    """Muestra todas las tareas."""
    tareas = obtener_tareas()
    if not tareas:
        typer.echo("📭 No existen tareas aún.")
        return
    for t in tareas:
        estado = "✅" if t[2] else "❌"
        typer.echo(f"{t[0]} - {t[1]} {estado}")

@app.command()
def update(id: int, titulo: str):
    """Actualiza el nombre de una tarea."""
    modificar_tarea(id, titulo)
    typer.echo("✏️ Tarea modificada correctamente.")

@app.command()
def delete(id: int):
    """Elimina una tarea de la lista."""
    eliminar_tarea(id)
    typer.echo("🗑️ Tarea eliminada permanentemente.")

@app.command()
def complete(id: int):
    """Marca una tarea como completada."""
    completar_tarea(id)
    typer.echo("✅ Tarea marcada como completada.")

if __name__ == "__main__":
    app()
