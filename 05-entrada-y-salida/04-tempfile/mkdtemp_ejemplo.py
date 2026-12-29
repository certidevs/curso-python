import shutil
import tempfile
from pathlib import Path

# Crear un directorio temporal sin gestión automática
temp_dir = tempfile.mkdtemp(prefix="miapp_")
try:
    print(f"Directorio temporal creado en: {temp_dir}")

    # Crear subdirectorios y archivos
    subdir = Path(temp_dir) / "subdir"
    subdir.mkdir()
    (subdir / "datos.txt").write_text("Datos en subdirectorio", encoding="utf-8")

    print(f"Estructura creada: {[p.name for p in Path(temp_dir).iterdir()]}")
    print(f"Contenido del subdirectorio: {[p.name for p in subdir.iterdir()]}")
finally:
    # Debemos eliminar manualmente el directorio y su contenido
    shutil.rmtree(temp_dir)
    print("Directorio temporal eliminado manualmente")
