import unittest
from unittest.mock import patch
from studio import design


class StudioTests(unittest.TestCase):
    def test_native_sequences(self):
        for name, length in [('ventanas', 5), ('palabras', 4), ('trayectos', 4)]:
            with self.subTest(name=name):
                pages = []
                def collect(series, number):
                    self.assertEqual(series, name)
                    self.assertEqual(number, len(pages) + 1)
                    commands = [s['command'] for s in design.ops]
                    self.assertEqual(commands.count('file.new'), 1)
                    self.assertIn('text.create', commands)
                    self.assertNotIn('file.place', commands)
                    pages.append([s['params']['text'] for s in design.ops
                                  if s['command'] == 'text.create'])
                with patch.object(design, 'render', collect), patch.object(
                        design, 'photo', side_effect=AssertionError('external asset')):
                    getattr(design, name)()
                self.assertEqual(len(pages), length)
                self.assertEqual(len(set(map(tuple, pages))), length)
