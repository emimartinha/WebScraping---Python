import requests
from bs4 import BeautifulSoup
import re

headers = {'User-Agent': 'Mozilla/5.0'}
req = requests.get('https://en.wikipedia.org/wiki/Python_(programming_language)', headers=headers)
soup = BeautifulSoup(req.text, 'html.parser')

title = soup.select("title")[0].getText()
print(title)  # Output: Python (programming language) - Wikipedia

resumen = soup.select("p")[1].getText()
print(resumen)  # Output: Python is an interpreted high-level general-purpose programming language.

# --- Comprobamos si existe el índice (toc) ---
toc_list = soup.select("#toc")
if len(toc_list) > 0:
    toc = toc_list[0]
    for a in toc.select("a"):
        text = a.getText()
        if re.match(r"\d+ ", text):
            print(text)
        elif re.match(r"\d+\.\d+ ", text):
            print("  " + text)
        elif re.match(r"\d+\.\d+\.\d+ ", text):
            print("    " + text)
else:
    print("No se encontró el índice (#toc) en la página.")

# --- InfoBox ---
tr_tags = soup.select(".infobox tr")
for tr in tr_tags:
    th = tr.select("th")
    td = tr.select("td")
    if len(th) > 0 and len(td) > 0:
        key = th[0].getText().strip()
        value = td[0].getText().strip()
        print(f"{key}: {value}")

# --- Imágenes ---
img_tags = soup.select(".infobox img")
for img in img_tags:
    img_url = img.get("src")
    if img_url:
        print("https:" + img_url)
        
#descargar imagen
        img_data = requests.get("https:" + img_url).content
        with open("infobox_image.jpg", "wb") as img_file:
            img_file.write(img_data)
        break  # Descargar solo la primera imagen
    
