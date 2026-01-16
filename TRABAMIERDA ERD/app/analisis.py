def analisis_global(df_best_per_cat):
    times = df_best_per_cat["Time_0"]

    mitjana = times.mean()
    maxim = times.max()
    minim = times.min()
    mediana = times.median()
    desviacio = times.std()

    print("\n=== ESTADÍSTICAS GLOBALES ===\n")
    print(f"• Media: {mitjana:.2f} s")
    print(f"• Máximo: {maxim:.2f} s")
    print(f"• Mínimo: {minim:.2f} s")
    print(f"• Mediana: {mediana:.2f} s")
    print(f"• Desviación estándar: {desviacio:.2f} s")

    return {
        "Media": mitjana,
        "Mediana": mediana,
        "Máximo": maxim,
        "Mínimo": minim,
        "Desv. Estándar": desviacio
    }
