# db_oracle.py
# -----------------------------------------------------------
# Manejo de conexión a Oracle Database 21c/18c
# Funciones para ejecutar SELECT, INSERT, UPDATE y DELETE
# IMPLEMENTACIÓN SIN POOL DE CONEXIONES (Conexión directa)
# -----------------------------------------------------------

import cx_Oracle
from tkinter import messagebox
from db_config import DB_USER, DB_PASSWORD, DB_ENCODING, get_dsn

# -----------------------------------------------------------
# OBTENER CONEXIÓN
# -----------------------------------------------------------
def get_connection():
    """
    Crea y retorna una nueva conexión a la base de datos.
    Si falla, muestra un error visual.
    """
    try:
        dsn = get_dsn()
        conn = cx_Oracle.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            dsn=dsn,
            encoding=DB_ENCODING,
            nencoding=DB_ENCODING
        )
        return conn

    except cx_Oracle.Error as e:
        messagebox.showerror("Error de Conexión", f"No se pudo conectar a Oracle:\n{e}")
        return None


# -----------------------------------------------------------
# STORED PROCEDURES (CON REF CURSOR)
# -----------------------------------------------------------
def execute_proc_cursor(proc_name, params=None):
    """
    Ejecuta un procedimiento almacenado que devuelve un cursor (SYS_REFCURSOR).
    Asume que el cursor es el ÚLTIMO parámetro de salida.
    """
    conn = get_connection()
    if conn is None:
        return []

    cur = None
    try:
        cur = conn.cursor()
        # Variable para el REF CURSOR de salida
        out_cursor = conn.cursor()
        
        # Preparamos los parámetros: los de entrada + el cursor de salida al final
        args = (params or []) + [out_cursor]
        
        cur.callproc(proc_name, args)
        
        # Recuperamos los datos del cursor de salida
        rows = out_cursor.fetchall()
        return rows

    except cx_Oracle.Error as e:
        handle_oracle_error(e, f"Error al ejecutar {proc_name}")
        return []

    finally:
        if cur:
            try:
                cur.close()
            except:
                pass
        if conn:
            try:
                conn.close()
            except:
                pass


# -----------------------------------------------------------
# MANEJO DE ERRORES
# -----------------------------------------------------------
def handle_oracle_error(error, context_msg="Error SQL"):
    """
    Parsea el error de Oracle para mostrar mensajes amigables si son
    errores de negocio (20000-20999).
    """
    error_obj, = error.args
    msg = error_obj.message
    code = error_obj.code

    # Errores definidos por usuario (RAISE_APPLICATION_ERROR)
    if 20000 <= code <= 20999:
        # Extraer solo el mensaje, quitando "ORA-20xxx: " y "ORA-06512..."
        # El formato suele ser "ORA-20001: Mensaje de error\nORA-06512: at..."
        clean_msg = msg.split('\n')[0] # Tomar primera línea
        # Quitar el prefijo ORA-XXXXX:
        if ':' in clean_msg:
            clean_msg = clean_msg.split(':', 1)[1].strip()
        
        messagebox.showwarning("Aviso", clean_msg)
    else:
        # Errores técnicos
        messagebox.showerror(context_msg, f"{context_msg}:\n{msg}")


# -----------------------------------------------------------
# SELECT (DEVUELVE LISTA DE TUPLAS)
# -----------------------------------------------------------
def fetch_all(query, params=None):
    conn = get_connection()
    if conn is None:
        return []

    cur = None
    try:
        cur = conn.cursor()
        cur.execute(query, params or {})
        rows = cur.fetchall()
        return rows

    except cx_Oracle.Error as e:
        handle_oracle_error(e, "Error al ejecutar SELECT")
        return []

    finally:
        if cur:
            try:
                cur.close()
            except:
                pass
        if conn:
            try:
                conn.close()
            except:
                pass


# -----------------------------------------------------------
# INSERT / UPDATE / DELETE
# -----------------------------------------------------------
def execute_query(query, params=None, commit=False):
    conn = get_connection()
    if conn is None:
        return

    cur = None
    try:
        cur = conn.cursor()
        cur.execute(query, params or {})

        if commit:
            conn.commit()

    except cx_Oracle.Error as e:
        # Si hay error, hacemos rollback por seguridad
        try:
            conn.rollback()
        except:
            pass
        handle_oracle_error(e, "Error en operación")

    finally:
        if cur:
            try:
                cur.close()
            except:
                pass
        if conn:
            try:
                conn.close()
            except:
                pass
