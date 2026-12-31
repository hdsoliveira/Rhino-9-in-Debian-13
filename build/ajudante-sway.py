#!/usr/bin/env python3
"""Ajusta o Sway às janelinhas do Grasshopper enquanto o Rhino está aberto.

- A caixa de busca de componentes abre no centro da tela e fecha ao perder o foco:
  enquanto ela existir, o foco deixa de seguir o mouse.
- O balão de dica também nasce no centro, por cima da caixa: vai para o lado dela
  ou, sem caixa aberta, para perto do ponteiro.
"""
import json
import os
import re
import signal
import subprocess
import sys

BUSCA = "GH_PopupSearchDialog"
DICA = "Grasshopper Custom Tooltip"
buscas = set()


def swaymsg(*args):
    return subprocess.run(["swaymsg", *args], capture_output=True, text=True).stdout


def foco_do_usuario():
    """Valor de focus_follows_mouse na configuração (o padrão do Sway é "yes")."""
    valor = "yes"
    try:
        with open(os.path.expanduser("~/.config/sway/config"), encoding="utf-8") as f:
            for achado in re.finditer(r"^\s*focus_follows_mouse\s+(\S+)", f.read(), re.M):
                valor = achado.group(1)
    except OSError:
        pass
    return valor


def retangulo(con_id):
    pilha = [json.loads(swaymsg("-t", "get_tree") or "{}")]
    while pilha:
        no = pilha.pop()
        if no.get("id") == con_id:
            return no["rect"]
        pilha += no.get("nodes", []) + no.get("floating_nodes", [])
    return None


def posicionar_dica(janela):
    alvo = "[con_id=%d]" % janela["id"]
    caixa = next(filter(None, map(retangulo, buscas)), None)
    if caixa:
        swaymsg("%s move absolute position %d px %d px"
                % (alvo, caixa["x"] + caixa["width"] + 8, caixa["y"]))
    else:
        r = janela["rect"]
        swaymsg("%s move position cursor, move right %d px, move down %d px"
                % (alvo, r["width"] // 2 + 20, r["height"] // 2 + 20))


def tratar(evento):
    janela = evento.get("container") or {}
    classe = (janela.get("window_properties") or {}).get("class") or ""
    if not classe.startswith("rhino"):
        return
    mudanca, nome = evento.get("change"), janela.get("name")
    if mudanca == "close":
        if janela["id"] in buscas:
            buscas.discard(janela["id"])
            if not buscas:
                swaymsg("focus_follows_mouse", foco_do_usuario())
    elif nome == BUSCA:
        if not buscas:
            swaymsg("focus_follows_mouse", "no")
        buscas.add(janela["id"])
    elif nome == DICA and mudanca == "title":
        posicionar_dica(janela)


def main():
    eventos = subprocess.Popen(["swaymsg", "-r", "-m", "-t", "subscribe", '["window"]'],
                               stdout=subprocess.PIPE, text=True)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    leitor, resto = json.JSONDecoder(), ""
    try:
        for linha in eventos.stdout:
            resto += linha
            try:
                evento, _ = leitor.raw_decode(resto.lstrip())
            except ValueError:
                continue
            resto = ""
            tratar(evento)
    finally:
        eventos.terminate()
        if buscas:
            swaymsg("focus_follows_mouse", foco_do_usuario())


if __name__ == "__main__":
    main()
