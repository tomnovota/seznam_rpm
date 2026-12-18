"""Draw the proposed ranking pipeline for the Task 2 proposal, in English and Czech.

Run: uv run python task2_product_proposal/figures/make_pipeline.py
Output: task2_product_proposal/figures/pipeline.png (English), pipeline_cs.png (Czech)
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

TEXT = {
    "en": dict(
        steps=[
            ("1. Understand\nthe query", "type, category,\nplace, urgency"),
            ("2. Candidates", "name, category\nand area match"),
            ("3. Relevance\nfloor", "drop results that\ndon't fit the intent"),
            ("4. Rank per\nquery type", "signals weighted\nby type"),
            ("5. Auction", "only inside the floor:\nreorders, never adds"),
            ("6. Diversity", "one listing\nper owner"),
        ],
        legend="Blue: added or changed by this proposal.  Grey: exists today in some form "
               "(Seznam's help pages).",
        logging="Every step logs what it did (query type, floor cut, final positions) so that "
                "results can be measured (sections 3 and 5).",
    ),
    "cs": dict(
        steps=[
            ("1. Pochopení\ndotazu", "typ, kategorie,\nmísto, naléhavost"),
            ("2. Kandidáti", "shoda v názvu,\nkategorii a oblasti"),
            ("3. Relevance\nfloor", "vyřadí výsledky,\nco nesedí k záměru"),
            ("4. Ranking\npodle typu", "signály vážené\npodle typu"),
            ("5. Aukce", "jen nad floor:\npřeřadí, nepřidá"),
            ("6. Diverzita", "jeden záznam\nna vlastníka"),
        ],
        legend="Modře: přidává nebo mění tento návrh.  Šedě: v nějaké podobě existuje už dnes "
               "(podle nápovědy Seznamu).",
        logging="Každý krok loguje, co udělal (typ dotazu, co odřízl relevance floor, výsledné pozice), "
                "aby šly výsledky měřit (oddíly 3 a 5).",
    ),
}
NEW = {0, 2, 3, 5}  # steps the proposal adds or changes; 1 and 4 exist today

BLUE, GREY, INK = "#2f6db3", "#8a8f98", "#1f2328"


def draw(lang: str) -> Path:
    t = TEXT[lang]
    steps = t["steps"]
    fig, ax = plt.subplots(figsize=(12, 2.9))
    ax.set_xlim(0, len(steps) * 2)
    ax.set_ylim(0, 3)
    ax.axis("off")

    for i, (title, sub) in enumerate(steps):
        x = i * 2 + 0.15
        color = BLUE if i in NEW else GREY
        ax.add_patch(FancyBboxPatch((x, 1.15), 1.7, 1.35, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    fc="white", ec=color, lw=2))
        ax.text(x + 0.85, 2.05, title, ha="center", va="center", fontsize=11, weight="bold", color=INK)
        ax.text(x + 0.85, 1.48, sub, ha="center", va="center", fontsize=9, color="#444")
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + 1.97, 1.82), xytext=(x + 1.72, 1.82),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))

    ax.text(0.15, 0.55, t["legend"], fontsize=9.5, color="#444")
    ax.text(0.15, 0.15, t["logging"], fontsize=9.5, color="#444")

    name = "pipeline.png" if lang == "en" else f"pipeline_{lang}.png"
    out = Path(__file__).with_name(name)
    fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", out)
    return out


if __name__ == "__main__":
    for lang in TEXT:
        draw(lang)
