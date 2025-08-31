# -*- coding: utf-8 -*-
# Simulamos variaciones de Voltaje
import asyncio
import random

async def simular_voltaje(context, señales):
    """
    Simula fluctuaciones en el voltaje primario y secundario del transformador.
    """
    while True:
        volt_prim = señales["medidas"]["voltaje_primario_kv"]["valor_inicial"]

        # Fluctuación ±5%
        factor = random.uniform(0.95, 1.05)
        señales["medidas"]["voltaje_primario_kv"]["valor_inicial"] = volt_prim * factor
        señales["medidas"]["voltaje_secundario_kv"]["valor_inicial"] = señales["medidas"]["voltaje_primario_kv"]["valor_inicial"] * 0.0345  # relación 115kV -> 4kV (ejemplo)

        # Alarma de sobrevoltaje
        señales["alarmas"]["sobrevoltaje"]["valor_inicial"] = 1 if señales["medidas"]["voltaje_secundario_kv"]["valor_inicial"] > 4.5 else 0

        await asyncio.sleep(3)

