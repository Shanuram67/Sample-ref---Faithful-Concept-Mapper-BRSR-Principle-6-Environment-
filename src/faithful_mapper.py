import argparse
import os

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


def load_mapping(csv_path: str) -> pd.DataFrame:
    """
    Load the P6 concept-to-disclosure mapping with drift scores.

    Expected columns:
      - concept   : BRSR Principle 6 concept (e.g., 'P6-E1 Energy')
      - disclosure: Company-side evidence (e.g., 'Energy table (p.186)')
      - drift     : Integer drift score in [0, 3]
    """
    df = pd.read_csv(csv_path)
    required_cols = {"concept", "disclosure", "drift"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns in CSV: {missing}")

    # Ensure drift is numeric
    df["drift"] = pd.to_numeric(df["drift"], errors="raise")

    # Compute weight = 1 / (1 + drift) so lower drift = thicker link
    df["weight"] = 1 / (1 + df["drift"])

    return df


def build_sankey(df: pd.DataFrame, output_path: str) -> None:
    """
    Build and save a Sankey diagram showing Concept -> Disclosure flows.

    - Nodes on the left: concepts (BRSR P6 indicators)
    - Nodes on the right: disclosures (company evidence)
    - Link thickness: higher when drift is lower
    """

    # Create node labels list
    concepts = df["concept"].unique().tolist()
    disclosures = df["disclosure"].unique().tolist()

    node_labels = concepts + disclosures
    node_index = {label: i for i, label in enumerate(node_labels)}

    # Map concepts/disclosures to indices
    sources = df["concept"].map(node_index)
    targets = df["disclosure"].map(node_index)
    values = df["weight"]

    # Optional: color links by drift (lower drift = greener)
    link_colors = []
    for d in df["drift"]:
        if d == 0:
            link_colors.append("rgba(46,125,50,0.6)")   # green
        elif d == 1:
            link_colors.append("rgba(251,192,45,0.6)")  # amber
        elif d == 2:
            link_colors.append("rgba(251,140,0,0.6)")   # orange
        else:
            link_colors.append("rgba(198,40,40,0.6)")   # red

    fig = go.Figure(
        data=[
            go.Sankey(
                node=dict(
                    pad=20,
                    thickness=20,
                    line=dict(width=0.5),
                    label=node_labels,
                ),
                link=dict(
                    source=sources,
                    target=targets,
                    value=values,
                    color=link_colors,
                ),
            )
        ]
    )

    fig.update_layout(
        title_text="BRSR Principle 6 → Company Evidence Faithfulness Map",
        font_size=12,
    )

    # Save as PNG
    fig.write_image(output_path)
    print(f"[INFO] Sankey diagram saved to: {output_path}")


def build_drift_dashboard(df: pd.DataFrame, output_path: str) -> None:
    """
    Build and save a color-coded bar chart summarising drift per concept.

    Colors:
      0 -> green   (fully faithful)
      1 -> yellow  (mostly faithful)
      2 -> orange  (partial alignment)
      3 -> red     (vague / performative)
    """

    # Aggregate: max drift per concept (if multiple disclosures)
    agg = df.groupby("concept", as_index=False)["drift"].max()

    def drift_color(d: int) -> str:
        if d == 0:
            return "green"
        elif d == 1:
            return "gold"
        elif d == 2:
            return "orange"
        else:
            return "red"

    agg["color"] = agg["drift"].apply(drift_color)

    fig = px.bar(
        agg,
        x="concept",
        y="drift",
        color="drift",
        color_continuous_scale=["green", "gold", "orange", "red"],
        title="BRSR P6 Drift Dashboard (0 = Verbatim, 3 = Vague)",
    )

    fig.update_layout(
        xaxis_title="Principle 6 Concept",
        yaxis_title="Drift Score (0–3)",
    )

    # Save as PNG
    fig.write_image(output_path)
    print(f"[INFO] Drift dashboard saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate Sankey diagram and drift dashboard for BRSR P6 mappings."
    )
    parser.add_argument(
        "--mapping",
        type=str,
        default="data/mapping_p6.csv",
        help="Path to the concept-to-disclosure mapping CSV file.",
    )
    parser.add_argument(
        "--outdir",
        type=str,
        default="visuals",
        help="Output directory for generated images.",
    )

    args = parser.parse_args()

    # Ensure output directory exists
    os.makedirs(args.outdir, exist_ok=True)

    df = load_mapping(args.mapping)

    sankey_path = os.path.join(args.outdir, "sankey_p6.png")
    dashboard_path = os.path.join(args.outdir, "drift_dashboard.png")

    build_sankey(df, sankey_path)
    build_drift_dashboard(df, dashboard_path)


if __name__ == "__main__":
    main()
