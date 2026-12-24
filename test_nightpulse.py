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
        for i in range(2400):
            pixels, palette = np.frame(i/24)
            self.assertEqual(len(pixels),224*112)
            self.assertLess(max(pixels),len(palette))
        self.assertEqual(np.frame(0),np.frame(100))

    def test_rotation(self):
        self.assertEqual(len(set(base for _,base in np.scenes)),10)
        for i in range(10):
            start = 10*i
            self.assertEqual(np.scene_at(start), (i,0))
            self.assertEqual(np.scene_at(start+9.999)[0], i)
            self.assertNotEqual(np.frame(start)[0],np.frame(start+1)[0])
            self.assertEqual(np.frame(start),np.frame(start+100))

    def test_no_flash(self):
        self.assertEqual(np.frame(4.21, False)[1], np.colors)
        self.assertNotEqual(np.frame(4.21)[1], np.colors)
