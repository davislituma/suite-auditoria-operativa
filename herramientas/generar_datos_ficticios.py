"""Genera datos FICTICIOS de ajustes de inventario para demos de portafolio.

Uso:
    python generar_datos_ficticios.py --filas 5000 --salida data/ejemplo/ajustes_ficticios.csv
Ningún dato corresponde a una empresa real.
"""
import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

PRODUCTOS = [
    ("P0001", "Paracetamol 500 mg x 100", "Analgésicos", 0.12),
    ("P0002", "Ibuprofeno 400 mg x 50", "Analgésicos", 0.18),
    ("P0003", "Amoxicilina 500 mg x 21", "Antibióticos", 0.45),
    ("P0004", "Loratadina 10 mg x 10", "Antialérgicos", 0.30),
    ("P0005", "Omeprazol 20 mg x 28", "Gastrointestinal", 0.25),
    ("P0006", "Vitamina C 1 g x 10", "Vitaminas", 0.40),
    ("P0007", "Suero oral 500 ml", "Hidratación", 1.10),
    ("P0008", "Alcohol antiséptico 250 ml", "Cuidado personal", 1.50),
    ("P0009", "Protector solar FPS50", "Dermocosmética", 12.90),
    ("P0010", "Pañales talla M x 30", "Bebés", 9.75),
]
LABORATORIOS = ["Lab Andino", "Lab Pacífico", "Lab Austral", "Lab Sierra", "Lab Litoral"]
TIPOS = ["Campo", "Ticket"]
MOTIVOS = ["Bonificación proveedor", "Diferencia de conteo", "Producto vencido", "Avería", "Error de recepción"]


def generar(filas, inicio, fin, pdvs, usuarios, semilla):
    rnd = random.Random(semilla)
    dias = (fin - inicio).days
    pdv_list = [f"PDV{n:03d}" for n in range(1, pdvs + 1)]
    usr_list = [f"usuario{n:02d}" for n in range(1, usuarios + 1)]
    sospechoso = rnd.choice(usr_list)  # un usuario con patrón anómalo para probar reglas
    for i in range(1, filas + 1):
        cod, nombre, cat, costo = rnd.choice(PRODUCTOS)
        usuario = sospechoso if rnd.random() < 0.08 else rnd.choice(usr_list)
        cantidad = rnd.randint(1, 12) * (5 if usuario == sospechoso else 1) * rnd.choice([1, -1])
        fecha = inicio + timedelta(days=rnd.randint(0, dias))
        hora = rnd.randint(22, 23) if usuario == sospechoso and rnd.random() < 0.5 else rnd.randint(8, 19)
        yield {
            "id_ajuste": f"AJ{i:06d}",
            "fecha": fecha.isoformat(),
            "hora": f"{hora:02d}:{rnd.randint(0, 59):02d}",
            "pdv": rnd.choice(pdv_list),
            "usuario": usuario,
            "tipo": rnd.choice(TIPOS),
            "motivo": rnd.choice(MOTIVOS),
            "codigo_producto": cod,
            "producto": nombre,
            "categoria": cat,
            "laboratorio": rnd.choice(LABORATORIOS),
            "cantidad": cantidad,
            "costo_unitario": costo,
            "valor": round(cantidad * costo, 2),
            "validado": rnd.random() > (0.45 if usuario == sospechoso else 0.15),
        }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--filas", type=int, default=5000)
    ap.add_argument("--desde", default="2025-01-01")
    ap.add_argument("--hasta", default="2025-12-31")
    ap.add_argument("--pdvs", type=int, default=40)
    ap.add_argument("--usuarios", type=int, default=25)
    ap.add_argument("--semilla", type=int, default=42)
    ap.add_argument("--salida", default="data/ejemplo/ajustes_ficticios.csv")
    a = ap.parse_args()

    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    filas = list(generar(a.filas, date.fromisoformat(a.desde), date.fromisoformat(a.hasta), a.pdvs, a.usuarios, a.semilla))
    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)
    print(f"{len(filas)} filas ficticias guardadas en {salida}")


if __name__ == "__main__":
    main()
