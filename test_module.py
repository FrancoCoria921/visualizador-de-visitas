import unittest
import pandas as pd
import matplotlib.pyplot as plt
from time_series_visualizer import *

class TestTimeSeriesVisualizer(unittest.TestCase):
    
    def test_import_data(self):
        # Probar que los datos se importan correctamente
        df = import_data()
        self.assertIsInstance(df, pd.DataFrame)
        self.assertTrue(len(df) > 0)
        self.assertIn('value', df.columns)
        self.assertEqual(df.index.name, 'date')
    
    def test_clean_data(self):
        # Probar que la limpieza de datos funciona correctamente
        df = import_data()
        df_clean = clean_data(df)
        self.assertIsInstance(df_clean, pd.DataFrame)
        self.assertTrue(len(df_clean) > 0)
        # Verificar que los valores extremos están filtrados
        minimo_original = df['value'].min()
        maximo_original = df['value'].max()
        minimo_limpio = df_clean['value'].min()
        maximo_limpio = df_clean['value'].max()
        self.assertTrue(minimo_limpio > minimo_original)
        self.assertTrue(maximo_limpio < maximo_original)
    
    def test_draw_line_plot(self):
        # Probar que el gráfico de línea se genera correctamente
        fig = draw_line_plot()
        self.assertIsInstance(fig, plt.Figure)
    
    def test_draw_bar_plot(self):
        # Probar que el gráfico de barras se genera correctamente
        fig = draw_bar_plot()
        self.assertIsInstance(fig, plt.Figure)
    
    def test_draw_box_plot(self):
        # Probar que los gráficos de caja se generan correctamente
        fig = draw_box_plot()
        self.assertIsInstance(fig, plt.Figure)

if __name__ == "__main__":
    unittest.main()