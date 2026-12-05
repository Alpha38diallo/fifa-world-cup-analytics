# ⚽ FIFA World Cup Analytics

## 📌 Project Overview

**FIFA World Cup Analytics** is an end-to-end data analytics project that explores the history of the FIFA World Cup from **1930 to 2022**, integrates **FIFA Rankings 2026**, and analyzes tournament performance through advanced data visualizations.

The project demonstrates a complete analytics workflow including:

- Data cleaning and transformation
- Exploratory Data Analysis (EDA)
- Statistical aggregation
- Historical trend analysis
- Sports data storytelling
- Data visualization with Python
- Portfolio-ready reporting

---

## 🎯 Objectives

This project aims to answer key questions such as:

- Which nations have won the most FIFA World Cups?
- How has the tournament evolved over time?
- Which World Cups attracted the highest attendance?
- Which countries have achieved the most match victories?
- How has goal scoring changed across generations?
- Which teams currently dominate the FIFA Rankings?

---

## 📊 Datasets

### World Cup History

Contains information about every FIFA World Cup edition:

- Host nation
- Champion
- Runner-up
- Number of teams
- Attendance
- Matches played

### Match Results (1930–2022)

Contains detailed match-level data:

- Teams
- Scores
- Attendance
- Venue
- Round
- Match statistics

### FIFA Ranking 2026

Latest FIFA rankings including:

- Team ranking
- FIFA points
- Previous ranking
- Association

### World Cup 2026 Schedule

Upcoming FIFA World Cup fixtures.

---

## 🛠 Technologies Used

### Programming Language

- Python 3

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
├── reports/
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

## 1. Data Extraction

Raw CSV files are loaded from:

```text
data/raw/
```

## 2. Data Cleaning

Cleaning operations include:

- Missing value handling
- Numeric conversion
- Feature engineering
- Historical country name normalization

Example:

```text
West Germany → Germany
```

## 3. Data Processing

Processed datasets are exported to:

```text
data/processed/
```

## 4. Analysis & Visualization

Automated charts are generated and stored in:

```text
dashboard/assets/
```

---

# 📈 Key Insights

### 🏆 Brazil Dominates World Cup History

Brazil remains the most successful nation in FIFA World Cup history with the highest number of titles and match victories.

---

### 🌍 Continuous Tournament Expansion

The World Cup expanded from:

```text
13 teams (1930)
→
32 teams (2022)
```

demonstrating FIFA's effort to make the competition increasingly global.

---

### ⚽ Goal Scoring Has Evolved

The most offensive edition occurred in:

```text
1954 World Cup
```

with the highest average goals per match.

---

### 👥 Attendance Growth

Modern FIFA World Cups consistently attract tens of thousands of spectators per match, highlighting the global popularity of football.

---

# 📊 Visualizations

The project generates eight professional charts:

---

## 1. FIFA World Cup Titles by Nation

Shows the most successful national teams in tournament history.

**File**

```text
01_top_champions.png
```

---

## 2. Evolution of World Cup Participants

Tracks the growth in participating teams across editions.

**File**

```text
02_teams_evolution.png
```

---

## 3. Total Goals Scored per World Cup

Displays offensive production by tournament.

**File**

```text
03_goals_per_worldcup.png
```

---

## 4. Average Attendance per World Cup

Analyzes spectator attendance trends.

**File**

```text
04_attendance_evolution.png
```

---

## 5. Top 10 World Cups by Attendance

Ranks the most attended FIFA World Cup editions.

**File**

```text
05_top_attendance_worldcups.png
```

---

## 6. Top 10 Nations by Match Wins

Highlights the most successful teams based on total match victories.

**File**

```text
06_top10_wins.png
```

---

## 7. Average Goals per Match

Provides a normalized measure of offensive performance.

**File**

```text
07_avg_goals_per_match.png
```

---

## 8. FIFA Ranking 2026 – Top 20 Teams

Displays the strongest teams according to the latest FIFA rankings.

**File**

```text
08_fifa_rankings_2026.png
```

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

## Run Data Transformation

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
| World Cups Analysed | 22 |
| Historical Matches | 964 |
| FIFA Teams Ranked | 211 |
| Visualizations Generated | 8 |
| Period Covered | 1930–2026 |

---

# 💡 Skills Demonstrated

This project showcases practical skills in:

- Data Cleaning
- Data Transformation
- Exploratory Data Analysis
- Statistical Analysis
- Sports Analytics
- Data Visualization
- Feature Engineering
- Python Programming
- Git Version Control
- Data Storytelling

---

# 👨‍💻 Author

**Alpha Diallo**

Aspiring Data Engineer & Data Analyst passionate about building data-driven solutions, analytics projects, and interactive insights using Python.

---

## ⭐ If you found this project interesting

Feel free to star the repository and connect with me on LinkedIn.