from PIL import Image
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

images = [
    BASE_DIR / "dashboard/assets/01_top_champions.png",
    BASE_DIR / "dashboard/assets/02_teams_evolution.png",
    BASE_DIR / "dashboard/assets/03_goals_per_worldcup.png",
    BASE_DIR / "dashboard/assets/04_attendance_evolution.png",
    BASE_DIR / "dashboard/assets/05_top_attendance_worldcups.png",
    BASE_DIR / "dashboard/assets/06_top10_wins.png",
    BASE_DIR / "dashboard/assets/07_avg_goals_per_match.png",
    BASE_DIR / "dashboard/assets/08_fifa_rankings_2026.png",
]

fig, axes = plt.subplots(2, 4, figsize=(22, 11))

for ax, img_path in zip(axes.flatten(), images):
    img = Image.open(img_path)
    ax.imshow(img)
    ax.axis("off")

plt.suptitle(
    "FIFA World Cup Analytics",
    fontsize=28,
    fontweight="bold",
)

plt.tight_layout()

output_file = BASE_DIR / "dashboard/assets/fifa_dashboard_overview.png"

plt.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

print(f"✅ Dashboard saved: {output_file}")