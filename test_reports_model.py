import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from models import reportes

def test_reports():
    print("\n--- Probando Reportes ---")

    try:
        print("1. Top Medicos:")
        data = reportes.reporte_top_medicos()
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")

        print("\n2. Estadistica Estados:")
        data = reportes.reporte_estadistica_estados()
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")

        print("\n3. Auditoria (ultimos 5):")
        data = reportes.reporte_auditoria(5)
        print(f"   Filas: {len(data)}")
        if data: print(f"   Ejemplo: {data[0]}")
        
    except Exception as e:
        print(f"ERROR en pruebas: {e}")

if __name__ == "__main__":
    test_reports()
