from app.cleanCode import cleanCode
from analisis import analisis_global
import app.graficos as vis

def main():
    df = cleanCode()

    stats = analisis_global(df)

    vis.histograma(df)
    vis.scatter(df)
    vis.boxplot(df)
    vis.barras(stats)
    vis.lineas(stats)

if __name__ == "__main__":
    main()
