import json
import re
import unittest
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from studio.atlas.__main__ import SERIES
from studio.atlas.base import d, transform
from studio.atlas.cocina import AISLE, BANK, EXTENSION, OVERLAP, view
from studio.atlas import album, luna
from visibility import contribution, read_text

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def objects(page):
    page()
    return list(d.ops)


def content(page):
    return [op["params"]["text"] for op in page if op["command"]=="text.create"]


class AtlasTests(unittest.TestCase):
    def test_studies_and_previews(self):
        for name in SERIES:
            mod = import_module("studio.atlas."+name)
            with self.subTest(name=name):
                pages = [objects(fn) for fn in mod.PAGES]
                self.assertGreaterEqual(len(pages), 2)
                for page in pages:
                    self.assertEqual(page[0]["command"],"file.new")
                    self.assertEqual((page[0]["params"]["width"],page[0]["params"]["height"]),(1080,1350))
                    self.assertTrue(content(page))
                    if name!="album":
                        self.assertNotIn("file.place",[op["command"] for op in page])
                self.assertNotEqual(content(pages[0]),content(pages[1]))
                preview=SKILLS/"make-u-carousel/gallery/atlas"/(name+".jpg")
                with Image.open(preview) as image:
                    self.assertEqual(image.size,(362*len(pages)-2,450))
                    image.verify()

    def test_mask_does_not_swallow_copy(self):
        for fn in album.PAGES:
            inside=False
            for operation in objects(fn):
                if operation["command"]=="layer.new":
                    inside=False
                if operation["command"]=="layer.clippingMask.toggle":
                    inside=True
                if operation["command"]=="file.place":
                    self.assertFalse(operation["params"]["link"])
                    self.assertTrue(Path(operation["params"]["path"]).exists())
                if operation["command"]=="text.create":
                    self.assertFalse(inside,operation)

    def test_kitchen_dimensions(self):
        self.assertEqual(2*EXTENSION-AISLE,20)
        self.assertEqual(OVERLAP,20)
        self.assertEqual(2*BANK+AISLE,210)
        self.assertAlmostEqual(view(150,240,0)[0]-view(60,240,0)[0],90*3.38)

    def test_repeatable_print(self):
        self.assertEqual(objects(luna.cover),objects(luna.cover))

    def test_transforms(self):
        self.assertEqual(transform("M1 2 L3 4Z",1,3,2,-1),"M3.00 1.00 L7.00 -1.00Z")
        with self.assertRaises(ValueError):
            transform("M4 4 h6 v3")

    def test_portable_references(self):
        for name in ("make-u-carousel","carousel-prompt","reverse-post"):
            base=SKILLS/name
            for p in base.rglob("*.md"):
                for link in re.findall(r"\]\(([^)#]+)",p.read_text(encoding="utf8")):
                    if "://" in link:
                        continue
                    target=(p.parent/link).resolve()
                    self.assertTrue(target.is_relative_to(base.resolve()),p)
                    self.assertTrue(target.exists(),(p,link))


class VisibilityTests(unittest.TestCase):
    def test_native_header_and_binary_tail(self):
        sample={"format":"vectorcraft","version":4,"document":{
            "artboards":[{}],"layers":[{"id":1,"kind":{"type":"layer","children":[
            {"id":5,"kind":{"type":"text","runs":[{"text":"¿Qué "},{"text":"pasó?"}]}},
            {"id":6,"kind":{"type":"path"}}]}}]}}
        with TemporaryDirectory() as tmp:
            f=Path(tmp)/"doc.vectorcraft"
            f.write_bytes(json.dumps(sample).encode()+b'\x80\xff')
            self.assertEqual(read_text(f),[(5,"¿Qué pasó?")])
            sample["document"]["artboards"].append({})
            f.write_text(json.dumps(sample),encoding="utf8")
            with self.assertRaises(ValueError):
                read_text(f)

    def test_hidden_and_partially_visible(self):
        a=Image.new("RGBA",(12,18),"black")
        b=a.copy()
        self.assertEqual(contribution(a,b),(0,None))
        b.putpixel((3,7),(0,6,0,255))
        self.assertEqual(contribution(a,b),(1,(3,7,4,8)))
        with self.assertRaises(ValueError):
            contribution(a,Image.new("RGB",(12,17)))
