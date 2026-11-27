# Practica 08 - Generacion de variables aleatorias por Transformada Inversa

Genera 10 000 valores uniformes U(0,1), aplica la transformada inversa de la distribucion exponencial y compara los resultados con sus medias y varianzas teoricas para **lambda = 0.5, 1.0 y 2.0**.

Se utiliza el mismo generador LCG de 32 bits y la **semilla 2026** en Python y Java, lo que permite comprobar que ambos lenguajes produzcan la misma secuencia y resultados practicamente iguales. Las figuras se generan con Python; ambas implementaciones producen CSV.

## 1. Requisitos del sistema Ubuntu

- Ubuntu 22.04, 24.04 o posterior (o derivado equivalente).
- Git.
- Python 3.10 o superior, `python3-venv` y `python3-pip`.
- JDK 17 o superior (`javac` y `java`).
- Bibliotecas de Python registradas en **`requirements.txt`**: NumPy, Pandas y Matplotlib.

Abre una terminal con `Ctrl + Alt + T` e instala los programas:

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip openjdk-17-jdk
```

Comprueba las versiones:

```bash
git --version
python3 --version
java -version
javac -version
```

## 2. Clonar el repositorio desde GitHub (no descargar ni descomprimir ZIP)

**Antes de este paso, publica la carpeta en un repositorio propio de GitHub** (apartado 8). Reemplaza `TU_USUARIO` por tu usuario real; el enlace siguiente es un ejemplo de formato, no un repositorio ya publicado.

```bash
cd ~/Documentos
git clone https://github.com/TU_USUARIO/Practica_08_Transformada_Inversa.git
cd Practica_08_Transformada_Inversa
```

> Si la carpeta `~/Documentos` no existe, crea la carpeta con `mkdir -p ~/Documentos`. Si Git pide credenciales, revisa el acceso al repositorio en tu cuenta.

## 3. Crear el entorno virtual e instalar requirements.txt

Desde la carpeta principal del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Importante:** Ubuntu puede mostrar `externally-managed-environment` si instalas paquetes globalmente. Evita `sudo pip` y usa siempre `.venv` como se indica arriba. La terminal mostrara `(.venv)` mientras el entorno este activo.

## 4. Ejecutar toda la practica (recomendado)

Desde la raiz del repositorio y con el entorno activado:

```bash
bash scripts/ejecutar_todo.sh
```

Este script realiza en orden:

1. Genera 10 000 uniformes y tres muestras exponenciales con **Python**.
2. Compila `java/Main.java java/modelo/*.java java/controlador/*.java java/vista/*.java` en `build/` y ejecuta **Java** con los mismos parametros.
3. Crea cuatro graficas PNG en `resultados/graficas/`.
4. Compara los CSV y genera `resultados/comparacion.txt`.
5. Ejecuta seis pruebas automaticas del modelo con `unittest`.

Si termina con `LISTO`, la practica se ejecuto correctamente.

## 5. Ejecutar los pasos por separado

Desde la carpeta principal y con `.venv` activado:

**5.1. Python**

```bash
python python/main.py --n 10000 --semilla 2026 --salida resultados/python
```

**5.2. Compilar y ejecutar Java**

```bash
mkdir -p build
javac -encoding UTF-8 -d build java/Main.java java/modelo/*.java java/controlador/*.java java/vista/*.java
java -cp build Main 10000 2026 resultados/java
```

**5.3. Generar las graficas**

```bash
python python/vista/graficas.py
```

**5.4. Comparar ambas implementaciones**

```bash
python python/controlador/comparar.py
```

**5.5. Ejecutar pruebas**

```bash
python -m unittest discover -s pruebas -v
```

Para cerrar el entorno virtual una vez finalizada la practica:

```bash
deactivate
```

## 6. Estructura del proyecto

```text
Practica_08_Transformada_Inversa/
├── python/
│   ├── main.py
│   ├── modelo/distribuciones.py
│   ├── controlador/simulacion.py
│   ├── controlador/comparar.py
│   ├── vista/resultados.py
│   └── vista/graficas.py
├── java/
│   ├── Main.java
│   ├── modelo/ (GeneradorLCG, ModeloInversa, Estadisticas)
│   ├── controlador/SimulacionControlador.java
│   └── vista/ResultadosVista.java
├── scripts/ejecutar_todo.sh
├── pruebas/test_modelo.py
├── resultados/
│   ├── python/ (muestras.csv, estadisticas.csv)
│   ├── java/ (muestras.csv, estadisticas.csv)
│   ├── graficas/ (4 PNG)
│   └── comparacion.txt
├── requirements.txt
├── .gitignore
└── README.md
```

MVC: el modelo realiza los calculos, el controlador coordina la ejecucion y la vista presenta resultados y exporta CSV. Las graficas se generan con Python. Cada lenguaje produce solo dos CSV: muestras.csv (10 000 filas, U y tres tasas) y estadisticas.csv (cuatro filas; lambda=0 identifica la uniforme, no una exponencial). Los primeros diez valores se muestran en consola. La comparacion se guarda en TXT.

## 7. Interpretar los resultados

La transformada inversa usada es:

`X = -ln(1-U)/lambda` con `0 < U < 1` y `lambda > 0`.

- **Media teorica exponencial:** `E[X] = 1/lambda`.
- **Varianza teorica exponencial:** `Var(X) = 1/lambda^2`.
- **Media y varianza uniformes:** `0.5` y `1/12`, respectivamente.
- **Error porcentual:** `100 * abs(experimental - teorico) / teorico`.
- **Varianza experimental:** se usa la varianza **poblacional** (division entre N, no N-1).

Los histogramas muestran un comportamiento aproximado a la distribucion teorica; no se espera que las medidas de una muestra finita sean exactamente iguales a las teoricas. Si lambda aumenta, la media y la varianza disminuyen.

**Archivos principales:** `resultados/python/estadisticas.csv`, `resultados/java/estadisticas.csv`, `resultados/comparacion.txt`, `resultados/graficas/*.png`.

