import unittest
import matplotlib as mpl
import medical_data_visualizer


class CatPlotTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = medical_data_visualizer.draw_cat_plot()
        self.ax = self.fig.axes[0]

    def test_line_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "variable"
        self.assertEqual(actual, expected, "Expected line plot xlabel to be 'variable'")

        actual = self.ax.get_ylabel()
        expected = "total"
        self.assertEqual(actual, expected, "Expected line plot ylabel to be 'total'")

        actual = [text.get_text() for text in self.ax.get_xticklabels()]
        expected = ["active", "alco", "cholesterol", "gluc", "overweight", "smoke"]
        self.assertEqual(actual, expected, "Expected x-axis tick labels in sorted order.")

    def test_bar_plot_number_of_bars(self):
        actual = len([rect for rect in self.ax.get_children() if isinstance(rect, mpl.patches.Rectangle)])
        expected = 13
        self.assertEqual(actual, expected, "Expected a different number of bars in cat plot.")


class HeatMapTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = medical_data_visualizer.draw_heat_map()
        self.ax = self.fig.axes[0]

    def test_heat_map_labels(self):
        actual = [text.get_text() for text in self.ax.get_xticklabels()]
        expected = [
            "id",
            "age",
            "sex",
            "height",
            "weight",
            "ap_hi",
            "ap_lo",
            "cholesterol",
            "gluc",
            "smoke",
            "alco",
            "active",
            "cardio",
            "overweight",
        ]
        self.assertEqual(actual, expected, "Expected heatmap x-axis labels to match columns.")


if __name__ == "__main__":
    unittest.main()