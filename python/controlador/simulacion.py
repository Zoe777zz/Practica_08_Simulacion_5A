import argparse
from pathlib import Path
from modelo import TASAS, generar_uniformes, medir, resumen_exponencial, transformar_exponencial
from vista.resultados import guardar, mostrar

def ejecutar(n, semilla, carpeta):
    u = generar_uniformes(n, semilla)
    muestras = [transformar_exponencial(u, tasa) for tasa in TASAS]
    media, varianza = medir(u)
    resumen = [{"lambda": 0, "n": n, "media_teorica": .5, "media_experimental": media,
                "varianza_teorica": 1/12, "varianza_experimental": varianza,
                "error_media_pct": abs(media-.5)/.5*100,
                "error_varianza_pct": abs(varianza-1/12)/(1/12)*100}]
    resumen += [resumen_exponencial(x, t) for x,t in zip(muestras,TASAS)]
    guardar(carpeta, u, muestras, resumen)
    mostrar(n, semilla, u, muestras, resumen)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=10000)
    parser.add_argument('--semilla', type=int, default=2026)
    parser.add_argument('--salida', type=Path, default=Path('resultados/python'))
    args = parser.parse_args()
    ejecutar(args.n, args.semilla, args.salida)
