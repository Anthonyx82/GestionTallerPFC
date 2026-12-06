#!/usr/bin/env python3
"""Simulador de un lector OBD-II ELM327 para probar el cliente SIN coche (Linux/macOS).

Crea un puerto serie virtual y responde como un ELM327 conectado a un Renault Clio:
VIN, 860 RPM, 0 km/h y dos códigos de avería (P0133 y P0420).

Uso:
    python3 tools/fake_elm327.py          # imprime el puerto, p. ej. /dev/pts/3
    python3 tools/run_client_fake.py      # abre client.py usando ese puerto
"""
import os, pty, tty

VIN = "VF1RJA00X68123456"
RESPUESTAS = {
    "ATZ": "ELM327 v1.5", "ATE0": "OK", "ATSP0": "OK",
    "0902": "49 02 " + " ".join(f"{ord(c):02X}" for c in VIN),   # VIN
    "010C": "41 0C 0D 70",                                        # RPM = (0x0D*256+0x70)/4 = 860
    "010D": "41 0D 00",                                           # velocidad 0 km/h
    "03":   "43 01 33 04 20 00 00",                               # DTC: P0133, P0420
}

maestro, esclavo = pty.openpty(); tty.setraw(esclavo)
puerto = os.ttyname(esclavo)
open("/tmp/fake_elm327.port", "w").write(puerto)
print("ELM327 simulado en", puerto, flush=True)
buf = b""
while True:
    buf += os.read(maestro, 64)
    while b"\r" in buf:
        cmd, buf = buf.split(b"\r", 1)
        os.write(maestro, (RESPUESTAS.get(cmd.decode().strip().upper(), "NO DATA") + "\r\n>").encode())
