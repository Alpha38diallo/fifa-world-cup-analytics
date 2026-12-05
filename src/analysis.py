import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================================
# CONFIGURATION
# =====================================================

Path("dashboard/assets").mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["font.size"] = 12

# =====================================================
# LOAD DATA
# =====================================================

matches = pd.read_csv("data/processed/matches_clean.csv")
world_cup = pd.read_csv("data/processed/world_cup_clean.csv")
ranking = pd.read_csv("data/raw/fifa_ranking_2026-06-08.csv")

# =====================================================
# DATA CLEANING
# =====================================================

world_cup["Champion"] = (
    world_cup["Champion"]
    .replace({"West Germany": "Germany"})
)

matches["home_team"] = (
    matches["home_team"]
    .replace({"West Germany": "Germany"})
)

matches["away_team"] = (
    matches["away_team"]
    .replace({"West Germany": "Germany"})
)

# =====================================================
# 1. FIFA WORLD CUP TITLES BY NATION
# =====================================================

champions = (
    world_cup["Champion"]
    .value_counts()
    .sort_values()
)

plt.figure(figsize=(12, 7))

ax = champions.plot(
    kind="barh",
    color=sns.color_palette("viridis", len(champions))
)

for i, value in enumerate(champions):
    plt.text(
        value + 0.05,
        i,
        str(value),
        va="center"
    )

plt.title(
    "🏆 FIFA World Cup Titles by Nation (1930-2022)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Titles")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/01_top_champions.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 2. EVOLUTION OF PARTICIPATING TEAMS
# =====================================================

plt.figure(figsize=(12, 6))

plt.plot(
    world_cup["Year"],
    world_cup["Teams"],
    marker="o",
    linewidth=3,
    color="#00E5FF"
)

previous_value = None

for year, teams in zip(
    world_cup["Year"],
    world_cup["Teams"]
):
    if teams != previous_value:
        plt.text(
            year,
            teams + 0.4,
            str(teams),
            ha="center"
        )
    previous_value = teams

plt.grid(alpha=0.3)

plt.title(
    "📈 Evolution of World Cup Participants (1930-2022)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Teams")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/02_teams_evolution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 3. TOTAL GOALS PER WORLD CUP
# =====================================================

goals = (
    matches.groupby("Year")["total_goals"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(14, 6))

sns.barplot(
    data=goals,
    x="Year",
    y="total_goals",
    palette="magma"
)

plt.xticks(rotation=45)

plt.title(
    "⚽ Total Goals Scored per FIFA World Cup",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Goals")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/03_goals_per_worldcup.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 4. ATTENDANCE EVOLUTION
# =====================================================

attendance = world_cup.sort_values("Year")

plt.figure(figsize=(12, 6))

plt.fill_between(
    attendance["Year"],
    attendance["AttendanceAvg"],
    alpha=0.25,
    color="#4CAF50"
)

plt.plot(
    attendance["Year"],
    attendance["AttendanceAvg"],
    linewidth=3,
    color="#00E676"
)

max_idx = attendance["AttendanceAvg"].idxmax()
min_idx = attendance["AttendanceAvg"].idxmin()

plt.annotate(
    f"Max: {attendance.loc[max_idx,'AttendanceAvg']:,.0f}",
    (
        attendance.loc[max_idx, "Year"],
        attendance.loc[max_idx, "AttendanceAvg"]
    )
)

plt.annotate(
    f"Min: {attendance.loc[min_idx,'AttendanceAvg']:,.0f}",
    (
        attendance.loc[min_idx, "Year"],
        attendance.loc[min_idx, "AttendanceAvg"]
    )
)

plt.title(
    "👥 Average Attendance per FIFA World Cup",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Attendance")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/04_attendance_evolution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 5. TOP 10 WORLD CUPS BY ATTENDANCE
# =====================================================

attendance_top = (
    world_cup
    .sort_values("Attendance", ascending=False)
    .head(10)
    .copy()
)

attendance_top["Edition"] = (
    attendance_top["Year"].astype(str)
    + " - "
    + attendance_top["Host"]
)

plt.figure(figsize=(12, 7))

ax = sns.barplot(
    data=attendance_top,
    x="Attendance",
    y="Edition",
    palette="crest"
)

for i, value in enumerate(attendance_top["Attendance"]):
    ax.text(
        value + 50000,
        i,
        f"{value:,.0f}",
        va="center"
    )

plt.title(
    "🏟 Top 10 World Cups by Total Attendance",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Attendance")
plt.ylabel("Edition")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/05_top_attendance_worldcups.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 6. TOP 10 NATIONS BY MATCH WINS
# =====================================================

wins = {}

for _, row in matches.iterrows():

    home = row["home_team"]
    away = row["away_team"]

    hs = row["home_score"]
    aw = row["away_score"]

    if hs > aw:
        wins[home] = wins.get(home, 0) + 1

    elif aw > hs:
        wins[away] = wins.get(away, 0) + 1

wins_df = (
    pd.DataFrame(
        wins.items(),
        columns=["Country", "Wins"]
    )
    .sort_values(
        "Wins",
        ascending=False
    )
    .head(10)
)

plt.figure(figsize=(12, 6))

ax = sns.barplot(
    data=wins_df,
    x="Wins",
    y="Country",
    palette="rocket"
)

for i, value in enumerate(wins_df["Wins"]):
    ax.text(
        value + 0.5,
        i,
        str(value),
        va="center"
    )

plt.title(
    "🥇 Top 10 Nations by Match Wins",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "dashboard/assets/06_top10_wins.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 7. AVERAGE GOALS PER MATCH
# =====================================================

avg_goals = (
    matches.groupby("Year")["total_goals"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=avg_goals,
    x="Year",
    y="total_goals",
    marker="o",
    linewidth=3,
    color="#FF9800"
)

max_row = avg_goals.loc[
    avg_goals["total_goals"].idxmax()
]

min_row = avg_goals.loc[
    avg_goals["total_goals"].idxmin()
]

plt.annotate(
    f"Peak: {max_row['total_goals']:.2f}",
    (
        max_row["Year"],
        max_row["total_goals"]
    )
)

plt.annotate(
    f"Lowest: {min_row['total_goals']:.2f}",
    (
        min_row["Year"],
        min_row["total_goals"]
    )
)

plt.title(
    "🎯 Average Goals per Match by World Cup",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Average Goals")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/07_avg_goals_per_match.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 8. FIFA RANKING 2026
# =====================================================

top20 = (
    ranking
    .sort_values("rank")
    .head(20)
)

plt.figure(figsize=(12, 8))

ax = sns.barplot(
    data=top20,
    x="points",
    y="team",
    palette="coolwarm"
)

for i, value in enumerate(top20["points"]):
    ax.text(
        value + 5,
        i,
        f"{value:.0f}",
        va="center"
    )

plt.title(
    "🌍 FIFA Ranking 2026 - Top 20 Teams",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Points")
plt.ylabel("Team")

plt.tight_layout()

plt.savefig(
    "dashboard/assets/08_fifa_rankings_2026.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\n✅ All 8 premium charts generated successfully!")