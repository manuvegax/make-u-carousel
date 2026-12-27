import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills"/"make-u-carousel"/"scripts"))
import review,artcraft

class Checks(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir=Path(tmp.name)
        self.a=self.dir/"a.png"
        self.b=self.dir/"b.png"
        self.out=self.dir/"out.png"
        Image.new("RGB",(40,50),"white").save(self.a)
        Image.new("RGB",(40,50),"black").save(self.b)
    def test_contrast(self):
        self.assertEqual(review.ratio(review.rgb("000000"),review.rgb("#ffffff")),21)
    def test_local(self):
        self.assertEqual(review.local([self.a,self.b,self.a]),0)
        self.assertEqual(review.local([self.a,self.a,self.a]),1)
        with self.assertRaises(ValueError): review.local([self.a,self.b,self.b])
    def test_sheet(self):
        review.sheet([self.a,self.b],self.out)
        artcraft.check_size(self.out,(720,450))
        with self.assertRaises(FileExistsError): review.sheet([self.a],self.out)
    def test_duplicate(self):
        with self.assertRaises(ValueError): review.sheet([self.a,self.a],self.out)
    def test_mixed(self):
        Image.new("RGB",(80,50),"red").save(self.b)
        with self.assertRaises(ValueError): review.sheet([self.a,self.b],self.out)
    def test_size(self):
        with self.assertRaises(ValueError): artcraft.check_size(self.a,(50,40))
    def test_alpha(self):
        Image.new("RGBA",(40,50),(0,0,0,0)).save(self.b)
        with self.assertRaises(ValueError): review.read(self.b)
