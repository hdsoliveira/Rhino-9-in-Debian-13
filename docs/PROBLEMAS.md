# Problemas para rodar Rhino + Grasshopper no Linux

Levantamento de 29/11/2026, nesta máquina: ThinkPad T480, i7-8650U, 62 GB de RAM,
Intel UHD 620, Debian 13, Sway (Wayland com Xwayland).

Situação: **resolvido por patch** (segundo o projeto base), **confirmado** (visto nesta
máquina), **tratado aqui**, **aberto** ou **a testar**.

| Problema | Situação | Como se trata |
|---|---|---|
| A McNeel não suporta Linux (nem máquina virtual) | aberto | Wine; sem suporte oficial, uma atualização pode quebrar |
| Instalador, .NET, MFC (Rhino 9.1) | confirmado | Wine 11.20 ajustado; Visual C++ via winetricks |
| Grasshopper: fios desenhados como retas | resolvido por patch | patch 08 |
| Editor de scripts e painéis WebView2 em branco | resolvido por patch | patches 03 e 06, ajustes de registro |
| Login da licença pela conta (Cloud Zoo) | resolvido por patch | patches 03 e 06; chave avulsa é a alternativa |
| Plug-ins com licença Cloud Zoo própria (ex.: VisualARQ) | aberto | usar chave avulsa (relato no fórum) |
| Plug-ins com driver Windows (dongle USB) | aberto | sem solução |
| Plug-ins em geral | a testar | testar um a um |
| Modo Raytraced / render por GPU | aberto | na UHD 620, renderizar pela CPU |
| Vistas na UHD 620 | confirmado | usa o driver Intel; desempenho com modelos pesados a testar |
| Sway: diálogos e comandos dividem a tela | tratado aqui | config/sway-rhino.conf |
| Histórico de comandos vira janela enorme | tratado aqui | `./rhino encaixar-comando` (aplicado; continuou encaixado depois de reabrir) |
| Segunda instância quebra com erro do WineDbg | tratado aqui | `abrir` só permite uma e foca a janela |
| Salvar e reler 3dm; exportar STL, STEP, DXF e OBJ | confirmado | `tests/testar.sh` |
| Python 3 e captura de vista sombreada | confirmado | `tests/testar.sh` |
| Grasshopper: criar, salvar e reler definição | confirmado | `tests/testar.sh`; não cobre a tela nem os fios |
| Exportar pela API (`ExportSelected` sem opções) | aberto | travou o teste numa janela de opções; usar `_-Export` |
| Aspas do `/runscript` reescritas ao passar pelo Wine | tratado aqui | o teste entrega a linha de comando por um `.bat` |
| Interface pequena e fontes ásperas | tratado aqui | `./rhino aparencia`; Segoe UI copiada do Windows |
| Aviso `Using GDI for swapchain presentation` no log | a testar | alguma janela desenhada sem GPU |
| Teclado ABNT2 ou internacional | a testar | patch 23 cobre um travamento ligado a localidade |
| Relator de erros que não fecha | aberto | `./rhino parar` |
| Programa Windows acessa os arquivos do usuário | tratado aqui | `./rhino` isola com bubblewrap; só `~/Rhino` fica visível |
| Binários prontos de terceiros | tratado aqui | Wine compilado localmente a partir do código oficial |

## Limites do isolamento

A rede continua aberta (licença e downloads). O acesso ao Xwayland permite a um
programa observar outras janelas X11 (não as janelas nativas do Wayland).

## O que os preparativos baixam

Wine Mono e Gecko (winehq.org), winetricks, Visual C++ (Microsoft), DXVK (GitHub) e a
fonte Arial. O projeto base confere o hash de cada download fixado por ele; o que o
winetricks baixa segue as verificações do próprio winetricks.

## Fontes

- Projeto base: https://github.com/Jabern/rhino-linux (scripts MIT, patches LGPL)
- https://discourse.mcneel.com/t/rhino-on-linux-technicalities/203861
- https://discourse.mcneel.com/t/rhino-on-linux/8820
