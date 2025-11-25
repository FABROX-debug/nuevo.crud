import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import datetime

from models import reportes
from utils.styles import BACKGROUND_COLOR

class ReportesForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Reportes y Estadísticas")
        self.geometry("1000x700")
        self.configure(bg=BACKGROUND_COLOR)
        
        self.crear_widgets()
        
    def crear_widgets(self):
        # --- HEADER ---
        header = tk.Frame(self, bg=BACKGROUND_COLOR)
        header.pack(fill="x", padx=20, pady=20)
        
        tk.Label(header, text="Centro de Reportes", font=("Segoe UI", 20, "bold"), bg=BACKGROUND_COLOR).pack(anchor="w")
        tk.Label(header, text="Seleccione un reporte para visualizar", font=("Segoe UI", 10), bg=BACKGROUND_COLOR, fg="gray").pack(anchor="w")
        
        # --- CONTENEDOR PRINCIPAL (Split: Izq controles, Der tabla) ---
        main_frame = tk.Frame(self, bg=BACKGROUND_COLOR)
        main_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # PANEL IZQUIERDO (CONTROLES)
        left_panel = tk.Frame(main_frame, bg="white", width=300)
        left_panel.pack(side="left", fill="y", padx=(0, 20))
        left_panel.pack_propagate(False)
        
        tk.Label(left_panel, text="Tipos de Reporte", font=("Segoe UI", 12, "bold"), bg="white").pack(pady=15)
        
        # Lista de reportes
        self.report_options = [
            ("Top 5 Médicos", "top_medicos"),
            ("Citas por Médico", "citas_medico"),
            ("Historial Paciente", "historial_paciente"),
            ("Médicos por Especialidad", "medicos_especialidad"),
            ("Citas por Rango Fechas", "citas_rango"),
            ("Horarios Disponibles", "horarios_disponibles"),
            ("Estadística Estados", "estadistica_estados"),
            ("Pacientes Inactivos", "pacientes_inactivos"),
            ("Auditoría Reciente", "auditoria"),
            ("Ingresos Estimados", "ingresos_mes")
        ]
        
        self.selected_report = tk.StringVar(value="top_medicos")
        
        for text, value in self.report_options:
            rb = ttk.Radiobutton(left_panel, text=text, variable=self.selected_report, value=value, command=self.actualizar_parametros)
            rb.pack(anchor="w", padx=20, pady=5)
            
        # Área de Parámetros Dinámicos
        self.param_frame = tk.LabelFrame(left_panel, text="Parámetros", bg="white", padx=10, pady=10)
        self.param_frame.pack(fill="x", padx=10, pady=20)
        
        self.btn_consultar = ttk.Button(left_panel, text="Consultar Reporte", command=self.ejecutar_reporte)
        self.btn_consultar.pack(pady=10, padx=20, fill="x")
        
        # PANEL DERECHO (TABLA RESULTADOS)
        right_panel = tk.Frame(main_frame, bg="white")
        right_panel.pack(side="right", fill="both", expand=True)
        
        # Treeview
        self.tree = ttk.Treeview(right_panel, show="headings")
        self.tree.pack(side="left", fill="both", expand=True)
        
        scroll = ttk.Scrollbar(right_panel, orient="vertical", command=self.tree.yview)
        scroll.pack(side="right", fill="y")
        self.tree.configure(yscroll=scroll.set)
        
        # Inicializar parámetros
        self.actualizar_parametros()

    def actualizar_parametros(self):
        # Limpiar frame de parámetros
        for widget in self.param_frame.winfo_children():
            widget.destroy()
            
        report = self.selected_report.get()
        self.entries = {}
        
        if report == "citas_medico":
            tk.Label(self.param_frame, text="ID Médico:", bg="white").pack(anchor="w")
            e = ttk.Entry(self.param_frame)
            e.pack(fill="x")
            self.entries["id_medico"] = e
            
        elif report == "historial_paciente":
            tk.Label(self.param_frame, text="ID Paciente:", bg="white").pack(anchor="w")
            e = ttk.Entry(self.param_frame)
            e.pack(fill="x")
            self.entries["id_paciente"] = e
            
        elif report == "medicos_especialidad":
            tk.Label(self.param_frame, text="Especialidad:", bg="white").pack(anchor="w")
            e = ttk.Entry(self.param_frame)
            e.pack(fill="x")
            self.entries["especialidad"] = e
            
        elif report == "citas_rango":
            tk.Label(self.param_frame, text="Fecha Inicio:", bg="white").pack(anchor="w")
            d1 = DateEntry(self.param_frame, date_pattern='yyyy-mm-dd')
            d1.pack(fill="x")
            self.entries["fecha_inicio"] = d1
            
            tk.Label(self.param_frame, text="Fecha Fin:", bg="white").pack(anchor="w")
            d2 = DateEntry(self.param_frame, date_pattern='yyyy-mm-dd')
            d2.pack(fill="x")
            self.entries["fecha_fin"] = d2
            
        elif report == "horarios_disponibles":
            tk.Label(self.param_frame, text="ID Médico:", bg="white").pack(anchor="w")
            e = ttk.Entry(self.param_frame)
            e.pack(fill="x")
            self.entries["id_medico"] = e
            
        elif report == "ingresos_mes":
            tk.Label(self.param_frame, text="Mes (1-12):", bg="white").pack(anchor="w")
            e1 = ttk.Entry(self.param_frame)
            e1.pack(fill="x")
            self.entries["mes"] = e1
            
            tk.Label(self.param_frame, text="Año:", bg="white").pack(anchor="w")
            e2 = ttk.Entry(self.param_frame)
            e2.insert(0, str(datetime.datetime.now().year))
            e2.pack(fill="x")
            self.entries["anio"] = e2
            
        elif report == "auditoria":
            tk.Label(self.param_frame, text="Límite filas:", bg="white").pack(anchor="w")
            e = ttk.Entry(self.param_frame)
            e.insert(0, "50")
            e.pack(fill="x")
            self.entries["limite"] = e
            
        else:
            tk.Label(self.param_frame, text="Sin parámetros requeridos", bg="white", fg="gray").pack()

    def ejecutar_reporte(self):
        report = self.selected_report.get()
        data = []
        columns = []
        
        try:
            if report == "top_medicos":
                data = reportes.reporte_top_medicos()
                columns = ["Médico", "Total Citas"]
                
            elif report == "citas_medico":
                id_med = self.entries["id_medico"].get()
                if not id_med: return
                data = reportes.reporte_citas_medico(int(id_med))
                columns = ["ID Cita", "Paciente", "Fecha Reg", "Fecha Cita", "Hora", "Estado"]
                
            elif report == "historial_paciente":
                id_pac = self.entries["id_paciente"].get()
                if not id_pac: return
                data = reportes.reporte_historial_paciente(int(id_pac))
                columns = ["ID Cita", "Médico", "Especialidad", "Fecha", "Estado"]
                
            elif report == "medicos_especialidad":
                esp = self.entries["especialidad"].get()
                data = reportes.reporte_medicos_especialidad(esp)
                columns = ["ID", "Nombre", "DNI", "Estado"]
                
            elif report == "citas_rango":
                f1 = self.entries["fecha_inicio"].get_date()
                f2 = self.entries["fecha_fin"].get_date()
                data = reportes.reporte_citas_rango(f1, f2)
                columns = ["ID", "Paciente", "Médico", "Fecha", "Hora"]
                
            elif report == "horarios_disponibles":
                id_med = self.entries["id_medico"].get()
                if not id_med: return
                data = reportes.reporte_horarios_disponibles(int(id_med))
                columns = ["ID Horario", "Fecha", "Inicio", "Fin"]
                
            elif report == "estadistica_estados":
                data = reportes.reporte_estadistica_estados()
                columns = ["Estado", "Cantidad"]
                
            elif report == "pacientes_inactivos":
                data = reportes.reporte_pacientes_inactivos()
                columns = ["ID", "Nombre", "Correo", "Última Cita"]
                
            elif report == "auditoria":
                lim = self.entries["limite"].get()
                data = reportes.reporte_auditoria(int(lim))
                columns = ["ID", "Tabla", "Operación", "Usuario BD", "Fecha", "Datos Old", "Datos New"]
                
            elif report == "ingresos_mes":
                mes = self.entries["mes"].get()
                anio = self.entries["anio"].get()
                if not mes or not anio: return
                data = reportes.reporte_ingresos_mes(int(mes), int(anio))
                columns = ["Especialidad", "Citas Atendidas", "Ingreso Est."]
                
            # Actualizar Tabla
            self.mostrar_resultados(columns, data)
            
        except ValueError:
            messagebox.showerror("Error", "Verifique los tipos de datos ingresados.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    def mostrar_resultados(self, columns, data):
        # Limpiar columnas anteriores
        self.tree["columns"] = columns
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100) # Ajuste básico
            
        # Limpiar datos anteriores
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Insertar nuevos
        for row in data:
            self.tree.insert("", "end", values=row)
