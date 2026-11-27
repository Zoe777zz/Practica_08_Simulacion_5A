import csv

COLUMNAS = ['indice','u','x_lambda_0_5','x_lambda_1_0','x_lambda_2_0']

def guardar(carpeta, u, muestras, resumen):
    carpeta.mkdir(parents=True, exist_ok=True)
    with (carpeta / 'muestras.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(COLUMNAS)
        for i, fila in enumerate(zip(u, *muestras), 1): w.writerow([i, *fila])
    with (carpeta / 'estadisticas.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(resumen[0])); w.writeheader(); w.writerows(resumen)

def mostrar(n, semilla, u, muestras, resumen):
    print(f'Python | N={n} | semilla={semilla}')
    for r in resumen:
        nombre = 'Uniforme' if r['lambda']==0 else f"lambda={r['lambda']}"
        print(f"{nombre}: media={r['media_experimental']:.6f}, varianza={r['varianza_experimental']:.6f}")
    print('Primeros 10 valores: U, X(0.5), X(1), X(2)')
    for fila in list(zip(u,*muestras))[:10]: print(' '.join(f'{v:.6f}' for v in fila))
