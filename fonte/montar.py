# Junta jogo.html + bibliotecas num index.html só (funciona sem CDN).
# Também carimba a versão (1.N, N = número da publicação no git) e a data (horário de Brasília).
import pathlib, subprocess, datetime, sys
d = pathlib.Path(__file__).parent
libs = "".join(f"<script>\n{(d/n).read_text()}\n</script>\n" for n in ["peerjs.min.js", "qrcode.js"])
try:
    n = int(subprocess.run(["git", "-C", str(d.parent), "rev-list", "--count", "HEAD"], capture_output=True, text=True).stdout.strip()) + 1
except ValueError:
    n = 0
hoje = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime("%d/%m/%Y")
html = (d/"jogo.html").read_text().replace("<!--LIBS-->", libs).replace("__VERSAO__", f"1.{n}").replace("__DATA__", hoje)
(d.parent/"index.html").write_text(html)
print("ok", len(html), f"versão 1.{n}", hoje)
