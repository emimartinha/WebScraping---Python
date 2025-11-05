import importlib
import sys
import os

FAKE_HTML = """
<html>
  <head>
    <title>Python (programming language) - Wikipedia</title>
  </head>
  <body>
    <p>Python is an interpreted high-level general-purpose programming language.</p>
    <div id="toc">
      <ul>
        <li><a>1 History</a></li>
        <li><a>1.1 Early history</a></li>
      </ul>
    </div>
    <table class="infobox">
      <tr><th>Paradigm</th><td>Multi-paradigm</td></tr>
      <tr><td><img src="//upload.wikimedia.org/fake.jpg"/></td></tr>
    </table>
  </body>
</html>
"""

class FakeResponse:
    def __init__(self, text=None, content=None):
        self.text = text
        self.content = content

    def raise_for_status(self):
        return None

def fake_get(url, headers=None, timeout=None):
    # Si la url apunta a una imagen o al host de imágenes, devolver bytes
    if url.endswith(".jpg") or url.endswith(".png") or "upload.wikimedia.org" in url:
        return FakeResponse(content=b'FAKEIMAGE')
    # Para la petición HTML principal devolver el HTML falso
    return FakeResponse(text=FAKE_HTML)

def test_main_extracts_title_resumen_and_downloads_image(monkeypatch, capsys):
    # Sustituir requests.get antes de importar main (evita acceso real a la red)
    monkeypatch.setattr('requests.get', fake_get)

    # Asegurar import limpio del módulo main para ejecutar su código top-level dentro del test
    if 'main' in sys.modules:
        del sys.modules['main']

    importlib.import_module('main')  # importa y ejecuta el archivo main.py

    captured = capsys.readouterr()
    assert "Python (programming language) - Wikipedia" in captured.out
    assert "Python is an interpreted high-level general-purpose programming language." in captured.out

    # Comprueba que la imagen se creó y tiene el contenido simulado
    assert os.path.exists("infobox_image.jpg")
    with open("infobox_image.jpg", "rb") as f:
        data = f.read()
    assert data == b'FAKEIMAGE'

    # Limpieza
    os.remove("infobox_image.jpg")
    del sys.modules['main']