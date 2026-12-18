# Junta jogo.html + bibliotecas num index.html só (funciona sem CDN).
import pathlib, sys
d = pathlib.Path(__file__).parent
libs = "".join(f"<script>\n{(d/n).read_text()}\n</script>\n" for n in ["peerjs.min.js", "qrcode.js"])
html = (d/"jogo.html").read_text().replace("<!--LIBS-->", libs)
(d.parent/"index.html").write_text(html)
print("ok", len(html))
