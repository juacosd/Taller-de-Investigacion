# Simulamos variaciones en la carga

import asyncio
import random

async def simular_carga(context, señales):
    """
    Simula variaciones en la corriente secundaria por cambios de carga.
    """
    while True:
        corriente_sec = señales["medidas"]["corriente_secundario_a"]["valor_inicial"]

        # Variación con ruido
        señales["medidas"]["corriente_secundario_a"]["valor_inicial"] = max(0, corriente_sec + random.uniform(-5, 8))

        # Alarma de sobrecorriente
        señales["alarmas"]["sobrecorriente"]["valor_inicial"] = 1 if corriente_sec > 300 else 0

        await asyncio.sleep(2)
# -*- coding: utf-8 -*-

