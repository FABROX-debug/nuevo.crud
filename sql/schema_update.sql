-- ==========================================================
-- SCHEMA_UPDATE.SQL - ACTUALIZACIONES DE ESTRUCTURA Y LÓGICA
-- ==========================================================
-- Este script contiene las modificaciones necesarias para asegurar
-- la integridad y el correcto funcionamiento de los triggers y reportes.
-- ==========================================================

-- 1. AGREGAR CONSTRAINT UNIQUE A USUARIOS(DNI)
-- Justificación: El DNI es el vínculo lógico con MEDICOS y PACIENTES.
-- Debe ser único para evitar ambigüedades.
BEGIN
    EXECUTE IMMEDIATE 'ALTER TABLE USUARIOS ADD CONSTRAINT UQ_USUARIOS_DNI UNIQUE (DNI)';
EXCEPTION
    WHEN OTHERS THEN
        IF SQLCODE != -2261 THEN -- ORA-02261: tal clave única o primaria ya existe
            RAISE;
        END IF;
END;
/

-- 2. MEJORAS DE RENDIMIENTO (ÍNDICES)
-- Justificación: Los reportes hacen muchos JOINs por estas columnas.
CREATE INDEX IDX_CITAS_MEDICO ON CITAS(ID_MEDICO);
CREATE INDEX IDX_CITAS_PACIENTE ON CITAS(ID_PACIENTE);
CREATE INDEX IDX_CITAS_HORARIO ON CITAS(ID_HORARIO);
CREATE INDEX IDX_HORARIOS_MEDICO ON HORARIOS(ID_MEDICO);
CREATE INDEX IDX_HORARIOS_FECHA ON HORARIOS(FECHA);

-- 3. VALIDACIÓN DE LÓGICA DE NEGOCIO (PREVENIR DOUBLE BOOKING)
-- Justificación: Actualmente el sistema permite insertar una cita en un horario
-- que ya no está disponible (DISPONIBLE='N'). El trigger existente TRG_ACTUALIZAR_HORARIO_CITA
-- solo marca como 'N' *después* de insertar. Necesitamos validar *antes*.

CREATE OR REPLACE TRIGGER TRG_VALIDAR_CITA_DISPONIBLE
BEFORE INSERT ON CITAS
FOR EACH ROW
DECLARE
    v_disponible CHAR(1);
BEGIN
    -- Verificar si el horario está disponible
    SELECT DISPONIBLE INTO v_disponible
    FROM HORARIOS
    WHERE ID_HORARIO = :NEW.ID_HORARIO;

    IF v_disponible = 'N' THEN
        RAISE_APPLICATION_ERROR(-20002, 'El horario seleccionado ya no está disponible.');
    END IF;
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20003, 'El horario seleccionado no existe.');
END;
/
