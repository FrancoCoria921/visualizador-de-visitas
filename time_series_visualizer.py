import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Importar datos (Asegúrate de parsear las fechas. Considera establecer la columna de índice como 'date'.)
def import_data():
    df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')
    return df

# Limpiar datos
def clean_data(df):
    # Calcular los cuantiles del 2.5% y 97.5%
    limite_inferior = df['value'].quantile(0.025)
    limite_superior = df['value'].quantile(0.975)
    
    # Filtrar los días que están en el 2.5% superior e inferior del conjunto de datos
    df_clean = df[(df['value'] >= limite_inferior) & (df['value'] <= limite_superior)]
    return df_clean

# Dibujar gráfico de línea
def draw_line_plot():
    # Importar y limpiar datos
    df = import_data()
    df_clean = clean_data(df)
    
    # Crear figura y gráfico
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_clean.index, df_clean['value'], color='red', linewidth=1)
    
    # Establecer título y etiquetas
    ax.set_title('Vistas Diarias del Foro freeCodeCamp 5/2016-12/2019')
    ax.set_xlabel('Fecha')
    ax.set_ylabel('Vistas de Página')
    
    # Guardar imagen y retornar fig (no modificar esta parte)
    fig.savefig('line_plot.png')
    return fig

# Dibujar gráfico de barras
def draw_bar_plot():
    # Importar y limpiar datos
    df = import_data()
    df_clean = clean_data(df)
    
    # Copiar y modificar datos para el gráfico de barras mensual
    df_bar = df_clean.copy()
    
    # Extraer año y mes del índice
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()
    
    # Agrupar por año y mes, calcular el promedio
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Definir el orden de los meses
    orden_meses = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    df_bar = df_bar[orden_meses]
    
    # Graficar
    fig = df_bar.plot(kind='bar', figsize=(10, 8)).figure
    plt.xlabel('Años')
    plt.ylabel('Vistas Promedio de Página')
    plt.legend(title='Meses')
    
    # Guardar imagen y retornar fig (no modificar esta parte)
    fig.savefig('bar_plot.png')
    return fig

# Dibujar gráficos de caja (por año y por mes)
def draw_box_plot():
    # Importar y limpiar datos
    df = import_data()
    df_clean = clean_data(df)

    # Preparar datos para gráficos de caja
    df_box = df_clean.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box['date']]
    df_box['month'] = [d.strftime('%b') for d in df_box['date']]

    # Establecer el orden de los meses
    orden_meses = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    # Crear figura con dos subgráficos
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
    
    # Gráfico de caja por año (Tendencia)
    sns.boxplot(x='year', y='value', data=df_box, ax=ax1)
    ax1.set_title('Gráfico de Caja por Año (Tendencia)')
    ax1.set_xlabel('Año')
    ax1.set_ylabel('Vistas de Página')
    
    # Gráfico de caja por mes (Estacionalidad)
    sns.boxplot(x='month', y='value', data=df_box, order=orden_meses, ax=ax2)
    ax2.set_title('Gráfico de Caja por Mes (Estacionalidad)')
    ax2.set_xlabel('Mes')
    ax2.set_ylabel('Vistas de Página')
    
    # Ajustar layout
    plt.tight_layout()

    # Guardar imagen y retornar fig (no modificar esta parte)
    fig.savefig('box_plot.png')
    return fig

# Probar las funciones
if __name__ == "__main__":
    # Probar importación y limpieza de datos
    df = import_data()
    print("Forma de los datos originales:", df.shape)
    print("Primeras 5 filas:")
    print(df.head())
    
    df_clean = clean_data(df)
    print("\nForma de los datos limpios:", df_clean.shape)
    print("Primeras 5 filas de datos limpios:")
    print(df_clean.head())
    
    # Generar gráficos
    print("\nGenerando gráfico de línea...")
    line_fig = draw_line_plot()
    print("Gráfico de línea guardado como 'line_plot.png'")
    
    print("\nGenerando gráfico de barras...")
    bar_fig = draw_bar_plot()
    print("Gráfico de barras guardado como 'bar_plot.png'")
    
    print("\nGenerando gráficos de caja...")
    box_fig = draw_box_plot()
    print("Gráficos de caja guardados como 'box_plot.png'")