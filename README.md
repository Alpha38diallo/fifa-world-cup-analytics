# ⚽ FIFA World Cup Analytics

## 📌 Project Overview

FIFA World Cup Analytics is an end-to-end data analytics project that explores the history of the FIFA World Cup from **1930 to 2022**, integrates **FIFA Rankings 2026**, and uncovers trends through advanced visualizations and data storytelling.

This project demonstrates:

- Data Cleaning & Transformation
- Exploratory Data Analysis (EDA)
- Sports Analytics
- Statistical Aggregation
- Data Visualization
- Python Data Pipeline
- Git & GitHub Best Practices

---

# 📊 Project Preview

## 🏆 FIFA World Cup Titles by Nation

![Top Champions](dashboard/assets/01_top_champions.png)

---

## 🥇 Top 10 Nations by Match Wins

![Top Wins](dashboard/assets/06_top10_wins.png)

---

## ⚽ Total Goals Scored per FIFA World Cup

![Goals per World Cup](dashboard/assets/03_goals_per_worldcup.png)

---

## 🌍 FIFA Ranking 2026 - Top 20 Teams

![FIFA Ranking 2026](dashboard/assets/08_fifa_rankings_2026.png)

---

# 🎯 Project Objectives

This project aims to answer the following questions:

- Which countries have won the most FIFA World Cups?
- How has the tournament evolved over time?
- Which tournaments attracted the highest attendance?
- Which nations accumulated the most victories?
- How has goal scoring changed throughout history?
- Who are the strongest FIFA-ranked teams in 2026?

---

# 📂 Dataset Description

## 1. Historical Matches Dataset

**File**

```text
matches_1930_2022.csv
```

Contains:

- Home Team
- Away Team
- Scores
- Attendance
- Venue
- Match Round
- Match Officials
- Year
- Tournament Host

**Total Matches**

```text
964
```

---

## 2. FIFA World Cup Summary Dataset

**File**

```text
world_cup.csv
```

Contains:

- Year
- Host
- Champion
- Runner-Up
- Attendance
- Number of Teams
- Matches Played
- Top Scorer

---

## 3. FIFA Rankings

Files:

```text
fifa_ranking_2022-10-06.csv
fifa_ranking_2026-06-08.csv
```

Contains:

- Team
- Rank
- Points
- Previous Rank
- Association
- Rated Matches

---

## 4. FIFA World Cup 2026 Schedule

File:

```text
schedule_2026.csv
```

Contains:

- Date
- Match
- Round
- Referee
- Teams

---

# 🛠 Technologies Used

## Language

- Python

## Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn

## Tools

- Git
- GitHub
- VS Code

---

# 📁 Project Structure

```text
fifa-world-cup-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
│   └── assets/
│
├── database/
│   ├── create_tables.py
│   └── load_postgres.py
│
├── src/
│   ├── transform.py
│   └── analysis.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🔄 Data Pipeline

## Data Extraction

Raw data is loaded from:

```text
data/raw/
```

---

## Data Cleaning

Cleaning operations include:

- Missing value handling
- Data type conversion
- Feature engineering
- Historical country normalization

Example:

```text
West Germany → Germany
```

---

## Data Transformation

Processed datasets are stored in:

```text
data/processed/
```

---

## Data Analysis & Visualization

All charts are automatically generated and saved in:

```text
dashboard/assets/
```

---

# 📈 Visualizations

## 1. FIFA World Cup Titles by Nation

Shows the most successful countries in World Cup history.

![Chart 1](dashboard/assets/01_top_champions.png)

---

## 2. Evolution of World Cup Participants

Highlights the expansion of the competition from 1930 to 2022.

![Chart 2](dashboard/assets/02_teams_evolution.png)

---

## 3. Total Goals Scored per FIFA World Cup

Displays offensive production by tournament edition.

![Chart 3](dashboard/assets/03_goals_per_worldcup.png)

---

## 4. Average Attendance per FIFA World Cup

Analyzes spectator attendance trends through time.

![Chart 4](dashboard/assets/04_attendance_evolution.png)

---

## 5. Top 10 World Cups by Total Attendance

Ranks the most attended FIFA World Cup tournaments.

![Chart 5](dashboard/assets/05_top_attendance_worldcups.png)

---

## 6. Top 10 Nations by Match Wins

Shows the countries with the highest number of victories.

![Chart 6](dashboard/assets/06_top10_wins.png)

---

## 7. Average Goals per Match

Provides a normalized view of tournament offensive performance.

![Chart 7](dashboard/assets/07_avg_goals_per_match.png)

---

## 8. FIFA Ranking 2026 - Top 20 Teams

Highlights the strongest FIFA-ranked teams ahead of future competitions.

![Chart 8](dashboard/assets/08_fifa_rankings_2026.png)

---

# 🔍 Key Insights

### 🏆 Brazil Dominates World Cup History

Brazil remains the most successful nation in terms of titles and overall victories.

---

### 🌍 The Tournament Has Expanded Significantly

The competition evolved from:

```text
13 teams in 1930
```

to

```text
32 teams in 2022
```

with further expansion planned.

---

### ⚽ 1954 Was One of the Most Offensive Editions

The 1954 FIFA World Cup recorded the highest average goals per match in tournament history.

---

### 👥 Attendance Reached Historic Levels

Modern FIFA World Cups consistently attract millions of spectators worldwide.

---

### 📈 FIFA Rankings Reflect Modern Competitive Balance

The latest rankings reveal a highly competitive international football landscape.

---

# 🚀 How to Run the Project

## Clone Repository

```bash
git clone https://github.com/Alpha38diallo/fifa-world-cup-analytics.git
cd fifa-world-cup-analytics
```

---

## Create Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Transform Data

```bash
python src/transform.py
```

---

## Generate Visualizations

```bash
python src/analysis.py
```

---

# 📊 Project Statistics

| Metric | Value |
|----------|----------|
| World Cups Analyzed | 22 |
| Historical Matches | 964 |
| FIFA Teams Ranked | 211 |
| Visualizations | 8 |
| Coverage Period | 1930–2026 |

---

# 💡 Skills Demonstrated

- Data Cleaning
- Data Transformation
- Data Aggregation
- Exploratory Data Analysis
- Sports Analytics
- Data Visualization
- Python Programming
- ETL Concepts
- Git Version Control
- Data Storytelling

---

# 👨‍💻 Author

**Alpha Diallo**

Aspiring Data Engineer & Data Analyst passionate about transforming data into actionable insights through analytics, automation, and visualization.

---

## ⭐ Support

If you enjoyed this project:

- Star the repository ⭐
- Connect with me on LinkedIn
- Explore my other analytics projects