#! python 3
"""Teste de fumaça, executado dentro do Rhino por tests/testar.sh."""
import os
import sys

import clr
import Rhino
import System
import rhinoscriptsyntax as rs

BASE = "Z:\\home\\%s\\Rhino\\teste" % os.environ["USERNAME"]
out = open(os.path.join(BASE, "resultado.txt"), "w", encoding="utf-8")


def teste(nome, fn):
    try:
        out.write("OK      %s: %s\n" % (nome, fn()))
    except Exception as e:
        out.write("FALHOU  %s: %r\n" % (nome, e))
    out.flush()


doc = Rhino.RhinoDoc.ActiveDoc


def arquivo(nome):
    return os.path.join(BASE, nome)


def caixa():
    cantos = [(0, 0), (30, 0), (30, 20), (0, 20)]
    box = rs.AddBox([Rhino.Geometry.Point3d(x, y, z) for z in (0, 15) for x, y in cantos])
    assert box, "a caixa nao foi criada"
    return "volume %.0f" % rs.SurfaceVolume(box)[0]


def salvar():
    path = arquivo("caixa.3dm")
    assert doc.WriteFile(path, Rhino.FileIO.FileWriteOptions()), "a gravacao falhou"
    return "%d objeto(s) relidos" % Rhino.FileIO.File3dm.Read(path).Objects.Count


def exportar(extensao):
    def run():
        path = arquivo("caixa." + extensao)
        rs.UnselectAllObjects()
        rs.SelectObjects(rs.AllObjects())
        # a versao "_-" do comando aceita as opcoes padrao sem abrir janelas
        rs.Command('_-Export "%s" _Enter _Enter' % path, False)
        assert os.path.exists(path), "o arquivo nao foi criado"
        return "%d bytes" % os.path.getsize(path)
    return run


def vista():
    view = doc.Views.ActiveView
    rs.UnselectAllObjects()
    rs.ZoomExtents()
    view.Redraw()
    view.CaptureToBitmap(System.Drawing.Size(800, 500)).Save(arquivo("vista.png"))
    return view.ActiveViewport.DisplayMode.EnglishName


def grasshopper():
    Rhino.RhinoApp.GetPlugInObject("Grasshopper").LoadEditor()
    clr.AddReference("Grasshopper")
    from Grasshopper.Kernel import GH_Document, GH_DocumentIO
    from Grasshopper.Kernel.Special import GH_NumberSlider
    definicao = GH_Document()
    slider = GH_NumberSlider()
    slider.CreateAttributes()
    definicao.AddObject(slider, False)
    definicao.NewSolution(True)
    path = arquivo("teste.gh")
    assert GH_DocumentIO(definicao).SaveQuiet(path), "a gravacao falhou"
    lido = GH_DocumentIO()
    assert lido.Open(path), "a releitura falhou"
    return "%d componente(s) relidos" % lido.Document.ObjectCount


teste("python", lambda: sys.version.split()[0])
teste("rhino", lambda: Rhino.RhinoApp.Version)
teste("modelar", caixa)
teste("salvar e reler 3dm", salvar)
for ext in ("stl", "step", "dxf", "obj"):
    teste("exportar " + ext, exportar(ext))
teste("capturar vista", vista)
teste("grasshopper", grasshopper)
out.write("FIM\n")
out.close()
doc.Modified = False
rs.Exit()
