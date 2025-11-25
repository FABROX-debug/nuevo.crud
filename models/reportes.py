from db_oracle import execute_proc_cursor

# -----------------------------------------------------------------------------
# FUNCIONES ESPECÍFICAS PARA CADA REPORTE
# -----------------------------------------------------------------------------

def reporte_citas_medico(id_medico):
    return execute_proc_cursor("SP_REPORTE_CITAS_MEDICO", [id_medico])

def reporte_historial_paciente(id_paciente):
    return execute_proc_cursor("SP_REPORTE_HISTORIAL_PACIENTE", [id_paciente])

def reporte_medicos_especialidad(especialidad):
    return execute_proc_cursor("SP_REPORTE_MEDICOS_ESPECIALIDAD", [especialidad])

def reporte_top_medicos():
    return execute_proc_cursor("SP_REPORTE_TOP_MEDICOS", [])

def reporte_citas_rango(fecha_inicio, fecha_fin):
    # cx_Oracle maneja datetime de python a DATE de oracle automáticamente
    return execute_proc_cursor("SP_REPORTE_CITAS_RANGO", [fecha_inicio, fecha_fin])

def reporte_horarios_disponibles(id_medico):
    return execute_proc_cursor("SP_REPORTE_HORARIOS_DISPONIBLES", [id_medico])

def reporte_estadistica_estados():
    return execute_proc_cursor("SP_REPORTE_ESTADISTICA_ESTADOS", [])

def reporte_pacientes_inactivos():
    return execute_proc_cursor("SP_REPORTE_PACIENTES_INACTIVOS", [])

def reporte_auditoria(limite=50):
    return execute_proc_cursor("SP_REPORTE_AUDITORIA", [limite])

def reporte_ingresos_mes(mes, anio):
    return execute_proc_cursor("SP_REPORTE_INGRESOS_MES", [mes, anio])
