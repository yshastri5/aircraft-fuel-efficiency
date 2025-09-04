import matplotlib.pyplot as plt

def compare_manufacturers(df, col, ylabel, title):
    """Compare Boeing vs Airbus averages with a bar chart."""
    boeing_avg = df[df["Model"].str.contains("Boeing", case=False, na=False)][col].mean()
    airbus_avg = df[df["Model"].str.contains("Airbus", case=False, na=False)][col].mean()

    labels = ["Boeing", "Airbus"]
    values = [boeing_avg, airbus_avg]
    colors = ["steelblue", "lightcoral"]

    plt.figure(figsize=(7,5))
    bars = plt.bar(labels, values, color=colors, edgecolor="black")

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.05,
                 f"{yval:.2f}", ha="center", va="bottom",
                 fontsize=11, fontweight="bold")

    plt.title(title, fontsize=14, fontweight="bold")
    plt.ylabel(ylabel, fontsize=12)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()


def plot_top_efficient(df, top_n=10):
    """Plot top N most efficient aircraft (per-seat basis)."""
    top_eff = df.sort_values("FuelBurn_perSeat_per1000km").head(top_n)

    plt.figure(figsize=(10,6))
    bars = plt.barh(
        top_eff["Model"],
        top_eff["FuelBurn_perSeat_per1000km"],
        color=["steelblue" if "Boeing" in m else "gray" for m in top_eff["Model"]],
        edgecolor="black"
    )

    for bar in bars:
        xval = bar.get_width()
        plt.text(xval + 0.5, bar.get_y() + bar.get_height()/2,
                 f"{xval:.2f}", va="center", fontsize=10, fontweight="bold")

    plt.xlabel("Fuel Burn per Seat (kg per 1000 km)", fontsize=12)
    plt.title("Top 10 Most Fuel-Efficient Aircraft (Per Seat Basis)", fontsize=14, fontweight="bold")
    plt.grid(axis="x", linestyle="--", alpha=0.7)
    plt.gca().invert_yaxis()
    plt.show()
