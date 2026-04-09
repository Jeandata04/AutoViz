import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Dict

# ── Theme palettes ────────────────────────────────────────────────────────────
THEMES = {
    "Dark": {
        "bg": "#0a0a0f",
        "axes_bg": "#12121a",
        "text": "#e5e7eb",
        "grid": "#1e1e2e",
        "bar": "#7c3aed",
        "bar2": "#06b6d4",
        "accent": "#a78bfa",
        "palette": ["#7c3aed", "#06b6d4", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6"],
    },
    "Light": {
        "bg": "#f8fafc",
        "axes_bg": "#ffffff",
        "text": "#1e293b",
        "grid": "#e2e8f0",
        "bar": "#6d28d9",
        "bar2": "#0891b2",
        "accent": "#7c3aed",
        "palette": ["#6d28d9", "#0891b2", "#d97706", "#059669", "#dc2626", "#7c3aed"],
    },
    "Minimal": {
        "bg": "#ffffff",
        "axes_bg": "#f9fafb",
        "text": "#374151",
        "grid": "#f3f4f6",
        "bar": "#374151",
        "bar2": "#9ca3af",
        "accent": "#374151",
        "palette": ["#374151", "#6b7280", "#9ca3af", "#d1d5db", "#1f2937", "#4b5563"],
    },
}


def _apply_theme(fig, ax, t: dict):
    fig.patch.set_facecolor(t["bg"])
    ax.set_facecolor(t["axes_bg"])
    ax.tick_params(colors=t["text"], labelsize=9)
    ax.xaxis.label.set_color(t["text"])
    ax.yaxis.label.set_color(t["text"])
    ax.title.set_color(t["text"])
    for spine in ax.spines.values():
        spine.set_edgecolor(t["grid"])
    ax.grid(color=t["grid"], linestyle="--", linewidth=0.5, alpha=0.7)


def _make_fig():
    return plt.subplots(figsize=(6, 3.8))


def _bar_chart(series: pd.Series, col: str, t: dict):
    counts = series.value_counts().head(15)
    fig, ax = _make_fig()
    bars = ax.bar(counts.index.astype(str), counts.values,
                  color=t["palette"][:len(counts)], edgecolor="none", width=0.6)
    ax.set_title(f"Distribution — {col}", fontweight="bold", fontsize=11, pad=10)
    ax.set_xlabel("")
    ax.set_ylabel("Count", fontsize=9)
    plt.xticks(rotation=35, ha="right", fontsize=8)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 0.3, f"{int(h):,}",
                ha="center", va="bottom", fontsize=7, color=t["text"])
    _apply_theme(fig, ax, t)
    fig.tight_layout()
    return fig


def _histogram(series: pd.Series, col: str, t: dict):
    clean = series.dropna()
    fig, ax = _make_fig()
    n_bins = min(30, max(10, int(np.sqrt(len(clean)))))
    ax.hist(clean, bins=n_bins, color=t["bar"], edgecolor=t["bg"], alpha=0.85)
    ax.axvline(clean.mean(), color=t["accent"], linestyle="--", linewidth=1.2,
               label=f"Mean: {clean.mean():.2f}")
    ax.axvline(clean.median(), color=t["bar2"], linestyle=":", linewidth=1.2,
               label=f"Median: {clean.median():.2f}")
    ax.set_title(f"Histogram — {col}", fontweight="bold", fontsize=11, pad=10)
    ax.set_xlabel(col, fontsize=9)
    ax.set_ylabel("Frequency", fontsize=9)
    ax.legend(fontsize=8, framealpha=0.2)
    _apply_theme(fig, ax, t)
    fig.tight_layout()
    return fig


def _box_plot(series: pd.Series, col: str, t: dict):
    clean = series.dropna()
    fig, ax = _make_fig()
    bp = ax.boxplot(clean, vert=True, patch_artist=True,
                    medianprops=dict(color=t["bar2"], linewidth=2),
                    boxprops=dict(facecolor=t["bar"], alpha=0.7),
                    whiskerprops=dict(color=t["text"]),
                    capprops=dict(color=t["text"]),
                    flierprops=dict(marker="o", markerfacecolor=t["accent"],
                                   markersize=4, alpha=0.5))
    ax.set_title(f"Box Plot — {col}", fontweight="bold", fontsize=11, pad=10)
    ax.set_xlabel(col, fontsize=9)
    ax.set_xticks([])
    _apply_theme(fig, ax, t)
    fig.tight_layout()
    return fig


def _line_chart(df: pd.DataFrame, time_col: str, num_col: str, t: dict):
    tmp = df[[time_col, num_col]].dropna().sort_values(time_col)
    fig, ax = _make_fig()
    ax.plot(tmp[time_col], tmp[num_col], color=t["bar"], linewidth=1.5)
    ax.fill_between(tmp[time_col], tmp[num_col], alpha=0.15, color=t["bar"])
    ax.set_title(f"{num_col} over time", fontweight="bold", fontsize=11, pad=10)
    ax.set_xlabel(time_col, fontsize=9)
    ax.set_ylabel(num_col, fontsize=9)
    fig.autofmt_xdate()
    _apply_theme(fig, ax, t)
    fig.tight_layout()
    return fig


def _pie_chart(series: pd.Series, col: str, t: dict):
    counts = series.value_counts().head(8)
    fig, ax = plt.subplots(figsize=(5, 4))
    wedge_props = {"edgecolor": t["bg"], "linewidth": 2}
    ax.pie(counts.values, labels=counts.index.astype(str),
           autopct="%1.1f%%", startangle=140,
           colors=t["palette"][:len(counts)],
           wedgeprops=wedge_props,
           textprops={"color": t["text"], "fontsize": 8})
    ax.set_title(f"Composition — {col}", fontweight="bold", fontsize=11, pad=10,
                 color=t["text"])
    fig.patch.set_facecolor(t["bg"])
    fig.tight_layout()
    return fig


def _corr_heatmap(corr: pd.DataFrame, t: dict):
    fig, ax = plt.subplots(figsize=(max(5, len(corr) * 0.8), max(4, len(corr) * 0.7)))
    cmap = "RdPu" if t["bg"] == "#0a0a0f" else "Blues"
    sns.heatmap(corr, annot=True, fmt=".2f", cmap=cmap, ax=ax,
                linewidths=0.3, linecolor=t["bg"],
                annot_kws={"size": 8, "color": t["text"]},
                cbar_kws={"shrink": 0.8})
    ax.set_title("Correlation Matrix", fontweight="bold", fontsize=11, pad=10)
    ax.tick_params(labelsize=8)
    _apply_theme(fig, ax, t)
    fig.tight_layout()
    return fig


# ── Public API ────────────────────────────────────────────────────────────────
def generate_visualizations(df: pd.DataFrame, analysis: dict,
                             target_cols: list, theme_name: str = "Dark") -> Dict[str, plt.Figure]:
    t = THEMES.get(theme_name, THEMES["Dark"])
    figs = {}

    col_type_map = analysis["column_type_map"]
    temporal_cols = analysis["temporal_cols"]
    numerical_cols = analysis["numerical_cols"]

    for col in target_cols:
        if col not in col_type_map:
            continue
        ctype = col_type_map[col]
        series = df[col].dropna()

        if len(series) == 0:
            continue

        try:
            if ctype == "categorical":
                n_unique = series.nunique()
                if n_unique <= 6:
                    figs[col] = _pie_chart(series, col, t)
                else:
                    figs[col] = _bar_chart(series, col, t)

            elif ctype == "numerical":
                # Box plot for skewed/outlier-heavy, else histogram
                skew = abs(series.skew()) if len(series) > 3 else 0
                if skew > 1.5:
                    figs[col] = _box_plot(series, col, t)
                else:
                    figs[col] = _histogram(series, col, t)

            elif ctype == "temporal":
                # Line chart with first numerical column
                if numerical_cols:
                    num_col = numerical_cols[0]
                    figs[col] = _line_chart(df, col, num_col, t)

        except Exception:
            pass  # Skip problematic columns silently

    # Correlation heatmap (extra chart if >= 2 numerical cols)
    corr = analysis.get("corr_matrix")
    if corr is not None and len(corr) >= 2:
        try:
            figs["_correlation_matrix"] = _corr_heatmap(corr, t)
        except Exception:
            pass

    return figs
