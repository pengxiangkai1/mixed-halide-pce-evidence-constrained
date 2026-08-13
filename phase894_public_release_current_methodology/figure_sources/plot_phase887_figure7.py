from pathlib import Path
import csv

INPUT = Path(__file__).with_name("Figure7_data.csv")
OUTPUT = Path(__file__).parent.parent / "figures" / "Figure7_reproducibility_rerender.png"


def load_rows():
    with INPUT.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def build_figure():
    import matplotlib.pyplot as plt

    rows = load_rows()
    burden = [r for r in rows if r["panel"] == "A"]
    promotion = [r for r in rows if r["panel"] == "B"]
    labels = ["High", "Moderate", "Low"]
    counts = [int(r["count"]) for r in burden]
    colors = ["#B2182B", "#EF8A62", "#67A9CF"]

    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.4), constrained_layout=True)
    axes[0].bar(labels, counts, color=colors, edgecolor="#222222", linewidth=0.6)
    axes[0].set_ylabel("DOI groups")
    axes[0].set_title("A  Context-compression burden")
    axes[0].set_ylim(0, max(counts) + 6)
    axes[0].set_xlabel("Compression-burden category")
    for index, count in enumerate(counts):
        axes[0].text(index, count + 0.7, str(count), ha="center", va="bottom")

    labels_b = ["Pair signals", "Prediction-eligible"]
    counts_b = [int(promotion[0]["count"]), int(promotion[1]["count"])]
    axes[1].bar(labels_b, counts_b, color=["#2166AC", "#F4A582"], edgecolor="#222222", linewidth=0.6)
    axes[1].set_ylabel("Records")
    axes[1].set_title("B  Promotion boundary")
    axes[1].set_ylim(0, 8)
    axes[1].set_xlabel("Reconciliation status")
    for index, count in enumerate(counts_b):
        axes[1].text(index, count + 0.2, str(count), ha="center", va="bottom")

    fig.savefig(OUTPUT, dpi=300)
    return OUTPUT


if __name__ == "__main__":
    build_figure()

