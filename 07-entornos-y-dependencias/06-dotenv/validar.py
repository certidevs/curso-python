import os
import sys

obligatorias = ["DATABASE_URL", "LOG_LEVEL", "DEBUG"]
faltan = [nombre for nombre in obligatorias if nombre not in os.environ]

if faltan:
    print(f"Faltan variables: {', '.join(faltan)}")
    sys.exit(1)

print("Configuración completa")
