# ⚽ FIFA World Cup Analytics

An end-to-end data analytics project exploring the history of the FIFA World Cup (1930–2022) and FIFA Rankings 2026 using Python, Pandas, Matplotlib, and Seaborn.

This project combines historical World Cup data, match-level statistics, attendance records, and FIFA rankings to uncover trends, performance patterns, and key insights through advanced data visualizations.

---

## 🎯 Project Objectives

This project aims to answer the following questions:

- Which nations have been the most successful in World Cup history?
- How has the tournament evolved over time?
- How has goal scoring changed across generations?
- Which World Cups attracted the highest attendance?
- Which countries accumulated the most match victories?
- Which teams currently dominate FIFA rankings?

---

## 📊 Dataset Overview

### Historical Match Data

**File:** `matches_1930_2022.csv`

Contains:

- Teams
- Scores
- Attendance
- Venues
- Match rounds
- Tournament hosts

**Total matches analyzed:** `964`

---

### World Cup Summary Data

**File:** `world_cup.csv`

Contains:

- Year
- Host
- Champion
- Runner-Up
- Attendance
- Teams
- Matches

---

### FIFA Rankings

**Files:**

- `fifa_ranking_2022-10-06.csv`
- `fifa_ranking_2026-06-08.csv`

Contains:

- Team
- Rank
- Points
- Confederation
- Previous ranking

---

## 🛠️ Technologies Used

### Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn

### Tools

- Git
- GitHub
- VS Code

---

## 📂 Project Structure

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

# 📈 Visualizations

## 🏆 FIFA World Cup Titles by Nation

Most successful countries based on total FIFA World Cup titles.

![FIFA World Cup Titles by Nation](dashboard/assets/01_top_champions.png)

---

## 📈 Evolution of World Cup Participants (1930–2022)

Growth of participating teams throughout World Cup history.

![Evolution of World Cup Participants](dashboard/assets/02_teams_evolution.png)

---

## ⚽ Total Goals Scored per FIFA World Cup

Total goals scored in each tournament edition.

![Total Goals per World Cup](dashboard/assets/03_goals_per_worldcup.png)

---

## 👥 Average Attendance per World Cup

Evolution of average spectator attendance over time.

![Average Attendance per World Cup](dashboard/assets/04_attendance_evolution.png)

---

## 🏟 Top 10 World Cups by Total Attendance

Ranking of the most attended FIFA World Cup editions.

![Top Attendance World Cups](dashboard/assets/05_top_attendance_worldcups.png)

---

## 🥇 Top 10 Nations by Match Wins

Countries with the highest number of World Cup match victories.

![Top Nations by Match Wins](dashboard/assets/06_top10_wins.png)

---

## 🎯 Average Goals per Match by World Cup

Normalized offensive performance across editions.

![Average Goals per Match](dashboard/assets/07_avg_goals_per_match.png)

---

## 🌍 FIFA Ranking 2026 – Top 20 Teams

Top-ranked nations according to FIFA Rankings 2026.

![FIFA Ranking 2026](dashboard/assets/08_fifa_rankings_2026.png)

---

## 📖 References

- Kaggle: https://www.kaggle.com/datasets/piterfm/fifa-football-world-cup

```
---  

# 🔍 Key Insights

### 🏆 Brazil Leads World Cup History

Brazil remains the most successful nation in World Cup history, both in titles and total match victories.

### 🌍 Continuous Tournament Expansion

The FIFA World Cup expanded from 13 teams in 1930 to 32 teams in 2022, reflecting the global growth of football.

### ⚽ Evolution of Goal Scoring

The 1954 FIFA World Cup recorded the highest average goals per match, while modern tournaments show greater tactical balance.

### 👥 Massive Global Popularity

Attendance trends demonstrate the increasing popularity and commercial success of the FIFA World Cup.

### 📊 Competitive International Landscape

The FIFA 2026 rankings reveal a highly competitive global football environment led by Argentina, Spain, France, and England.

---

# 🔄 Data Pipeline

### 1. Data Extraction

Raw data loaded from:

```text
data/raw/
```

### 2. Data Cleaning

Main transformations:

- Missing value handling
- Numeric conversion
- Feature engineering
- Historical country normalization

Example:

```text
West Germany → Germany
```

### 3. Data Processing

Processed datasets exported to:

```text
data/processed/
```

### 4. Visualization

Automated chart generation using:

```bash
python src/analysis.py
```

---

# 🚀 Getting Started

## Clone the Repository

```bash
git clone https://github.com/Alpha38diallo/fifa-world-cup-analytics.git

cd fifa-world-cup-analytics
```

## Create Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Data Transformation

```bash
python src/transform.py
```

## Generate Visualizations

```bash
python src/analysis.py
```

---

# 📊 Project Statistics

| Metric | Value |
|----------|----------|
| World Cups Analyzed | 22 |
| Matches Analyzed | 964 |
| Ranked Teams | 211 |
| Visualizations | 8 |
| Coverage Period | 1930–2026 |

---

# 💡 Skills Demonstrated

- Data Cleaning
- Data Transformation
- Feature Engineering
- Exploratory Data Analysis
- Sports Analytics
- Data Visualization
- Data Storytelling
- Python Programming
- Git Version Control

---

# 👨‍💻 Author

**Alpha Diallo**

Aspiring Data Engineer & Data Analyst passionate about building data-driven solutions through analytics, visualization, and automation.

---

## ⭐ Support

If you found this project useful:

- Star the repository