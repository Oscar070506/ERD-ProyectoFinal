import matplotlib.pyplot as plt
import seaborn as sns

def histograma(df):
    sns.set(style="whitegrid")
    plt.hist(df["Time_0"], bins=150, color="steelblue", edgecolor="black")
    plt.xlim(0, 50000)
    plt.title("Histograma de tiempos (eje X reducido)")
    plt.xlabel("Tiempo (segundos)")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig("histograma.png")
    plt.close()

def scatter(df):
    plt.figure(figsize=(12, 6))
    plt.scatter(df["Game_Id"], df["Time_0"], alpha=0.6, color="darkgreen")
    plt.title("Dispersión: Tiempo vs ID de Juego")
    plt.xlabel("ID del juego")
    plt.ylabel("Tiempo (segundos)")
    plt.tight_layout()
    plt.savefig("scatter.png")
    plt.close()

def boxplot(df):
    top_games = df["Name"].unique()[:10]
    df_subset = df[df["Name"].isin(top_games)]

    plt.figure(figsize=(14, 7))
    sns.boxplot(data=df_subset, x="Name", y="Time_0", palette="Set2")
    plt.title("Boxplot de tiempos por juego (10 juegos seleccionados)")
    plt.xlabel("Juego")
    plt.ylabel("Tiempo (segundos)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("boxplot.png")
    plt.close()

def barras(stats):
    colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B3", "#CCB974"]
    plt.figure(figsize=(10, 6))
    bars = plt.bar(stats.keys(), stats.values(), color=colors)

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 5000, f"{yval:.0f}",
                 ha="center", va="bottom", fontsize=12)

    plt.title("Resumen visual de estadísticas de speedrun")
    plt.xlabel("Medida")
    plt.ylabel("Tiempo (segundos)")
    plt.tight_layout()
    plt.savefig("barras.png")
    plt.close()

def lineas(stats):
    labels = list(stats.keys())
    values = list(stats.values())

    plt.figure(figsize=(10, 6))
    plt.plot(labels, values, marker="o", linestyle="-", color="#4C72B0", linewidth=2)

    for i, val in enumerate(values):
        plt.text(i, val + 5000, f"{val:.0f}", ha="center", va="bottom", fontsize=12)

    plt.title("Tendencia de estadísticas de speedrun")
    plt.xlabel("Medida")
    plt.ylabel("Tiempo (segundos)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("lineas.png")
    plt.close()
