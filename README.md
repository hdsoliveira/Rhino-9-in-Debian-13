# Rhinoceros 3D on Linux

**Rhino 9 and Grasshopper running on Debian 13, in a sandboxed, locally built Wine.**

This is my ongoing journey to make Rhino run well on Linux. I worked on it with
[Claude Code](https://claude.com/claude-code), and we have made significant progress: Rhino
opens, models, saves and exports, and Grasshopper and Python 3 work.

It builds on [Jabern/rhino-linux](https://github.com/Jabern/rhino-linux), which provides the Wine
patches and the installer that make this possible. This repository adds a local Wine build, a
sandbox, fixes for the Sway window manager and an automated test.

> Unofficial project, not affiliated with or endorsed by Robert McNeel & Associates, who do not
> support Rhino on Linux. No Rhino files are included: you need your own installer and a license
> or evaluation.

## Tested setup

| | |
|---|---|
| Rhino | 9.1.26315.13001 (evaluation), with Grasshopper |
| System | Debian GNU/Linux 13 (trixie), x86_64, kernel 6.12 |
| Desktop | SwayFX 0.5.3 (based on Sway 1.11), Wayland with Xwayland |
| Computer | ThinkPad T480, Intel Core i7-8650U, Intel UHD 620, 62 GB of RAM |
| Wine | 11.20 with the rhino-linux patches |

This is the only setup tested. The script also accepts Rhino 7 and 8 installers, but I have not
tried them here.

## What works

Checked by the automated test, run inside Rhino on 29 November 2026:

- modelling, and saving and reopening `.3dm` files
- exporting STL, STEP, DXF and OBJ
- Python 3 scripts
- capturing a shaded view
- creating, saving and reopening a Grasshopper definition

## What does not work, or is untested

- Raytraced mode and GPU rendering do not work on this Intel GPU
- plug-ins that need a USB dongle, or have their own Cloud Zoo license
- other plug-ins, heavy models and Brazilian/international keyboards are untested
- a Rhino or Wine update may break things

The full list is in [docs/PROBLEMAS.md](docs/PROBLEMAS.md) (in Portuguese).

## How it works

1. **Wine is compiled on your machine**, in a Podman container without network access during the
   build, from the official Wine source plus the rhino-linux patches.
2. **Rhino runs in a [bubblewrap](https://github.com/containers/bubblewrap) sandbox.** It sees the
   system read-only, its own private home, and one folder of yours: `~/Rhino`.
3. **One script, `./rhino`, does everything**: checks, build, installation and launch.
4. **On Sway, a small helper** keeps Grasshopper's component search from closing by itself.

## Install

You need about 15 GB of free space.

```bash
sudo apt install git bubblewrap podman cabextract curl libvulkan1 mesa-vulkan-drivers xwayland

git clone --recurse-submodules https://github.com/hdsoliveira/Rhino-9-in-Debian-13.git
cd Rhino-9-in-Debian-13

./rhino diagnostico                           # show what is missing
./rhino compilar                              # build Wine, once; about an hour on the i7-8650U
./rhino preparar                              # create the Windows environment
./rhino instalar ~/Downloads/rhino_9.x.exe    # installer downloaded from rhino3d.com
./rhino abrir                                 # or use the applications menu
```

## Use

The commands and messages are in Portuguese:

| Command | What it does |
|---|---|
| `./rhino diagnostico` | check the system and list what is missing |
| `./rhino abrir [file.3dm]` | open Rhino (one instance at a time) |
| `./rhino aparencia 125` | interface size (100 to 300%) and font smoothing |
| `./rhino encaixar-comando` | dock the command history if it opens as a huge window |
| `./rhino parar` | stop Rhino |
| `./rhino shell` | open a terminal inside the sandbox |

Keep your models in `~/Rhino`; inside Rhino it is `Z:\home\YOUR_USER\Rhino`. Everything else
lives in `~/.local/share/rhino-no-linux`.

When plugged in, `abrir` uses the `performance` power profile while Rhino is open.

**Sway:** copy the rules in [config/sway-rhino.conf](config/sway-rhino.conf) to
`~/.config/sway/config`. The main window is tiled; dialogs and panels float.

## Security

The sandbox limits which files Rhino can reach, but it is not complete isolation:

- the network stays open, for licensing and downloads
- through Xwayland, a program can observe other X11 windows (not native Wayland ones)
- setup downloads components from WineHQ, Microsoft and GitHub, listed in
  [docs/PROBLEMAS.md](docs/PROBLEMAS.md)

Before reporting a problem, remove personal data and license details from logs and screenshots.

## Test

With Rhino closed:

```bash
./tests/testar.sh
```

It opens Rhino, runs the checks listed above, writes the results to `~/Rhino/teste` and closes.

## Credits

- [Jabern/rhino-linux](https://github.com/Jabern/rhino-linux), by Giang Nguyen: patches and
  installer (scripts MIT, Wine patches LGPL 2.1 or later)
- [Wine](https://www.winehq.org) and [DXVK](https://github.com/doitsujin/dxvk)
- The Rhino on Linux threads in the [McNeel forum](https://discourse.mcneel.com/t/rhino-on-linux/8820)
- Developed with [Claude Code](https://claude.com/claude-code)

Rhinoceros, Rhino and Grasshopper are trademarks of Robert McNeel & Associates.
