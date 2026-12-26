#!/usr/bin/env python3
"""Sobe o servidor local e abre o Alfred no navegador."""
import functools, http.server, os, sys, threading, webbrowser

HTML = "preview_final.html"
pasta = os.path.dirname(os.path.abspath(__file__))

if not os.path.exists(os.path.join(pasta, HTML)):
    sys.exit(f"Arquivo {HTML} não encontrado em {pasta}")

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=pasta)
for porta in range(8000, 8020):
    try:
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", porta), handler)
        break
    except OSError:
        pass
else:
    sys.exit("Nenhuma porta livre entre 8000 e 8019.")

url = f"http://localhost:{porta}/{HTML}"
print(f"Alfred em {url}  (Ctrl+C encerra)")
threading.Timer(0.5, webbrowser.open, [url]).start()
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServidor encerrado.")
finally:
    httpd.server_close()
