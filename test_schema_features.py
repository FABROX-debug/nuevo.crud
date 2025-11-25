import cx_Oracle
from db_config import get_dsn, DB_USER, DB_PASSWORD

def test_plsql_features():
    """
    Script para verificar la ejecución de los nuevos procedimientos almacenados
    y triggers en la base de datos Oracle.
    """
    dsn = get_dsn()
    try:
        connection = cx_Oracle.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            dsn=dsn
        )
        print("Conexión exitosa para pruebas.")
        
        cursor = connection.cursor()

        # ---------------------------------------------------------
        # PRUEBA 1: Llamar a un reporte (SP_REPORTE_TOP_MEDICOS)
        # ---------------------------------------------------------
        print("\n--- Probando SP_REPORTE_TOP_MEDICOS ---")
        # Variable de salida para el cursor (REF CURSOR)
        out_cursor = connection.cursor()
        
        cursor.callproc("SP_REPORTE_TOP_MEDICOS", [out_cursor])
        
        rows = out_cursor.fetchall()
        if not rows:
            print("El reporte no devolvió datos (es normal si la BD está vacía).")
        else:
            print(f"Se encontraron {len(rows)} médicos en el top:")
            for row in rows:
                print(row)

        # ---------------------------------------------------------
        # PRUEBA 2: Verificar Trigger de Auditoría (Insertar Usuario)
        # ---------------------------------------------------------
        print("\n--- Probando Trigger de Auditoría (TRG_AUDIT_USUARIOS) ---")
        try:
            # Insertamos un usuario de prueba
            cursor.execute("""
                INSERT INTO USUARIOS (DNI, NOMBRE, TIPO, PASSWORD, ESTADO)
                VALUES ('99999999', 'USUARIO PRUEBA', 'PACIENTE', 'test', 'S')
            """)
            connection.commit()
            print("Usuario de prueba insertado.")
            
            # Verificamos si se creó registro en AUDITORIA
            cursor.execute("""
                SELECT TABLA, OPERACION, USUARIOBD, DATOS_NEW 
                FROM AUDITORIA 
                WHERE TABLA = 'USUARIOS' AND DATOS_NEW LIKE '%99999999%'
                ORDER BY ID_AUDITORIA DESC 
                FETCH FIRST 1 ROWS ONLY
            """)
            audit_row = cursor.fetchone()
            if audit_row:
                print("¡ÉXITO! Auditoría registrada correctamente:")
                print(audit_row)
            else:
                print("FALLO: No se encontró registro de auditoría.")
                
            # Limpieza
            cursor.execute("DELETE FROM USUARIOS WHERE DNI = '99999999'")
            connection.commit()
            
        except cx_Oracle.Error as e:
            print(f"Error probando trigger: {e}")

        # ---------------------------------------------------------
        # PRUEBA 3: Llamar a reporte con parámetros (SP_REPORTE_CITAS_MEDICO)
        # ---------------------------------------------------------
        print("\n--- Probando SP_REPORTE_CITAS_MEDICO (ID 1) ---")
        out_cursor_citas = connection.cursor()
        try:
            cursor.callproc("SP_REPORTE_CITAS_MEDICO", [1, out_cursor_citas])
            citas = out_cursor_citas.fetchall()
            print(f"Citas encontradas para médico ID 1: {len(citas)}")
        except cx_Oracle.Error as e:
            print(f"Error llamando a reporte de citas: {e}")

    except cx_Oracle.Error as e:
        print(f"Error conectando a Oracle: {e}")
    finally:
        if 'connection' in locals() and connection:
            connection.close()
            print("\nConexión cerrada.")

if __name__ == "__main__":
    test_plsql_features()
