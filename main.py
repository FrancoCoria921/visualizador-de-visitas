import time_series_visualizer
from test_module import *

if __name__ == "__main__":
    # Run tests
    test_import_data()
    test_clean_data()
    test_draw_line_plot()
    test_draw_bar_plot()
    test_draw_box_plot()
    print("All tests passed!")