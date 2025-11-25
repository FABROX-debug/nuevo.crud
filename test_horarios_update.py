
from models.horarios import listar_horarios, actualizar_horario, crear_horario, eliminar_horario
from db_oracle import get_connection

def test_update():
    print("--- INICIO TEST ---")
    
    # 1. Crear un horario de prueba
    print("Creando horario de prueba...")
    data_create = {
        "id_medico": 1, # Asumiendo que existe medico 1
        "fecha": "2025-12-01",
        "hora_inicio": "08:00",
        "hora_fin": "12:00",
        "disponible": "S"
    }
    # Necesitamos el ID, pero crear_horario no lo devuelve.
    # Vamos a listar y buscar el último o usar uno existente.
    
    # Listar primero
    horarios = listar_horarios()
    if not horarios:
        print("No hay horarios. Creando uno...")
        crear_horario(data_create)
        horarios = listar_horarios()
        
    target = horarios[0]
    id_horario = target[0]
    print(f"Objetivo: ID {id_horario}, Fin actual: {target[6]}")
    
    # 2. Actualizar
    new_fin = "13:00" if target[6] != "13:00" else "14:00"
    print(f"Intentando actualizar Hora Fin a: {new_fin}")
    
    data_update = {
        "id_medico": target[1],
        "fecha": target[4], # YYYY-MM-DD
        "hora_inicio": target[5],
        "hora_fin": new_fin,
        "disponible": target[7]
    }
    
    try:
        actualizar_horario(id_horario, data_update)
        print("Update ejecutado sin error.")
    except Exception as e:
        print(f"FATAL: Error en update: {e}")
        return

    # 3. Verificar
    horarios_new = listar_horarios()
    found = False
    for h in horarios_new:
        if h[0] == id_horario:
            print(f"Verificación: ID {h[0]}, Fin nuevo: {h[6]}")
            if h[6] == new_fin:
                print("ÉXITO: El horario se actualizó correctamente.")
            else:
                print("FALLO: El horario NO cambió.")
            found = True
            break
            
    if not found:
        print("FALLO: No se encontró el horario tras update.")

if __name__ == "__main__":
    test_update()
