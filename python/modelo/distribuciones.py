"""Modelo matematico y generador determinista para la practica 08."""

from math import log1p
from statistics import fmean, pvariance

MODULO = 2**32
MULTIPLICADOR = 1664525
INCREMENTO = 1013904223
TASAS = (0.5, 1.0, 2.0)


def generar_uniformes(n: int, semilla: int) -> list[float]:
    """Genera valores estrictamente entre cero y uno usando un LCG de 32 bits."""
    if n <= 0:
        raise ValueError("N debe ser mayor que cero")
    estado = semilla % MODULO
    valores = []
    for _ in range(n):
        estado = (MULTIPLICADOR * estado + INCREMENTO) % MODULO
        valores.append((estado + 0.5) / MODULO)
    return valores


def transformar_exponencial(uniformes: list[float], tasa: float) -> list[float]:
    """Aplica F inversa: X=-ln(1-U)/lambda (ln1p mejora estabilidad)."""
    if tasa <= 0:
        raise ValueError("lambda debe ser mayor que cero")
    if any(not 0 < u < 1 for u in uniformes):
        raise ValueError("Todos los U deben estar dentro de (0, 1)")
    return [-log1p(-u) / tasa for u in uniformes]


def medir(valores: list[float]) -> tuple[float, float]:
    """Media y varianza poblacional de los N valores (divisor N)."""
    if not valores:
        raise ValueError("La muestra no puede estar vacia")
    return fmean(valores), pvariance(valores)


def resumen_exponencial(valores: list[float], tasa: float) -> dict:
    media, varianza = medir(valores)
    media_teorica = 1.0 / tasa
    varianza_teorica = 1.0 / (tasa * tasa)
    return {
        "lambda": tasa,
        "n": len(valores),
        "media_teorica": media_teorica,
        "media_experimental": media,
        "varianza_teorica": varianza_teorica,
        "varianza_experimental": varianza,
        "error_media_pct": abs(media - media_teorica) / media_teorica * 100,
        "error_varianza_pct": abs(varianza - varianza_teorica) / varianza_teorica * 100,
    }
