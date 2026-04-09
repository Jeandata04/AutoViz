import json
import requests
import pandas as pd


def get_ai_insights(df: pd.DataFrame, analysis: dict, api_key: str) -> str:
    """
    Call the Claude API to generate plain-English insights about the dataset.
    Returns a formatted HTML string (safe to render with st.markdown).
    """

    # Build a rich but compact summary to send to Claude
    shape = analysis["shape"]
    col_type_map = analysis["column_type_map"]
    numerical_cols = analysis["numerical_cols"]
    categorical_cols = analysis["categorical_cols"]
    temporal_cols = analysis["temporal_cols"]
    missing_total = analysis["missing_total"]
    duplicates = analysis["duplicates"]

    # Numerical stats
    num_stats = {}
    for col in numerical_cols[:10]:
        s = df[col].dropna()
        if len(s) > 0:
            num_stats[col] = {
                "mean": round(float(s.mean()), 3),
                "median": round(float(s.median()), 3),
                "std": round(float(s.std()), 3),
                "min": round(float(s.min()), 3),
                "max": round(float(s.max()), 3),
                "skew": round(float(s.skew()), 3),
            }

    # Categorical top values
    cat_stats = {}
    for col in categorical_cols[:8]:
        vc = df[col].value_counts().head(5)
        cat_stats[col] = {str(k): int(v) for k, v in vc.items()}

    # Correlation highlights
    corr_highlights = []
    corr = analysis.get("corr_matrix")
    if corr is not None:
        for i in range(len(corr.columns)):
            for j in range(i + 1, len(corr.columns)):
                r = corr.iloc[i, j]
                if abs(r) >= 0.5:
                    corr_highlights.append({
                        "col_a": corr.columns[i],
                        "col_b": corr.columns[j],
                        "r": round(r, 3),
                    })

    summary = {
        "rows": shape[0],
        "columns": shape[1],
        "missing_values": int(missing_total),
        "duplicate_rows": int(duplicates),
        "column_types": col_type_map,
        "numerical_stats": num_stats,
        "categorical_distributions": cat_stats,
        "notable_correlations": corr_highlights[:10],
    }

    prompt = f"""You are an expert data analyst. You have been given a structured dataset summary.
Analyse it thoroughly and provide a clear, insightful report covering:

1. **Dataset Overview** — size, quality (missing data, duplicates), column types
2. **Key Numerical Findings** — distributions, outliers, skewness, notable ranges
3. **Categorical Insights** — dominant categories, imbalances, interesting patterns
4. **Relationships** — notable correlations and what they might mean
5. **Data Quality Issues** — any red flags (high missing %, potential outliers, type mismatches)
6. **Recommendations** — what analyses or visualizations would be most valuable next

Be specific, cite actual numbers from the data, and write in clear plain English for a non-technical audience.
Use markdown formatting with headers and bullet points. Keep it concise but thorough (aim for ~350 words).

Dataset Summary:
{json.dumps(summary, indent=2)}
"""

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }

    payload = {
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}],
    }

    try:
        resp = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers=headers,
            json=payload,
            timeout=60,
        )
        resp.raise_for_status()
        data = resp.json()
        text = data["content"][0]["text"]
        # Convert markdown to HTML-friendly format for st.markdown
        return text

    except requests.exceptions.HTTPError as e:
        code = e.response.status_code if e.response else "?"
        if code == 401:
            return "❌ **Invalid API key.** Please check your Anthropic API key in the sidebar."
        elif code == 429:
            return "❌ **Rate limit hit.** Please wait a moment and try again."
        else:
            return f"❌ **API error {code}.** {str(e)}"
    except Exception as e:
        return f"❌ **Unexpected error:** {str(e)}"
