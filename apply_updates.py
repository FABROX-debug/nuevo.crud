import cx_Oracle
from db_oracle import get_connection

def run_sql_file(filename):
    print(f"--- Ejecutando {filename} ---")
    conn = get_connection()
    if not conn:
        print("No se pudo conectar a la BD.")
        return

    cursor = conn.cursor()
    
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Separar comandos. 
    # NOTA: Esto es una aproximación simple. 
    # Para scripts complejos con PL/SQL (BEGIN...END) y triggers, 
    # lo mejor es ejecutar bloque por bloque si están separados por "/"
    
    # En nuestros archivos generados, usamos "/" para separar bloques PL/SQL
    # y ";" para sentencias SQL normales.
    
    # Vamos a normalizar: reemplazar "/" por ";" para splitear, 
    # PERO esto es riesgoso si el "/" está dentro de un string.
    # Mejor estrategia: Leer el archivo y buscar el delimitador "/"
    
    # Estrategia simplificada para este caso específico:
    # schema_update.sql tiene bloques PL/SQL terminados en "/"
    # inserts_pendientes.sql tiene INSERTs terminados en ";"
    
    commands = []
    current_cmd = []
    
    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith("--"):
            continue
            
        if line == "/":
            if current_cmd:
                commands.append("\n".join(current_cmd))
                current_cmd = []
        elif line.endswith(";"):
            # Si estamos dentro de un bloque BEGIN, el ; es parte del bloque
            # Si es un comando simple (INSERT, CREATE TABLE), el ; es el fin
            # Detección simple: si empieza con BEGIN o CREATE TRIGGER, esperamos "/"
            is_block = False
            if current_cmd:
                first_word = current_cmd[0].upper()
                if "TRIGGER" in first_word or "BEGIN" in first_word or "PROCEDURE" in first_word:
                    is_block = True
            
            # También revisar la línea actual si es el inicio
            if "TRIGGER" in line.upper() or "BEGIN" in line.upper() or "PROCEDURE" in line.upper():
                is_block = True

            current_cmd.append(line)
            if not is_block:
                # Quitar el ; final para cx_Oracle
                cmd_str = "\n".join(current_cmd)
                if cmd_str.endswith(";"):
                    cmd_str = cmd_str[:-1]
                commands.append(cmd_str)
                current_cmd = []
        else:
            current_cmd.append(line)
            
    # Si quedó algo (ej. ultimo bloque sin /)
    if current_cmd:
        commands.append("\n".join(current_cmd))

    # Ejecutar
    for cmd in commands:
        if not cmd.strip(): continue
        try:
            # Limpieza extra
            if cmd.endswith(";"): cmd = cmd[:-1]
            if cmd.endswith("/"): cmd = cmd[:-1]
            
            cursor.execute(cmd)
            print("Ejecutado correctamente.")
        except cx_Oracle.Error as e:
            # Ignorar errores de "ya existe" si es seguro
            error_obj, = e.args
            if error_obj.code in [955, 2261, 1]: # ORA-00955 (name used), ORA-02261 (unique exists), ORA-00001 (unique constraint)
                print(f"Advertencia (ignorable): {e}")
            else:
                print(f"Error ejecutando: {cmd[:50]}...\n{e}")

    conn.commit()
    cursor.close()
    # No cerramos conn aquí porque db_oracle usa pool y get_connection retorna del pool.
    # Deberíamos hacer release si db_oracle lo expone, pero fetch_all lo hace.
    # Aquí estamos usando get_connection raw.
    # Asumiremos que el script termina y el pool se cierra con atexit.

if __name__ == "__main__":
    try:
        # Ajusta las rutas si es necesario
        run_sql_file("sql/schema_update.sql")
        run_sql_file("sql/inserts_pendientes.sql")
        print("\n=== Actualización completada ===")
    except Exception as e:
        print(f"Error fatal: {e}")
