import psutil
import time
import json

# 🔍 Reemplazá este PID con el que imprime tu test (os.getpid())
pid = 12345  
proceso = psutil.Process(pid)

reporte = {
    "PID": pid,
    "Muestras": []
}

print(f"📡 Monitoreando proceso PID {pid}...")

for i in range(10):  # 10 muestras, una por segundo
    cpu = proceso.cpu_percent(interval=1)
    mem = proceso.memory_info().rss / (1024 * 1024)  # MB
    muestra = {
        "Segundo": i + 1,
        "CPU (%)": cpu,
        "Memoria (MB)": round(mem, 2)
    }
    print(muestra)
    reporte["Muestras"].append(muestra)

# 📝 Guardar reporte en JSON
with open("reporte_perfilador_externo.json", "w", encoding="utf-8") as f:
    json.dump(reporte, f, indent=4, ensure_ascii=False)

print("✅ Perfilado completo. Reporte guardado.")