import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PIL import Image
from studio import editorial as e
import proof


class WorkshopTests(unittest.TestCase):
    def test_studies(self):
        for generator, name in ((e.hotel,"hotel"),(e.station,"anden")):
            pages=[]
            def capture(series,number):
                self.assertEqual(series,name)
                self.assertEqual(number,len(pages)+1)
                commands=[op["command"] for op in e.d.ops]
                self.assertNotIn("file.place",commands)
                self.assertIn("path.create",commands)
                self.assertIn("text.create",commands)
                pages.append(list(e.d.ops))
            with patch.object(e.d,"render",capture):
                generator()
            self.assertEqual(len(pages),4)
            shapes=lambda page:[o for o in page if o["command"]=="path.create"]
            self.assertNotEqual(shapes(pages[0]),shapes(pages[-1]))

    def test_proof_order_and_protection(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            source=root/"01.vectorcraft"
            source.write_bytes(b"unchanged")
            out=root/"sheet.png"
            def fake(cli,src,dest,mute):
                Image.new("RGB",(320,400),"black" if mute else "white").save(dest)
            with patch.object(proof,"export",fake):
                proof.proof("cli",[source],out)
                with self.assertRaises(ValueError):
                    proof.proof("cli",[source],out)
                with Image.open(out) as sheet:
                    self.assertEqual(sheet.getpixel((100,100)),(255,255,255))
                    self.assertEqual(sheet.getpixel((100,500)),(0,0,0))
            self.assertEqual(source.read_bytes(),b"unchanged")
