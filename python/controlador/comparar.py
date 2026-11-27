from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path('resultados')
def main():
    lineas = []
    for archivo in ('muestras.csv', 'estadisticas.csv'):
        a = pd.read_csv(BASE/'python'/archivo)
        b = pd.read_csv(BASE/'java'/archivo)
        assert list(a.columns)==list(b.columns) and a.shape==b.shape, archivo
        for campo in a.columns:
            dif = float(np.max(np.abs(a[campo]-b[campo])))
            assert dif < 1e-9, (archivo,campo,dif)
            lineas.append(f'{archivo} | {campo} | diferencia maxima: {dif:.3e} | OK')
    (BASE/'comparacion.txt').write_text('\n'.join(lineas)+'\n', encoding='utf-8')
    print('Comparacion Python/Java: CORRECTA')
if __name__=='__main__': main()
