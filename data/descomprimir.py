# descomprime todos los ZIP de data/raw/ automáticamente
import zipfile
import os
from pathlib import Path

carpetaRaw = Path("data/raw")

for archivoZip in carpetaRaw.glob("*.zip"):
    print(f"Descomprimiendo {archivoZip.name}...")
    with zipfile.ZipFile(archivoZip, 'r') as zip:
        zip.extractall(carpetaRaw)
    print(f"✓ listo")

print("Todos descomprimidos")