import unittest
import os
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

class TestPlots(unittest.TestCase):
    def test_line_plot(self):
        draw_line_plot()
        self.assertTrue(os.path.exists("line_plot.png"))

    def test_bar_plot(self):
        draw_bar_plot()
        self.assertTrue(os.path.exists("bar_plot.png"))

    def test_box_plot(self):
        draw_box_plot()
        self.assertTrue(os.path.exists("box_plot.png"))

if __name__ == "__main__":
    unittest.main()
