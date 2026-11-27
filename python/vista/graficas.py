"""Genera todas las figuras solicitadas desde los CSV de Python."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ORIGEN = Path("resultados/python")
SALIDA = Path("resultados/graficas")
SALIDA.mkdir(parents=True, exist_ok=True)


def cargar(tasa):
    etiqueta = str(tasa).replace(".", "_")
    return pd.read_csv(ORIGEN / "muestras.csv")[f"x_lambda_{etiqueta}"].to_numpy()


uniformes = pd.read_csv(ORIGEN / "muestras.csv")["u"].to_numpy()
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.hist(uniformes, bins=20, density=True, color="#75A6C7", edgecolor="white", label="Densidad observada")
ax.axhline(1.0, color="#C74C4C", linewidth=2, label="Densidad teorica = 1")
ax.set(xlabel="Valor de U", ylabel="Densidad", title="Distribucion uniforme U(0,1)")
ax.set_xlim(0, 1)
ax.legend()
fig.tight_layout()
fig.savefig(SALIDA / "01_uniforme.png", dpi=170)
plt.close(fig)

x = cargar(0.5)
xs = np.linspace(0, max(x) * 1.02, 500)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.hist(x, bins=50, density=True, color="#75A6C7", edgecolor="white", alpha=.88, label="Histograma empirico")
ax.plot(xs, 0.5 * np.exp(-0.5 * xs), color="#C74C4C", linewidth=2.2, label="Densidad teorica lambda=0.5")
ax.set(xlabel="Tiempo simulado X", ylabel="Densidad", title="Exponencial: datos simulados vs. teoria")
ax.legend()
fig.tight_layout()
fig.savefig(SALIDA / "02_exponencial_comparacion.png", dpi=170)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7.2, 4.2))
colores = ["#387CA3", "#D49A43", "#739B76"]
for tasa, color in zip((0.5, 1.0, 2.0), colores):
    valores = cargar(tasa)
    ax.hist(valores, bins=65, density=True, histtype="step", linewidth=1.6,
            color=color, label=f"Empirica lambda={tasa}")
    ts = np.linspace(0, max(valores), 400)
    ax.plot(ts, tasa*np.exp(-tasa*ts), color=color, linestyle="--", linewidth=1.2)
ax.set(xlim=(0, 10), xlabel="Tiempo simulado X", ylabel="Densidad", title="Efecto del parametro lambda")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(SALIDA / "03_tres_lambdas.png", dpi=170)
plt.close(fig)

res = pd.read_csv(ORIGEN / "estadisticas.csv").query("`lambda` > 0")
pos = np.arange(len(res))
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.bar(pos-.18, res["media_teorica"], width=.36, label="Media teorica", color="#387CA3")
ax.bar(pos+.18, res["media_experimental"], width=.36, label="Media experimental", color="#D49A43")
ax.set_xticks(pos, [str(t) for t in res["lambda"]])
ax.set(xlabel="Lambda", ylabel="Media", title="Comparacion de medias")
ax.legend()
fig.tight_layout()
fig.savefig(SALIDA / "04_medias.png", dpi=170)
plt.close(fig)
print(f"Se generaron 4 graficas en {SALIDA}")
