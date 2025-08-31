
# GEMELO DIGITAL DEL TRANSFORMADOR – VERSION 3


import asyncio
import json
from pathlib import Path

# =========================
# Importar módulos internos
# =========================
from MODBUS.server_Ini import iniciar_servidor_modbus
from ALARM.Alarma_Ini import iniciar_alarmas
from SIM.Sim_Ini import iniciar_simulaciones

# =========================
# Cargar configuración inicial
# =========================
BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR / "Señales.json"

with open(JSON_FILE, "r", encoding="utf-8") as f:
    señales = json.load(f)

# =========================
# Orquestador principal
# =========================
async def main():
    print("Iniciando GEMELO DIGITAL V3...")

    # 1. Iniciar servidor Modbus
    context, identity = await iniciar_servidor_modbus(señales)

    # 2. Iniciar sistema de alarmas
    await iniciar_alarmas(context, señales)

    # 3. Iniciar simulaciones dinámicas
    await iniciar_simulaciones(context, señales)

    print("Gemelo Digital en ejecución. Esperando conexiones Modbus y simulaciones...")
    while True:
        await asyncio.sleep(1)

# =========================
# Entrada principal
# =========================
if __name__ == "__main__":
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        # Consola normal (no hay loop corriendo)
        asyncio.run(main())
    else:
        # Spyder / Jupyter (ya hay loop corriendo)
        loop.create_task(main())
        print("🚀 Gemelo Digital ejecutándose en el loop existente (Spyder/Jupyter).")
        print("   Para detenerlo, reinicia el kernel/la consola.")
