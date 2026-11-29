#!/usr/bin/env bash
# Abre o Rhino, roda tests/teste_rhino.py em ~/Rhino/teste e mostra o resultado.
# Feche o Rhino antes.
set -euo pipefail
KIT="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/.." && pwd)"
set -- help
# shellcheck source=../rhino
source "$KIT/rhino" >/dev/null

! rhino_rodando || erro "feche o Rhino antes"
destino="$PROJETOS/teste"
mkdir -p "$destino"
rm -f "$destino"/resultado.txt "$destino"/caixa.* "$destino"/teste.gh "$destino"/vista.png
cp "$KIT/tests/teste_rhino.py" "$destino/"
encerrar_sobras

# O Rhino lê a própria linha de comando, e o Wine reescreve as aspas ao repassar
# argumentos. Um .bat entrega o /runscript intacto; o restante do lançador é mantido.
windows="Z:${HOME//\//\\}\\Rhino\\teste"
printf '"C:\\Program Files\\Rhino %s\\System\\Rhino.exe" /nosplash /runscript="_-RunPythonScript %s\\teste_rhino.py _Enter"\r\n' \
    "$VERSAO" "$windows" > "$destino/abrir.bat"
cat > "$destino/wine-teste" <<EOF
#!/bin/sh
wine="\$HOME/.local/share/wine-rhino/bin/wine"
case "\$1" in
    *Rhino.exe) exec "\$wine" cmd /c '$windows\\abrir.bat' ;;
    *) exec "\$wine" "\$@" ;;
esac
EOF
chmod +x "$destino/wine-teste"

timeout 300 bash -c 'set -- help; source "$0" >/dev/null
    isolado --setenv WINE "$HOME/Rhino/teste/wine-teste" -- "$HOME/.local/bin/rhino-linux" --version "$VERSAO"' \
    "$KIT/rhino" > "$destino/rhino.log" 2>&1 || echo "aviso: o Rhino não fechou sozinho (código $?)"

cat "$destino/resultado.txt" 2>/dev/null || erro "o teste não gerou resultado; veja $destino/rhino.log"
# o Rhino grava com fim de linha do Windows
! grep -q '^FALHOU' "$destino/resultado.txt" && tr -d '\r' < "$destino/resultado.txt" | grep -qx FIM
