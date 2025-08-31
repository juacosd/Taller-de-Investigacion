# Simulamos variaciones de temperatura
import asyncio
import random

async def simular_temperatura(context, señales):
    """
    Simula el incremento gradual de la temperatura de aceite y devanado.
    Activa alarmas si supera umbrales.
    """
    while True:
        # Valores actuales
        temp_aceite = señales["medidas"]["temperatura_aceite_c"]["valor_inicial"]
        temp_dev = señales["medidas"]["temperatura_devanado_c"]["valor_inicial"]

        # Dinámica con ruido
        señales["medidas"]["temperatura_aceite_c"]["valor_inicial"] = temp_aceite + random.uniform(-0.2, 0.6)
        señales["medidas"]["temperatura_devanado_c"]["valor_inicial"] = temp_dev + random.uniform(-0.3, 0.7)

        # Alarmas
        señales["alarmas"]["alta_temp_aceite"]["valor_inicial"] = 1 if temp_aceite > 80 else 0
        señales["alarmas"]["muy_alta_temp_aceite"]["valor_inicial"] = 1 if temp_aceite > 95 else 0

        await asyncio.sleep(2)
