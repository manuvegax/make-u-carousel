"""MIGA studies, source integrity and local series comparison."""
from copy import deepcopy
from importlib import import_module
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image, ImageOps

from studio.atlas.base import d
from studio.miga import marca
from studio.miga.__main__ import SERIES

import campaign

BASE = Path(__file__).resolve().parents[1] / "skills" / "make-u-carousel" / "gallery" / "miga"
SAMPLE = json.loads((BASE / "serie.json").read_text(encoding="utf8"))


def operations(page, signed):
    original = marca.show_signature
    try:
        marca.show_signature = signed
        page()
        return list(d.ops)
    finally:
        marca.show_signature = original


class Miga(unittest.TestCase):
    def test_series_gallery(self):
        entries = campaign.validate(SAMPLE)
        self.assertEqual(tuple(row["id"] for row in entries), SERIES)
        self.assertEqual(campaign.compare_records(SAMPLE), [])
        self.assertEqual(len(entries), 6)
        for entry in entries:
            with Image.open(BASE / (entry["id"] + ".jpg")) as im:
                self.assertEqual(im.size, (362 * entry["paginas"] - 2, 450))
                im.verify()
        for stem in ("portadas", "portadas-sin-firma"):
            with Image.open(BASE / (stem + ".jpg")) as im:
                self.assertEqual(im.size, (1018, 845))
                im.verify()

    def test_same_native_page_without_final_signature(self):
        scripts = set()
        labels = 0
        photos = set()
        for record in SAMPLE["piezas"]:
            pages = import_module("studio.miga." + record["id"]).PAGES
            self.assertEqual(len(pages), record["paginas"])
            for page in pages:
                signed = operations(page, True)
                blind = operations(page, False)
                self.assertEqual(signed[:len(blind)], blind)
                tail = signed[len(blind):]
                self.assertEqual(tail[1], {"command":"layer.new", "params":{"name":"Firma · MIGA"}})
                self.assertEqual(sum(s["command"] == "path.create" for s in tail), 4)
                self.assertEqual(sum(s["command"] == "layer.new" for s in tail), 1)
                self.assertFalse(any(s["command"] == "text.create" for s in tail))
                self.assertEqual(blind[0]["command"], "file.new")
                dims = blind[0]["params"]
                self.assertEqual((dims["width"], dims["height"]), (1080, 1350))
                words = []
                masked = False
                for step in blind:
                    cmd, args = step["command"], step["params"]
                    if cmd == "layer.new":
                        masked = False
                    elif cmd == "layer.clippingMask.toggle":
                        masked = True
                    elif cmd == "file.place":
                        self.assertFalse(args["link"])
                        photos.add(Path(args["path"]).stem)
                    elif cmd == "text.create":
                        self.assertFalse(masked)
                        self.assertNotIn("MIGA", args["text"].upper())
                        words.append(args["text"])
                self.assertTrue(words)
                scripts.add(tuple(words))
                labels += len(words)
        self.assertEqual(photos, set(marca.SIZES))
        self.assertEqual(len(scripts), 18)
        self.assertEqual(labels, 66)

    def test_embedded_photos_and_crops(self):
        for name, size in marca.SIZES.items():
            with Image.open(Path(marca.__file__).parent / "fotos" / (name + ".jpg")) as image:
                self.assertEqual(image.size, size)
                image.verify()
        for crop in [[-1,0,32,10], [0,0,3851,20], [0,5760,12,10], [0,0,0,200]]:
            with self.assertRaises(ValueError):
                marca.photo("masa", crop, 0, 0, 200)


class Comparison(unittest.TestCase):
    def setUp(self):
        self.data = deepcopy(SAMPLE)
        self.data["piezas"] = self.data["piezas"][:2]
        for row in self.data["piezas"]:
            row["paginas"] = 2
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.normal = self.root / "normal"
        self.blind = self.root / "control"
        self.out = self.root / "out"

    def store(self, root, slug, n, img):
        path = root / slug / f"{n:02}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        img.save(path)

    def fill(self, identical=False):
        top = Image.new("RGB", (80,100), "white")
        top.paste("black", (0, 0, 80, 30))
        left = Image.new("RGB", top.size, "white")
        left.paste("black", (0, 0, 20, 100))
        for key, pages in [("manos", [top,left]), ("higo", [left,ImageOps.invert(top)])]:
            for num, image in enumerate(pages,1):
                plain = image.copy()
                self.store(self.blind, key, num, plain)
                if not identical:
                    plain.paste("red", (42,42,49,47))
                self.store(self.normal, key, num, plain)

    def test_manifest_limits_and_bad_ids(self):
        for field, value in [("id",".."), ("id","C:/bad"), ("id","../bad"),
                             ("id","MANOS"), ("paginas",True), ("paginas",1),
                             ("segunda"," "), ("evidencia",{"fantasma":"a"})]:
            bad = deepcopy(self.data)
            bad["piezas"][1][field] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                campaign.validate(bad)

    def test_repetition_and_missing_link(self):
        a,b = self.data["piezas"]
        for k in campaign.FIELDS[:3]:
            b[k] = "  " + a[k].upper().replace(" ", "   ")
        a["evidencia"] = {"voz":"ejemplo"}
        results = campaign.compare_records(self.data)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[1]["campos"], list(campaign.FIELDS[:3]))
        b["prueba"] = "otra prueba"
        self.assertEqual(len(campaign.compare_records(self.data)), 1)

    def test_position_swap_and_inverse_on_blind_images(self):
        self.fill()
        report = campaign.review(self.data, self.normal, self.out, self.blind)
        self.assertEqual((report["pares_medidos"], report["pares_posibles"]), (4,4))
        self.assertEqual({(tuple(a["paginas"]),a["correlacion"]) for a in report["avisos"]},
                         {((1,2),-1), ((2,1),1)})
        self.assertEqual([d["pixeles"] for d in report["diferencias"]], [35]*4)
        self.assertEqual(len(list(self.out.glob("*.jpg"))), 6)
        self.assertTrue((self.out / "revision.json").is_file())
        with self.assertRaises(FileExistsError):
            campaign.review(self.data, self.normal, self.out)

    def test_check_signature_and_unmeasurable_images(self):
        self.fill(identical=True)
        self.store(self.blind,"higo",2,Image.new("RGB",(80,100),"red"))
        report = campaign.review(self.data, self.normal, self.out, self.blind)
        self.assertEqual(report["pares_medidos"], 2)
        self.assertEqual(sum("capa retirada" in a["revisar"] for a in report["avisos"]), 4)
        self.assertTrue(any("variación de luz" in a["revisar"] for a in report["avisos"]))
        self.assertIsNone(campaign.correlation([5,5],[1,2]))

    def test_size_and_opaque_export(self):
        self.fill()
        self.store(self.blind, "higo", 2, Image.new("RGB", (79,100)))
        with self.assertRaises(ValueError):
            campaign.review(self.data, self.normal, self.out, self.blind)
        self.store(self.normal, "higo", 2, Image.new("RGB", (80,99)))
        with self.assertRaises(ValueError):
            campaign.review(self.data, self.normal, self.out)
        self.store(self.normal, "higo", 2, Image.new("RGBA", (80,100), (0,0,0,0)))
        with self.assertRaises(ValueError):
            campaign.review(self.data, self.normal, self.out)
        self.assertFalse(self.out.exists())

    def test_no_control_required(self):
        with self.assertRaises(ValueError):
            campaign.review(self.data, self.normal, self.out)
        self.fill()
        report = campaign.review(self.data, self.normal, self.out)
        self.assertFalse(report["sin_firma"])
        self.assertEqual(len(list(self.out.glob("*.jpg"))), 3)
        self.assertEqual(report["diferencias"], [])
