import random
from datetime import datetime, timedelta
from db_oracle import get_connection

# Importar modelos
from models.medicos import crear_medico
from models.pacientes import crear_paciente
from models.horarios import crear_horario
from models.citas import crear_cita

# Datos de prueba
ESPECIALIDADES = [
    "Cardiología", "Dermatología", "Pediatría", "Ginecología", 
    "Traumatología", "Neurología", "Oftalmología", "Psiquiatría",
    "Medicina General", "Urología"
]

NOMBRES_MEDICOS = [
    ("Dr. Alejandro Magno", "10000001"), ("Dra. Marie Curie", "10000002"),
    ("Dr. Gregory House", "10000003"), ("Dra. Meredith Grey", "10000004"),
    ("Dr. Stephen Strange", "10000005"), ("Dra. Michaela Quinn", "10000006"),
    ("Dr. Leonard McCoy", "10000007"), ("Dra. Dana Scully", "10000008"),
    ("Dr. John Watson", "10000009"), ("Dra. Doogie Howser", "10000010")
]

NOMBRES_PACIENTES = [
    ("Juan Pérez", "20000001"), ("María García", "20000002"),
    ("Carlos López", "20000003"), ("Ana Martínez", "20000004"),
    ("Luis Rodríguez", "20000005"), ("Laura Sánchez", "20000006"),
    ("Miguel Fernández", "20000007"), ("Sofía González", "20000008"),
    ("David Díaz", "20000009"), ("Elena Ruiz", "20000010"),
    ("Javier Morales", "20000011"), ("Lucía Castro", "20000012"),
    ("Daniel Ortiz", "20000013"), ("Paula Vargas", "20000014"),
    ("Gabriel Ramos", "20000015")
]

def poblar_medicos():
    print("--- Insertando Médicos ---")
    ids_medicos = []
    # Obtener conexión para consultar IDs después de insertar (o asumir secuencia)
    # Mejor usamos la función crear_medico y luego consultamos todos
    
    for nombre, dni in NOMBRES_MEDICOS:
        especialidad = random.choice(ESPECIALIDADES)
        data = {
            "dni": dni,
            "nombre": nombre,
            "especialidad": especialidad,
            "estado": "S"
        }
        try:
            crear_medico(data)
            print(f"Médico creado: {nombre}")
        except Exception as e:
            print(f"Error creando médico {nombre}: {e}")

def poblar_pacientes():
    print("\n--- Insertando Pacientes ---")
    for nombre, dni in NOMBRES_PACIENTES:
        data = {
            "dni": dni,
            "nombre": nombre,
            "correo": f"{nombre.lower().replace(' ', '.')}@example.com",
            "telefono": f"9{random.randint(10000000, 99999999)}"
        }
        try:
            crear_paciente(data)
            print(f"Paciente creado: {nombre}")
        except Exception as e:
            print(f"Error creando paciente {nombre}: {e}")

def poblar_horarios_y_citas():
    print("\n--- Insertando Horarios y Citas ---")
    from models.medicos import listar_medicos
    from models.pacientes import listar_pacientes
    from models.horarios import listar_horarios
    
    medicos = listar_medicos()
    pacientes = listar_pacientes()
    
    if not medicos or not pacientes:
        print("No hay médicos o pacientes suficientes.")
        return

    fecha_base = datetime.now().date()
    
    # Crear horarios para los próximos 7 días
    for i in range(7):
        fecha = fecha_base + timedelta(days=i)
        fecha_str = fecha.strftime("%Y-%m-%d")
        
        for medico in medicos:
            # 50% de probabilidad de que el médico trabaje ese día
            if random.random() > 0.5:
                continue
                
            id_medico = medico[0]
            
            # Crear 3 turnos por día
            horas = [("09:00", "09:30"), ("10:00", "10:30"), ("11:00", "11:30")]
            
            for h_ini, h_fin in horas:
                data_horario = {
                    "id_medico": id_medico,
                    "fecha": fecha_str,
                    "hora_inicio": h_ini,
                    "hora_fin": h_fin,
                    "disponible": "S"
                }
                try:
                    crear_horario(data_horario)
                    # print(f"Horario creado para médico {id_medico} el {fecha_str} a las {h_ini}")
                except Exception as e:
                    print(f"Error horario: {e}")

    # Ahora crear algunas citas
    # Recargamos horarios para obtener sus IDs
    horarios = listar_horarios() # Esto devuelve tuplas
    # Filtrar solo los disponibles ("S")
    horarios_disp = [h for h in horarios if h[7] == "S"] # h[7] es DISPONIBLE según tu modelo
    
    print(f"Horarios disponibles encontrados: {len(horarios_disp)}")
    
    # Crear citas para el 30% de los horarios disponibles
    num_citas = int(len(horarios_disp) * 0.3)
    
    for _ in range(num_citas):
        if not horarios_disp:
            break
            
        horario = horarios_disp.pop(random.randint(0, len(horarios_disp)-1))
        paciente = random.choice(pacientes)
        
        # horario: (ID_HORARIO, ID_MEDICO, NOMBRE_MED, ESP, FECHA, INICIO, FIN, DISP)
        id_horario = horario[0]
        id_medico = horario[1]
        id_paciente = paciente[0]
        
        motivos = ["Consulta general", "Dolor de cabeza", "Chequeo anual", "Fiebre", "Seguimiento"]
        
        data_cita = {
            "id_paciente": id_paciente,
            "id_medico": id_medico,
            "id_horario": id_horario,
            "motivo": random.choice(motivos)
        }
        
        try:
            crear_cita(data_cita)
            print(f"Cita creada: Paciente {id_paciente} con Médico {id_medico}")
        except Exception as e:
            print(f"Error creando cita: {e}")

if __name__ == "__main__":
    try:
        poblar_medicos()
        poblar_pacientes()
        poblar_horarios_y_citas()
        print("\n=== Datos poblados exitosamente ===")
    except Exception as e:
        print(f"\nError general: {e}")
