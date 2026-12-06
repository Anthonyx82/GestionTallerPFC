#!/usr/bin/env python3
"""Abre client.py como si hubiera un ELM327 USB conectado (el de tools/fake_elm327.py)."""
import os, serial.tools.list_ports as lp
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
class Puerto:
    device = open("/tmp/fake_elm327.port").read().strip()
    description = "ELM327 USB (simulado)"
lp.comports = lambda: [Puerto()]
exec(compile(open("client.py").read(), "client.py", "exec"))
