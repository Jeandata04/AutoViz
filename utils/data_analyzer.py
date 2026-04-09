import pandas as pd
import numpy as np


def analyze_dataset(df: pd.DataFrame) -> dict:
    """
    Analyze a DataFrame and return a rich dict of metadata used by
    the visualizer and AI insights module.
    """
    column_type_map = {}
    rows = []

    for col in df.columns:
        series = df[col].dropna()

        # ── Temporal detection ────────────────────────────────────────────────
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            ctype = "temporal"
        else:
            # Try parsing as datetime if it looks like one
            if series.dtype == object and len(series) > 0:
                sample = series.iloc[:min(20, len(series))]
                parsed = 0
                for val in sample:
                    try:
                        pd.to_datetime(val)
                        parsed += 1
                    except Exception:
                        pass
                if parsed / len(sample) >= 0.8:
                    ctype = "temporal"
                    df[col] = pd.to_datetime(df[col], errors="coerce")
                elif pd.api.types.is_numeric_dtype(df[col]):
                    ctype = "numerical"
                else:
                    n_unique = series.nunique()
                    ctype = "categorical" if n_unique <= max(20, len(df) * 0.05) else "text"
            elif pd.api.types.is_numeric_dtype(df[col]):
                ctype = "numerical"
            else:
                n_unique = series.nunique()
                ctype = "categorical" if n_unique <= max(20, len(df) * 0.05) else "text"

        column_type_map[col] = ctype

        missing = df[col].isna().sum()
        missing_pct = round(missing / len(df) * 100, 1)

        extra = ""
        if ctype == "numerical":
            extra = f"min={series.min():.2g}, max={series.max():.2g}, mean={series.mean():.2g}"
        elif ctype == "categorical":
            top = series.value_counts().index[0] if len(series) > 0 else "—"
            extra = f"{series.nunique()} unique · top: '{top}'"

        rows.append({
            "Column": col,
            "Detected Type": ctype,
            "Missing": f"{missing} ({missing_pct}%)",
            "Details": extra,
        })

    numerical_cols = [c for c, t in column_type_map.items() if t == "numerical"]
    categorical_cols = [c for c, t in column_type_map.items() if t == "categorical"]
    temporal_cols = [c for c, t in column_type_map.items() if t == "temporal"]

    # Correlation matrix for numerical cols
    corr_matrix = None
    if len(numerical_cols) >= 2:
        corr_matrix = df[numerical_cols].corr()

    return {
        "column_type_map": column_type_map,
        "column_types_df": pd.DataFrame(rows),
        "numerical_cols": numerical_cols,
        "categorical_cols": categorical_cols,
        "temporal_cols": temporal_cols,
        "missing_total": df.isna().sum().sum(),
        "duplicates": df.duplicated().sum(),
        "corr_matrix": corr_matrix,
        "shape": df.shape,
    }
