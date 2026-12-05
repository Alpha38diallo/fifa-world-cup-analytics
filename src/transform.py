import pandas as pd


matches = pd.read_csv("data/raw/matches_1930_2022.csv")
world_cup = pd.read_csv("data/raw/world_cup.csv")

matches["total_goals"] = (
    matches["home_score"] +
    matches["away_score"]
)

matches["Attendance"] = pd.to_numeric(
    matches["Attendance"],
    errors="coerce"
)

matches.to_csv(
    "data/processed/matches_clean.csv",
    index=False
)

world_cup.to_csv(
    "data/processed/world_cup_clean.csv",
    index=False
)

print("Datasets cleaned successfully")