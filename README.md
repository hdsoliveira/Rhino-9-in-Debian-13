# Rhino 9 no Debian 13

Rhinoceros 9 com Grasshopper no Linux, usando um Wine compilado localmente com os patches de
[Jabern/rhino-linux](https://github.com/Jabern/rhino-linux), em ambiente isolado.

Testado com Rhino 9.1.26315.13001 (avaliação), Debian 13, Sway com Xwayland,
Intel UHD 620 (ThinkPad T480). Não há suporte oficial da McNeel.

## Instalação

Pacotes do sistema: `bubblewrap podman cabextract curl libvulkan1 mesa-vulkan-drivers xwayland`.

```bash
git clone --recurse-submodules <este-repositório> && cd <pasta>
./rhino diagnostico
./rhino compilar                              # uma vez; cerca de uma hora no i7-8650U
./rhino preparar                              # cria o ambiente Windows
./rhino instalar ~/Downloads/rhino_9.x.exe    # instalador baixado de rhino3d.com
./rhino abrir                                 # ou pelo menu de aplicativos
```

É preciso ter uma licença (ou avaliação) do Rhino.

## Uso

| Comando | O que faz |
|---|---|
| `./rhino abrir [arquivo.3dm]` | abre o Rhino (uma única instância) |
| `./rhino aparencia 125` | tamanho da interface (100 a 300 %) e ClearType |
| `./rhino encaixar-comando` | encaixa o histórico de comandos que abre como janela enorme |
| `./rhino parar` | encerra o Rhino |
| `./rhino shell` | terminal dentro do isolamento |

Seus modelos ficam em `~/Rhino` (no Rhino: `Z:\\home\\SEU_USUARIO\\Rhino`); é a única pasta
sua que o Rhino enxerga. Todo o resto fica em `~/.local/share/rhino-no-linux`.

Na tomada, `abrir` ativa o perfil de energia `performance` enquanto o Rhino estiver aberto.

## Sway

Copie as regras de [config/sway-rhino.conf](config/sway-rhino.conf) para `~/.config/sway/config`:
a janela principal fica lado a lado; comandos, painéis e diálogos flutuam.

## Fontes

Para o visual do Windows, copie `segoe*.ttf` e `seguisym.ttf` de uma instalação do Windows
(observe a licença) para `~/.local/share/rhino-no-linux/home/.wine-rhino9/drive_c/windows/Fonts/`.

## Teste

Com o Rhino fechado, `./tests/testar.sh` abre o programa, modela uma caixa, salva e relê o
arquivo, exporta, captura a vista, grava uma definição do Grasshopper e fecha. Os
resultados ficam em `~/Rhino/teste`.

Problemas conhecidos: [docs/PROBLEMAS.md](docs/PROBLEMAS.md).
