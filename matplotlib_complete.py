import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

# ── Figure / Axes — OO API ────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharex=True, sharey=True)
fig, axes = plt.subplots(2, 3, figsize=(15, 8), constrained_layout=True)

# GridSpec — complex layouts
fig = plt.figure(figsize=(12, 8))
gs  = gridspec.GridSpec(3, 3, figure=fig)
ax1 = fig.add_subplot(gs[0, :])     # top row, all cols
ax2 = fig.add_subplot(gs[1, :2])    # second row, first 2 cols
ax3 = fig.add_subplot(gs[1:, 2])    # last 2 rows, last col

# ── All plot types ────────────────────────────────────────
ax.plot(x, y, color="#00D4C8", linewidth=2, linestyle="--", marker="o", label="series")
ax.scatter(x, y, c=colors, s=sizes, alpha=0.7, cmap="viridis")
ax.bar(categories, values, color="#00D4C8", edgecolor="white", width=0.6)
ax.barh(categories, values)                         # horizontal bar
ax.fill_between(x, y1, y2, alpha=0.3, color="blue")
ax.hist(data, bins=30, density=True, cumulative=False)
ax.boxplot(data, vert=True, patch_artist=True)
ax.violinplot(data, showmedians=True)
ax.imshow(matrix, cmap="hot", aspect="auto", interpolation="nearest")
ax.contourf(X, Y, Z, levels=20, cmap="plasma")
ax.errorbar(x, y, yerr=err, capsize=5, fmt="o")
ax.stackplot(x, y1, y2, y3, labels=["a","b","c"])
ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)

# ── Customisation ─────────────────────────────────────────
ax.set_title("Revenue by City", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Revenue ($)", fontsize=11)
ax.set_xlim(0, 100); ax.set_ylim(-1, 1)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xticklabels(["Jan","Apr","Jul","Oct","Dec"], rotation=45)
ax.tick_params(axis="both", which="major", labelsize=10)
ax.legend(loc="upper left", framealpha=0.8, ncol=2)
ax.grid(True, linestyle="--", alpha=0.5, which="both")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Annotations
ax.annotate("Peak", xy=(x_peak, y_peak), xytext=(x_peak+5, y_peak+10),
            arrowprops=dict(arrowstyle="->", color="red"), fontsize=9)
ax.axvline(x=threshold, color="red", linestyle="--", label="threshold")
ax.axhline(y=mean_val, color="gray", linestyle=":")
ax.text(0.5, 0.95, "Subtitle", transform=ax.transAxes, ha="center")

# Twin axes (two y-scales)
ax2 = ax.twinx()
ax2.plot(x, y2, color="orange", label="Temperature")
ax2.set_ylabel("Temperature (°C)")

# Colorbar
sc = ax.scatter(x, y, c=z, cmap="plasma")
plt.colorbar(sc, ax=ax, label="Score")

# ── Saving ────────────────────────────────────────────────
fig.savefig("plot.png", dpi=300, bbox_inches="tight", transparent=False)
fig.savefig("plot.svg")        # vector for web
fig.savefig("plot.pdf")        # for papers
plt.close(fig)                 # free memory — ALWAYS close when done

# ── Styles ────────────────────────────────────────────────
plt.style.use("seaborn-v0_8-darkgrid")
plt.style.available                    # list all available styles
with plt.style.context("dark_background"):   # context manager
    fig, ax = plt.subplots()
    ax.plot(x, y)