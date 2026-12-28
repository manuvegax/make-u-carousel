"""Offline regression tests. Native rendering is a separate ArtCraft check."""
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from PIL import Image
from studio.atlas.base import d
from studio.atlas.__main__ import SERIES as FIRST
from studio.edicion.__main__ import SERIES
from studio.edicion import cuentas, formatos, mercado, mesa, oficina, tienda, viajes
import gallery
from review import openings
from visibility import clearance, compare_peers, ink_report


def instructions(fn):
    fn()
    return list(d.ops)


class Studies(unittest.TestCase):
    def test_gallery(self):
        records=gallery.studies()
        ids={r["id"] for r in records}
        self.assertEqual(len(records),18)
        self.assertEqual(ids,set(FIRST)|set(SERIES))
        self.assertEqual(len({r["niche"] for r in records}),18)
        for r in records:
            self.assertTrue((gallery.BASE/r["image"]).is_file())
            self.assertIn(r["cross"],ids-{r["id"]})
            self.assertTrue(r["second"] and r["guard"])
        self.assertEqual({r["id"] for r in gallery.find_studies("medir")},{"tienda","cocina"})
        self.assertEqual([r["id"] for r in gallery.find_studies("FOTOGRAFIA vestido")],["moda"])
        self.assertTrue(gallery.catalog())

    def test_twelve_native_studies(self):
        self.assertEqual(len(set(SERIES)),12)
        scripts=set()
        photos=set()
        for name in SERIES:
            mod=import_module("studio.edicion."+name)
            self.assertGreaterEqual(len(mod.PAGES),3)
            with Image.open(gallery.BASE/"edicion"/(name+".jpg")) as strip:
                self.assertEqual(strip.size,(len(mod.PAGES)*362-2,450))
                strip.verify()
            for fn in mod.PAGES:
                commands=instructions(fn)
                self.assertEqual(commands,instructions(fn))
                self.assertEqual(commands[0]["command"],"file.new")
                p=commands[0]["params"]
                self.assertEqual((p["width"],p["height"]),(1080,1350))
                words=[]
                mask=False
                for step in commands:
                    cmd,q=step["command"],step["params"]
                    if cmd=="layer.new":
                        mask=False
                    if cmd=="layer.clippingMask.toggle":
                        mask=True
                    if cmd=="file.place":
                        photos.add(name)
                        self.assertTrue(Path(q["path"]).is_file())
                        self.assertFalse(q["link"])
                    if cmd=="text.create":
                        self.assertFalse(mask,(name,q))
                        words.append(q["text"])
                    self.assertNotEqual(cmd,"object.cropImage")
                self.assertTrue(words)
                self.assertNotIn(tuple(words),scripts)
                scripts.add(tuple(words))
        self.assertEqual(len(scripts),42)
        self.assertEqual(photos,{"moda","gusto","viajes","firma","barrio"})

    def test_sources_and_continuity(self):
        folder=Path(mesa.__file__).parent/"archivo"
        self.assertEqual(len(mesa.SIZES),8)
        for key,size in mesa.SIZES.items():
            with Image.open(folder/f"met{key}.jpg") as image:
                self.assertEqual(image.size,size)
                image.verify()
        for before,after in zip(viajes.CROPS,viajes.CROPS[1:]):
            self.assertEqual(before[0]+before[2],after[0])
            self.assertEqual(before[1:],after[1:])
        for x,y,w,h in viajes.CROPS:
            self.assertEqual(w*1350,h*1080)
            self.assertLessEqual(x+w,mesa.SIZES["438100"][0])
            self.assertLessEqual(y+h,mesa.SIZES["438100"][1])
        with self.assertRaises(ValueError):
            mesa.photo("438100",(-1,0,5,5),0,0,500)

    def test_scenarios_change_one_condition(self):
        self.assertEqual(oficina.classify(oficina.ORDERS),{"A-16":"único","A-17":"único"})
        rows=oficina.ORDERS+[("A-17","Joel","Norte")]
        self.assertEqual(oficina.classify(rows)["A-17"],"revisar")
        self.assertEqual(cuentas.share(12),(20,0))
        self.assertEqual(cuentas.share(4),(60,0))
        self.assertEqual((cuentas.TOTAL-80)/4,40)
        self.assertEqual([n*100//d for n,d in mercado.DATA],[80,80])
        self.assertEqual([100//d for _,d in mercado.DATA],[10,1])
        self.assertLess(tienda.DIAMETER,tienda.SLOT)
        self.assertLess(tienda.SLOT,tienda.SPAN)
        self.assertLess(tienda.SPAN,tienda.DEPTH)

    def test_format_and_type_variants(self):
        self.assertEqual([size for _,size,_ in formatos.CASES],
                         [(1080,1080),(1080,1350),(1080,1920),(1920,1080),(1080,1350)])
        for fn,size,insets in formatos.CASES:
            commands=instructions(fn)
            p=commands[0]["params"]
            self.assertEqual((p["width"],p["height"]),size)
            self.assertIsNone(clearance(None,size,insets))
            if fn!=formatos.specimen:
                labels=[c["params"]["text"] for c in commands if c["command"]=="text.create"]
                self.assertIn(formatos.TITLE," ".join(labels))
                self.assertIn("Anna Atkins",labels)
                self.assertTrue(any("The Met" in value for value in labels))
        runs=[]
        for op in instructions(formatos.specimen):
            p=op["params"]
            if op["command"]=="text.create":
                active=p["text"]==formatos.TITLE
                if active:
                    self.assertEqual(p["size"],142)
                    runs.append([0,None])
            elif op["command"]=="text.setStyle" and active:
                runs[-1][0]=p["tracking"]
            elif op["command"]=="text.setRangeStyle" and active:
                runs[-1][1]=p["style"]
                self.assertEqual((p["start"],p["end"]),(9,13))
        self.assertEqual(runs,[[0,None],[-25,None],[-25,"Bold"],[0,"Bold"]])
        self.assertEqual(formatos.span("Más azul","azul"),(5,9))
        with self.assertRaises(ValueError):
            formatos.span("azul azul","azul")


class Audit(unittest.TestCase):
    def test_ink_excludes_antialiasing_and_empty_interiors(self):
        before=Image.new("RGB",(100,100),"white")
        after=before.copy()
        self.assertIsNone(ink_report(before,after)["minimum"])
        after.putpixel((15,15),(0,0,0))
        self.assertEqual(ink_report(before,after)["interior"],0)
        after.paste("black",(10,10,30,30))
        d=ink_report(before,after)
        self.assertEqual((d["pixels"],d["edge"],d["interior"],d["minimum"],d["below"]),
                         (400,10,324,21,0))
        after.paste("#cccccc",(10,10,30,30))
        d=ink_report(before,after)
        self.assertEqual(d["below"],d["interior"])
        after.paste("#cccccc",(0,0,30,30))
        self.assertEqual(ink_report(before,after)["edge"],0)

    def test_story_clearance(self):
        size=(1080,1920)
        bounds=(124,1117,957,1251)
        self.assertEqual(clearance(bounds,size,(88,276,88,390)),35)
        self.assertEqual(clearance(bounds,size,(88,276,88,720)),-51)
        for inset in [(-1,0,1,0),(540,0,540,0),(0,1920,0,1)]:
            with self.assertRaises(ValueError):
                clearance(bounds,size,inset)

    def test_occluded_label(self):
        rows=[dict(id=1,pixels=10),dict(id=2,pixels=400),dict(id=3,pixels=15)]
        compare_peers(rows,{1:("A-00",100),2:("A-00",400),3:("other",100)})
        self.assertEqual(rows[0]["peerInk"],.1)
        self.assertEqual(rows[1]["peerInk"],1)
        self.assertNotIn("peerInk",rows[2])

    def test_first_and_second_positions(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            a,b=root/"a",root/"b"
            for folder,c1,c2 in [(a,"black","white"),(b,"red","blue")]:
                folder.mkdir()
                Image.new("RGB",(80,100),c1).save(folder/"01.png")
                Image.new("RGB",(80,100),c2).save(folder/"02.png")
            out=root/"out"
            openings([a,b],out)
            with Image.open(out/"portadas.jpg") as p, Image.open(out/"segundas.jpg") as s:
                self.assertEqual(p.size,(644,400))
                self.assertLess(p.getpixel((40,40))[0],10)
                self.assertGreater(s.getpixel((40,40))[0],245)
                self.assertGreater(p.getpixel((400,40))[0],245)
                self.assertGreater(s.getpixel((400,40))[2],245)
            with Image.open(out/"masas.png") as m:
                self.assertEqual(m.size,(644,812))
                self.assertEqual(m.mode,"L")
            with self.assertRaises(FileExistsError):
                openings([a,b],out)
            with self.assertRaises(ValueError):
                openings([a,a],root/"repeat")
            Image.new("RGB",(100,80),"white").save(b/"02.png")
            with self.assertRaises(ValueError):
                openings([a,b],root/"bad")
            self.assertFalse((root/"bad").exists())
