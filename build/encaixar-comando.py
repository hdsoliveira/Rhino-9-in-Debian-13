#!/usr/bin/env python3
"""Volta a encaixar no topo o histórico de comandos salvo como janela solta."""
import re
import shutil
import sys

path = sys.argv[1]
text = open(path, encoding='utf-8-sig').read()
raw = open(path, 'rb').read()
bar = re.search(r'<dock_bar [^>]*text="Command History"[^>]*>\s*<placement [^>]*/>', text)
if not bar:
    sys.exit('não encontrei o painel Command History')
old = bar.group(0)
new = old.replace('dock_location="Floating"', 'dock_location="Top"')
new = re.sub(r'float_size="[^"]*"', 'float_size="800,200"', new)
if new == old:
    print('o histórico de comandos já está encaixado')
    sys.exit()
shutil.copy2(path, path + '.antes')
encoding = 'utf-8-sig' if raw.startswith(b'\xef\xbb\xbf') else 'utf-8'
with open(path, 'w', encoding=encoding, newline='') as f:
    f.write(open(path + '.antes', encoding='utf-8-sig', newline='').read().replace(
        old.replace('\n', '\r\n') if b'\r\n' in raw else old,
        new.replace('\n', '\r\n') if b'\r\n' in raw else new))
print('histórico de comandos encaixado no topo')
