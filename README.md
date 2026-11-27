# Practica 08 - Generacion de variables aleatorias por Transformada Inversa

**Asignatura:** Simulacion | **Ciclo:** 5 | **Lenguajes:** Python y Java | **Sistema:** Ubuntu Linux

Proyecto de la Guia APE Nro. 008 (19 y 20 de noviembre de 2026). Genera 10 000 valores uniformes U(0,1), aplica la transformada inversa de la distribucion exponencial y compara los resultados con sus medias y varianzas teoricas para **lambda = 0.5, 1.0 y 2.0**.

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

## 8. Publicar esta practica en TU GitHub para luego clonarla

Estos comandos se usan **una sola vez en tu computadora**, desde la carpeta del proyecto. Antes, crea en GitHub un repositorio vacio llamado `Practica_08_Transformada_Inversa` **sin README ni .gitignore adicionales**, porque ambos ya estan incluidos:

```bash
cd ~/Documentos/Practica_08_Transformada_Inversa
git init
git add .
git commit -m "Practica 08 - Transformada inversa Python y Java"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/Practica_08_Transformada_Inversa.git
git push -u origin main
```

Sustituye `TU_USUARIO` por tu nombre de usuario en GitHub. Es posible que GitHub solicite autenticacion por navegador, SSH o token; no uses tu contrasena de cuenta como contrasena de Git por HTTPS. Si Git indica `Please tell me who you are`, configura tu nombre y tu correo de Git localmente antes de repetir el `commit`:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

Cuando el repositorio ya este publicado, **el profesor o cualquier colaborador podra usar los comandos de clonacion del apartado 2**.

Para subir cambios posteriores:

```bash
git add .
git commit -m "Actualiza resultados y documentacion"
git push
```

Para obtener cambios en otra computadora, dentro del repositorio clonado:

```bash
git pull
```

## 9. Problemas frecuentes en Ubuntu

- **`No module named matplotlib` o `pandas`:** activa `source .venv/bin/activate` e instala `python -m pip install -r requirements.txt`.
- **`externally-managed-environment`:** crea y usa `.venv`; no instales globalmente.
- **`javac: command not found`:** ejecuta `sudo apt install -y openjdk-17-jdk`.
- **`Could not find or load main class Main`:** desde la raiz, recompila con `javac -encoding UTF-8 -d build java/Main.java java/modelo/*.java java/controlador/*.java java/vista/*.java` y ejecuta `java -cp build Main 10000 2026 resultados/java`.
- **`No such file or directory`:** verifica `pwd`; todos los comandos se ejecutan desde la carpeta principal.
- **`Permission denied` al ejecutar el script:** usa `bash scripts/ejecutar_todo.sh`.
- **`git clone: repository not found`:** reemplaza `TU_USUARIO` y confirma que tu repositorio existe y tienes permiso.

## 10. Procedencia y honestidad academica

Adaptado a los pasos y parametros de la **Guia de Actividades Practico-Experimentales Nro. 008** (UNL, Simulacion, 19 y 20 de noviembre de 2026). Para hacer los resultados reproducibles, esta implementacion incorpora una semilla fija 2026 y un LCG comun, decisiones de implementacion adicionales que no aparecen como parametros obligatorios en la guia. Los valores y figuras se generan ejecutando el codigo, no se inventan.

El informe Word se entrega por separado; esta version reorganiza el codigo y los nombres de archivos sin cambiar los resultados numericos.
