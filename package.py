from pathlib import Path
from base64 import b64encode
from zipfile import ZipFile, ZIP_DEFLATED
html=Path('Hearth.html').read_text().replace("'valley.webp'","'data:image/webp;base64,"+b64encode(Path('valley.webp').read_bytes()).decode()+"'")
Path("Hearth-Offline.html").write_text(html)
with ZipFile("Hearth-Windows.zip","w",ZIP_DEFLATED) as z:
 z.write("Hearth-Offline.html")
 z.writestr("Play.cmd",'@echo off\r\nstart "" "%~dp0Hearth-Offline.html"\r\n')
 z.write("README-Hearth.md")
