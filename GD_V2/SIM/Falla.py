# -*- coding: utf-8 -*-

# Simulamos fallas

import asyncio
import random

async def simular_falla(context, señales):
    """
    Simula fallas críticas en el transformador.
    Cada cierto tiempo activa una de las fallas graves.
    """

    # Lista de fallas críticas que no dependen de simulaciones físicas
    fallas_criticas = [
        "cortocircuito",
        "gas_buchholz",
        "nivel_bajo_aceite",
        "disparo_general"
    ]

    while True:
        # Espera entre 30 y 60 segundos antes de inyectar una falla
        await asyncio.sleep(random.randint(30, 60))

        # Selecciona una falla al azar
        falla = random.choice(fallas_criticas)
        print(f"⚠️ Se simula una falla crítica: {falla}")

        # Activa la falla
        señales["alarmas"][falla]["valor_inicial"] = 1

        # Mantiene la falla unos segundos
        await asyncio.sleep(5)

        # Resetea la alarma
        señales["alarmas"][falla]["valor_inicial"] = 0
        print(f"✅ Falla {falla} resuelta")