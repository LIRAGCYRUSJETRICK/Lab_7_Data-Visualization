# ==============================================================
# STEP 5 ── STATIC VISUALIZATIONS  (minimum 3 required)
#   Graph 1: Histogram  — distribution of sensor_1 readings
#   Graph 2: Boxplot    — spread of all 4 sensors
#   Graph 3: Scatter    — sensor_1 vs true body temp
#   Graph 4: Heatmap    — correlation matrix
# ==============================================================

def plot_static(df: pd.DataFrame):
    """Creates and saves the 3+ required static graphs."""

    sensor_cols = [
        "sensor_1_temp_C", "sensor_2_temp_C",
        "sensor_3_temp_C", "sensor_4_temp_C"
    ]

    # ── Graph 1: Histogram ────────────────────────────────────
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["sensor_1_temp_C"], bins=30, color="#2196F3", edgecolor="white")
    ax.set_title("Distribution of Sensor 1 Temperature Readings\n(July 1, 2025)", fontsize=13)
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Frequency")
    ax.axvline(df["sensor_1_temp_C"].mean(), color="red",    linestyle="--", label="Mean")
    ax.axvline(df["sensor_1_temp_C"].median(), color="orange", linestyle="--", label="Median")
    ax.legend()
    plt.tight_layout()
    plt.savefig("outputs/static_histogram.png", dpi=150)
    plt.close()
    print("[✔] Saved  →  outputs/static_histogram.png")

    # ── Graph 2: Boxplot ──────────────────────────────────────
    fig, ax = plt.subplots(figsize=(8, 5))
    data_to_plot = [df[col].values for col in sensor_cols]
    bp = ax.boxplot(data_to_plot, patch_artist=True,
                    labels=["Sensor 1", "Sensor 2", "Sensor 3", "Sensor 4"])
    colors = ["#E91E63", "#9C27B0", "#FF9800", "#4CAF50"]
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_title("Temperature Spread Across All 4 Wearable Sensors\n(July 1, 2025)", fontsize=13)
    ax.set_ylabel("Temperature (°C)")
    plt.tight_layout()
    plt.savefig("outputs/static_boxplot.png", dpi=150)
    plt.close()
    print("[✔] Saved  →  outputs/static_boxplot.png")

    # ── Graph 3: Scatter — Sensor 1 vs True Body Temp ────────
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(df["sensor_1_temp_C"], df["true_body_temp_C"],
               alpha=0.4, color="#00BCD4", edgecolors="none", s=15)
    # Trend line
    m, b = np.polyfit(df["sensor_1_temp_C"], df["true_body_temp_C"], 1)
    x_line = np.linspace(df["sensor_1_temp_C"].min(), df["sensor_1_temp_C"].max(), 100)
    ax.plot(x_line, m * x_line + b, color="red", linewidth=2, label=f"Trend: y={m:.2f}x+{b:.2f}")
    ax.set_title("Sensor 1 Reading vs True Body Temperature\n(July 1, 2025)", fontsize=13)
    ax.set_xlabel("Sensor 1 Temperature (°C)")
    ax.set_ylabel("True Body Temperature (°C)")
    ax.legend()
    plt.tight_layout()
    plt.savefig("outputs/static_scatter.png", dpi=150)
    plt.close()
    print("[✔] Saved  →  outputs/static_scatter.png")

    # ── Graph 4: Heatmap — Correlation Matrix ─────────────────
    cols_for_heatmap = sensor_cols + ["ambient_temp_C", "true_body_temp_C", "humidity_percent"]
    corr_matrix = df[cols_for_heatmap].corr()

    fig, ax = plt.subplots(figsize=(9, 7))
    im = ax.imshow(corr_matrix.values, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(im, ax=ax, label="Pearson r")
    labels = ["S1", "S2", "S3", "S4", "Ambient", "True Temp", "Humidity"]
    ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, f"{corr_matrix.values[i, j]:.2f}",
                    ha="center", va="center", fontsize=8, color="black")
    ax.set_title("Correlation Heatmap — Wearable Sensor Variables\n(July 1, 2025)", fontsize=13)
    plt.tight_layout()
    plt.savefig("outputs/static_heatmap.png", dpi=150)
    plt.close()
    print("[✔] Saved  →  outputs/static_heatmap.png")
