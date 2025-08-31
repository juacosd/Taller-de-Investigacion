#Iniciamos Simulaciones

import asyncio
from SIM.Temperatura import simular_temperatura
from SIM.Carga import simular_carga
from SIM.Voltaje import simular_voltaje
from SIM.Falla import simular_falla

async def iniciar_simulaciones(context, señales):
    """
    Lanza todas las simulaciones en paralelo.
    """
    print("📢 Simulaciones iniciadas.")

    # Crear tareas para cada simulación
    asyncio.create_task(simular_temperatura(context, señales))
    asyncio.create_task(simular_carga(context, señales))
    asyncio.create_task(simular_voltaje(context, señales))
    asyncio.create_task(simular_falla(context, señales))