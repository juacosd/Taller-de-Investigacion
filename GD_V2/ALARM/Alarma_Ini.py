# -*- coding: utf-8 -*-
# ALARM/Alarma_Ini.py
# Manejo de alarmas del gemelo digital

import asyncio
from pymodbus.datastore import ModbusServerContext

# =========================
# Función principal
# =========================
async def iniciar_alarmas(context: ModbusServerContext, señales: dict):
    """
    Inicializa y gestiona las alarmas del transformador.
    
    :param context: Contexto Modbus (para leer/escribir registros)
    :param señales: Diccionario cargado desde Señales.json
    """

    async def ciclo_alarmas():
        while True:
            try:
                # Obtenemos el bloque de "Discrete Inputs" (alarmas)
                di_block = context[0].getValues(2, 0, count=20)  # 2 = DI, base 0

                # Actualizamos alarmas según señales.json
                alarmas = señales.get("alarmas", {})

                # Recorremos las alarmas en orden
                nuevos_valores = [0]  # [0] = comodín para no saltar el primer valor
                for nombre, config in alarmas.items():
                    valor = int(config.get("valor_inicial", 0))
                    nuevos_valores.append(valor)

                # Rellenamos hasta 20 posiciones
                while len(nuevos_valores) < 20:
                    nuevos_valores.append(0)

                # Escribimos en el datastore
                context[0].setValues(2, 0, nuevos_valores)

                # Debug en consola
                print(f"🔔 Alarmas actualizadas: {nuevos_valores}")

            except Exception as e:
                print(f"⚠️ Error en ciclo de alarmas: {e}")

            # Esperamos 2 segundos antes de revisar otra vez
            await asyncio.sleep(2)

    # Creamos la tarea asíncrona
    asyncio.create_task(ciclo_alarmas())
    print("📢 Gestión de alarmas iniciada.")

