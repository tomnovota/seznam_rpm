"""Draw the proposed ranking pipeline for the Task 2 proposal.

Run: uv run python task2_product_proposal/figures/make_pipeline.py
Output: task2_product_proposal/figures/pipeline.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

STEPS = [
    ("1. Understand\nthe query", "type, category,\nplace, urgency"),
    ("2. Candidates", "name, category\nand area match"),
    ("3. Relevance\nfloor", "drop results that\ndon't fit the intent"),
    ("4. Rank per\nquery type", "signals weighted\nby type"),
    ("5. Auction", "only inside the floor:\nreorders, never adds"),
    ("6. Diversity", "one listing\nper owner"),
]
NEW = {0, 2, 3, 5}  # steps the proposal adds or changes; 1 and 4 exist today

BLUE, GREY, INK = "#2f6db3", "#8a8f98", "#1f2328"

fig, ax = plt.subplots(figsize=(12, 2.9))
ax.set_xlim(0, len(STEPS) * 2)
ax.set_ylim(0, 3)
ax.axis("off")

for i, (title, sub) in enumerate(STEPS):
    x = i * 2 + 0.15
    color = BLUE if i in NEW else GREY
    ax.add_patch(FancyBboxPatch((x, 1.15), 1.7, 1.35, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="white", ec=color, lw=2))
    ax.text(x + 0.85, 2.05, title, ha="center", va="center", fontsize=11, weight="bold", color=INK)
    ax.text(x + 0.85, 1.48, sub, ha="center", va="center", fontsize=9, color="#444")
    if i < len(STEPS) - 1:
        ax.annotate("", xy=(x + 1.97, 1.82), xytext=(x + 1.72, 1.82),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))

ax.text(0.15, 0.55, "Blue: added or changed by this proposal.  Grey: exists today in some form "
        "(Seznam documentation S1a–S1c).", fontsize=9.5, color="#444")
ax.text(0.15, 0.15, "Every step logs what it did (query type, floor cut, final positions) so that "
        "results can be measured (section 4).", fontsize=9.5, color="#444")

out = Path(__file__).with_name("pipeline.png")
fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
print("saved", out)
