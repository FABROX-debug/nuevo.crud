-- ==========================================================
-- INSERTS_PENDIENTES.SQL - DATOS COMPLEMENTARIOS
-- ==========================================================
-- Este script genera datos adicionales para validar correctamente
-- todos los reportes solicitados, especialmente aquellos que requieren
-- historial o volúmenes mayores de datos.
-- ==========================================================

-- 1. GENERAR HORARIOS PASADOS (Para simular historial de citas atendidas)
-- Medico 1 (Cardiología) - Mes pasado
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (1, ADD_MONTHS(TRUNC(SYSDATE), -1), '09:00', '09:30', 'N');
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (1, ADD_MONTHS(TRUNC(SYSDATE), -1), '09:30', '10:00', 'N');
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (1, ADD_MONTHS(TRUNC(SYSDATE), -1), '10:00', '10:30', 'N');

-- Medico 2 (Pediatría) - Mes pasado
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (2, ADD_MONTHS(TRUNC(SYSDATE), -1), '15:00', '15:30', 'N');
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (2, ADD_MONTHS(TRUNC(SYSDATE), -1), '15:30', '16:00', 'N');

-- Medico 3 (Dermatología) - Hace 2 meses
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (3, ADD_MONTHS(TRUNC(SYSDATE), -2), '11:00', '11:30', 'N');

-- 2. GENERAR CITAS ATENDIDAS (Para reportes de Top Medicos e Ingresos)
-- Usamos subconsultas para obtener los IDs de los horarios recién insertados
-- Nota: Esto asume que los horarios se insertaron en el orden anterior.

-- Citas para Medico 1
INSERT INTO CITAS (ID_PACIENTE, ID_MEDICO, ID_HORARIO, MOTIVO, ESTADO)
SELECT 1, 1, ID_HORARIO, 'Control mensual', 'ATENDIDA'
FROM HORARIOS 
WHERE ID_MEDICO = 1 AND DISPONIBLE = 'N' AND FECHA = ADD_MONTHS(TRUNC(SYSDATE), -1);

-- Citas para Medico 2
INSERT INTO CITAS (ID_PACIENTE, ID_MEDICO, ID_HORARIO, MOTIVO, ESTADO)
SELECT 2, 2, ID_HORARIO, 'Revisión pediátrica', 'ATENDIDA'
FROM HORARIOS 
WHERE ID_MEDICO = 2 AND DISPONIBLE = 'N' AND FECHA = ADD_MONTHS(TRUNC(SYSDATE), -1);

-- Cita para Medico 3
INSERT INTO CITAS (ID_PACIENTE, ID_MEDICO, ID_HORARIO, MOTIVO, ESTADO)
SELECT 3, 3, ID_HORARIO, 'Consulta piel', 'ATENDIDA'
FROM HORARIOS 
WHERE ID_MEDICO = 3 AND DISPONIBLE = 'N' AND FECHA = ADD_MONTHS(TRUNC(SYSDATE), -2);

-- 3. GENERAR PACIENTE INACTIVO (Para reporte de Pacientes Inactivos)
-- Ya existe LUIS TORRES (ID 5) en seed_data sin citas.
-- Vamos a asegurar que otro paciente tenga una cita muy antigua (> 6 meses).

-- Horario hace 8 meses
INSERT INTO HORARIOS (ID_MEDICO, FECHA, HORA_INICIO, HORA_FIN, DISPONIBLE) 
VALUES (4, ADD_MONTHS(TRUNC(SYSDATE), -8), '09:00', '09:30', 'N');

-- Cita hace 8 meses para Paciente 4 (ELENA MARTINEZ)
INSERT INTO CITAS (ID_PACIENTE, ID_MEDICO, ID_HORARIO, MOTIVO, ESTADO)
SELECT 4, 4, MAX(ID_HORARIO), 'Cita antigua', 'ATENDIDA'
FROM HORARIOS
WHERE ID_MEDICO = 4 AND FECHA = ADD_MONTHS(TRUNC(SYSDATE), -8);

COMMIT;
