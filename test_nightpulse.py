import unittest
import re
import nightpulse as np


class AnimationTest(unittest.TestCase):
    def test_sizes(self):
        for w,h in [(1,1),(80,24),(140,40),(224,56),(300,70)]:
            s = np.render(1.7,w,h,True)
            self.assertEqual(s.count('▀'),min(w,h*4,224)*max(1,round(min(w,h*4,224)/4)))
            for row,col in re.findall(r'\x1b\[(\d+);(\d+)H',s):
                self.assertTrue(1 <= int(row) <= h and 1 <= int(col) <= w)

    def test_loop(self):
        for i in range(192):
            pixels, palette = np.frame(i/24)
            self.assertEqual(len(pixels),224*112)
            self.assertLess(max(pixels),len(palette))
        self.assertEqual(np.frame(0),np.frame(8))

    def test_no_flash(self):
        self.assertEqual(np.frame(4.21, False)[1], np.colors)
        self.assertNotEqual(np.frame(4.21)[1], np.colors)
