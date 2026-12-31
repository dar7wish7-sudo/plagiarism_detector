"""Module 4: Output and Reporting for the Plagiarism Detector.

Generates an HTML comparison report highlighting matched passages and saves
a matplotlib bar chart (PNG) with 40% and 70% threshold lines.
"""

from datetime import datetime
import html
import os
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _verdict_color(verdict: str) -> str:
    """Return a display hex color for a given plagiarism verdict.

    Args:
        verdict: One of 'High', 'Medium', or 'Low'.

    Returns:
        Hex color string.
    """
    colors = {
        "High": "#dc2626",
        "Medium": "#d97706",
        "Low": "#16a34a",
    }
    return colors.get(verdict, "#374151")


def generate_html_report(
    file_a: str,
    file_b: str,
    cosine: float,
    jaccard: float,
    score: float,
    verdict: str,
    passages: List[Dict[str, str]],
    output_path: str = "report.html",
    chart_path: str = "similarity_chart.png",
) -> str:
    """Generate and save an HTML plagiarism report for two documents.

    Args:
        file_a: Name or path of document A.
        file_b: Name or path of document B.
        cosine: Cosine similarity between 0.0 and 1.0.
        jaccard: Jaccard similarity between 0.0 and 1.0.
        score: Overall similarity percentage (0.0 to 100.0).
        verdict: Verdict label ('High', 'Medium', or 'Low').
        passages: List of matched passage dicts from Module 3.
        output_path: Destination path for the HTML file.
        chart_path: Path to the PNG chart image to embed if it exists.

    Returns:
        The saved HTML file path.
    """
    name_a = html.escape(os.path.basename(file_a))
    name_b = html.escape(os.path.basename(file_b))
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    badge_color = _verdict_color(verdict)

    passage_rows = []
    for idx, item in enumerate(passages, start=1):
        p_text = html.escape(item.get("passage", ""))
        sent_a = html.escape(item.get("sentence_a", ""))
        sent_b = html.escape(item.get("sentence_b", ""))
        passage_rows.append(
            f"""
            <div class="passage-card">
                <div class="passage-title">Match #{idx}</div>
                <p><strong>Matched stems:</strong> <mark>{p_text}</mark></p>
                <p><strong>{name_a}:</strong> <mark class="doc-a">{sent_a}</mark></p>
                <p><strong>{name_b}:</strong> <mark class="doc-b">{sent_b}</mark></p>
            </div>
            """
        )

    passages_html = (
        "\n".join(passage_rows)
        if passage_rows
        else "<p>No matching passages of 5 or more consecutive stemmed words were found.</p>"
    )

    chart_section = ""
    if chart_path and os.path.isfile(chart_path):
        chart_name = html.escape(os.path.basename(chart_path))
        chart_section = f"""
        <section class="card">
            <h2>Similarity Chart</h2>
            <img src="{chart_name}" alt="Similarity Bar Chart" class="chart-img">
        </section>
        """

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Plagiarism Detection Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #f3f4f6;
            color: #1f2937;
            margin: 0;
            padding: 24px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
        }}
        .card {{
            background: #ffffff;
            border-radius: 10px;
            padding: 20px 24px;
            margin-bottom: 20px;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
        }}
        .header-row {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
        }}
        .badge {{
            background: {badge_color};
            color: #ffffff;
            padding: 6px 14px;
            border-radius: 999px;
            font-weight: bold;
            font-size: 14px;
        }}
        .score-big {{
            font-size: 40px;
            font-weight: bold;
            color: {badge_color};
            margin: 8px 0;
        }}
        .metrics {{
            display: flex;
            gap: 24px;
            margin-top: 8px;
            font-size: 16px;
        }}
        .passage-card {{
            border-left: 4px solid {badge_color};
            background: #f9fafb;
            padding: 12px 16px;
            margin-bottom: 12px;
            border-radius: 4px;
        }}
        .passage-title {{
            font-weight: bold;
            margin-bottom: 6px;
        }}
        mark {{
            background: #fef08a;
            padding: 2px 4px;
            border-radius: 3px;
        }}
        mark.doc-a {{
            background: #fde68a;
        }}
        mark.doc-b {{
            background: #bfdbfe;
        }}
        .chart-img {{
            max-width: 100%;
            height: auto;
            border-radius: 6px;
        }}
        .meta {{
            color: #6b7280;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <section class="card">
            <div class="header-row">
                <div>
                    <h1>{name_a} vs {name_b}</h1>
                    <div class="meta">Generated on: {date_str}</div>
                </div>
                <span class="badge">{verdict}</span>
            </div>
            <div class="score-big">{score:.1f}%</div>
            <div class="metrics">
                <div><strong>Cosine Similarity:</strong> {cosine:.2f}</div>
                <div><strong>Jaccard Similarity:</strong> {jaccard:.2f}</div>
            </div>
        </section>

        <section class="card">
            <h2>Matched Passages ({len(passages)})</h2>
            {passages_html}
        </section>

        {chart_section}
    </div>
</body>
</html>
"""

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(html_content)
    return output_path


def save_bar_chart(
    labels: List[str],
    scores: List[float],
    output_path: str = "similarity_chart.png",
    title: str = "Plagiarism Detection Scores",
) -> str:
    """Create and save a bar chart of similarity scores with 40% and 70% lines.

    Args:
        labels: Names of the compared document pairs on the x-axis.
        scores: Overall percentage scores (0-100) on the y-axis.
        output_path: Destination PNG file path.
        title: Title of the chart.

    Returns:
        The saved PNG file path.
    """
    bar_colors = []
    for val in scores:
        if val >= 70.0:
            bar_colors.append("#dc2626")
        elif val >= 40.0:
            bar_colors.append("#d97706")
        else:
            bar_colors.append("#16a34a")

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, scores, color=bar_colors, width=0.55)

    ax.axhline(40, color="#d97706", linestyle="--", linewidth=1.2, label="Medium threshold (40%)")
    ax.axhline(70, color="#dc2626", linestyle="--", linewidth=1.2, label="High threshold (70%)")

    ax.set_ylim(0, 110)
    ax.set_ylabel("Overall Score (%)")
    ax.set_xlabel("Test Pairs")
    ax.set_title(title)
    ax.legend(loc="upper right")
    ax.grid(axis="y", linestyle=":", alpha=0.6)

    for bar, val in zip(bars, scores):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 2,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path
