#Servidor modbus Version 3


import asyncio
import struct
from pymodbus.server import StartAsyncTcpServer
from pymodbus.server.server import ModbusDeviceIdentification
from pymodbus.datastore import (
    ModbusDeviceContext,
    ModbusServerContext,
    ModbusSequentialDataBlock,
)

# =========================
# Utilidades
# =========================
def float_to_regs(value):
    """Convierte un float a dos registros Modbus (big-endian)."""
    b = struct.pack(">f", float(value))
    return [struct.unpack(">H", b[0:2])[0], struct.unpack(">H", b[2:4])[0]]

def get_val(signal):
    """Extrae valor_inicial del JSON con seguridad."""
    if isinstance(signal, dict):
        v = signal.get("valor_inicial", 0.0)
        return 0.0 if v is None else v
    return signal or 0.0


# =========================
# Inicialización del servidor
# =========================
async def iniciar_servidor_modbus(signals, ip="0.0.0.0", port=502):
    """
    Crea y arranca el servidor Modbus TCP.
    Devuelve el context y la identidad.
    """

    # Holding Registers (HR) con comodín al inicio
    hr = [0]
    hr += float_to_regs(get_val(signals["medidas"]["voltaje_primario_kv"]))
    hr += float_to_regs(get_val(signals["medidas"]["voltaje_secundario_kv"]))
    hr += float_to_regs(get_val(signals["medidas"]["corriente_primario_a"]))
    hr += float_to_regs(get_val(signals["medidas"]["corriente_secundario_a"]))
    hr += float_to_regs(get_val(signals["medidas"]["temperatura_aceite_c"]))
    hr += float_to_regs(get_val(signals["medidas"]["temperatura_devanado_c"]))
    hr += float_to_regs(get_val(signals["medidas"]["presion_aceite_kpa"]))
    hr += float_to_regs(get_val(signals["medidas"]["nivel_aceite_pct"]))
    hr += float_to_regs(get_val(signals["medidas"]["flujo_aceite_lpm"]))
    hr += float_to_regs(get_val(signals["medidas"]["oltc_posicion"]))
    hr += [0] * (100 - len(hr))  # rellenar hasta 100

    # Coils con comodín al inicio
    coils = [0]
    coils += [
        int(get_val(signals["estados"]["ventilador"])),
        int(get_val(signals["estados"]["bomba_aceite"])),
        int(get_val(signals["estados"]["alarma_buchholz"])),
        int(get_val(signals["estados"]["disparo_presion"])),
        int(get_val(signals["estados"]["brk_hv_closed"])),
        int(get_val(signals["estados"]["brk_lv_closed"])),
    ]

    # Discrete Inputs con comodín al inicio
    discrete_inputs = [0]
    discrete_inputs += [
        int(get_val(signals["alarmas"]["sobrevoltaje"])),
        int(get_val(signals["alarmas"]["sobrecorriente"])),
        int(get_val(signals["alarmas"]["sobrecarga"])),
        int(get_val(signals["alarmas"]["cortocircuito"])),
        int(get_val(signals["alarmas"]["alta_temp_aceite"])),
        int(get_val(signals["alarmas"]["muy_alta_temp_aceite"])),
        int(get_val(signals["alarmas"]["nivel_bajo_aceite"])),
        int(get_val(signals["alarmas"]["gas_buchholz"])),
        int(get_val(signals["alarmas"]["disparo_general"])),
    ]

    # Contexto Modbus
    device_context = ModbusDeviceContext(
        di=ModbusSequentialDataBlock(0, discrete_inputs),
        co=ModbusSequentialDataBlock(0, coils),
        hr=ModbusSequentialDataBlock(0, hr),
        ir=ModbusSequentialDataBlock(0, [0] * 50),
    )
    context = ModbusServerContext(device_context, single=True)

    # Identificación del dispositivo
    identity = ModbusDeviceIdentification()
    identity.VendorName = "GemeloDigital"
    identity.ProductCode = "TRF30MVA"
    identity.ProductName = "Digital Twin Transformer"
    identity.ModelName = "TRANSFORMADOR_PPAL"
    identity.MajorMinorRevision = "3.0"

    # Servidor
    async def run():
        print(f"🔌 Servidor Modbus iniciado en {ip}:{port}")
        await StartAsyncTcpServer(context, identity=identity, address=(ip, port))

    asyncio.create_task(run())

    return context, identity