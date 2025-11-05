# ProyectoWebScraping

Pequeño proyecto de ejemplo para aprender web scraping con Python (requests + BeautifulSoup).

## Contenido
- main.py: script principal que descarga y parsea la página de Wikipedia.
- (Opcional) src/proyectowebscraping/: mover el código aquí si quieres empaquetarlo.

## Requisitos
- Python >= 3.10
- requests
- beautifulsoup4
- lxml (opcional, más rápido para parseo)

## Instalación
1. Crear y activar un entorno virtual (Windows):
   - python -m venv .venv
   - .venv\Scripts\activate

2. Instalar dependencias:
   - pip install requests beautifulsoup4 lxml

(Opcional) o crear un archivo requirements.txt y ejecutar:
   - pip install -r requirements.txt

## Uso
Desde la raíz del proyecto:
```
python main.py
```

## Notas
- Respeta el archivo robots.txt y las condiciones de uso del sitio que scrapeas.
- Para empaquetar/instalar correctamente mueve el código a la estructura estándar (src/proyectowebscraping/) y configura la entrada de consola en pyproject.toml.

## Licencia
MIT — ver LICENSE (añadir archivo LICENSE si procede).