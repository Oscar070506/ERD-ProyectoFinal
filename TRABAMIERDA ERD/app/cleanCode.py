import kagglehub
import pandas as pd
import os

def cleanCode():
    # Descargar dataset
    path = kagglehub.dataset_download(
        "matheusturatti/game-speedrun-records"
    )

    # Cargar CSVs
    df_game = pd.read_csv(os.path.join(path, "game_data_.csv"))
    df_category = pd.read_csv(os.path.join(path, "category_data_.csv"))

    # LIMPIEZA BÁSICA
    df_game = df_game.drop_duplicates()
    df_category = df_category.drop_duplicates()

    df_category = df_category.dropna(subset=["Game_Id", "Category", "Time_0"])
    df_game["Name"] = df_game["Name"].fillna("Unknown")

    df_category["Time_0"] = pd.to_numeric(df_category["Time_0"], errors="coerce")
    df_category = df_category.dropna(subset=["Time_0"])

    df_game["Game_Id"] = df_game["Game_Id"].astype(int)
    df_category["Game_Id"] = df_category["Game_Id"].astype(int)

    # MERGE
    df = df_category.merge(
        df_game[["Game_Id", "Name"]],
        on="Game_Id",
        how="left"
    )

    df = df.dropna(subset=["Name"])

    # Mejor tiempo por categoría
    df_best_per_cat = (
        df.sort_values("Time_0")
          .groupby(["Name", "Category"], as_index=False)
          .first()
    )

    return df_best_per_cat
