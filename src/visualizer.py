"""Visualization helpers for mutation alignment and summaries."""

from difflib import SequenceMatcher

import pandas as pd
import plotly.express as px
from Bio.Seq import Seq

from src.config import MUTATION_COLORS
from src.models import MutationRecord


def build_alignment(healthy_dna: str, mutated_dna: str) -> tuple[str, str, str]:
    """Build simple aligned strings and marker row for visual display."""
    matcher = SequenceMatcher(a=healthy_dna, b=mutated_dna)

    aligned_healthy = []
    aligned_mutated = []
    marker = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            chunk_h = healthy_dna[i1:i2]
            chunk_m = mutated_dna[j1:j2]
            aligned_healthy.append(chunk_h)
            aligned_mutated.append(chunk_m)
            marker.append(" " * len(chunk_h))
            continue

        if tag == "replace":
            span = max(i2 - i1, j2 - j1)
            for offset in range(span):
                old_base = healthy_dna[i1 + offset] if i1 + offset < i2 else "-"
                new_base = mutated_dna[j1 + offset] if j1 + offset < j2 else "-"
                aligned_healthy.append(old_base)
                aligned_mutated.append(new_base)
                marker.append("^")
            continue

        if tag == "delete":
            chunk_h = healthy_dna[i1:i2]
            aligned_healthy.append(chunk_h)
            aligned_mutated.append("-" * (i2 - i1))
            marker.append("^" * (i2 - i1))
            continue

        if tag == "insert":
            chunk_m = mutated_dna[j1:j2]
            aligned_healthy.append("-" * (j2 - j1))
            aligned_mutated.append(chunk_m)
            marker.append("^" * (j2 - j1))

    return "".join(aligned_healthy), "".join(aligned_mutated), "".join(marker)


def _colored_sequence_html(sequence: str, marker: str) -> str:
    """Create color-coded HTML sequence based on marker row."""
    parts = []
    for base, mark in zip(sequence, marker):
        if base == "-":
            color = MUTATION_COLORS["gap"]
        elif mark == "^":
            color = MUTATION_COLORS["change"]
        else:
            color = MUTATION_COLORS["match"]
        parts.append(f"<span style='color:{color}; font-weight:600'>{base}</span>")
    return "".join(parts)


def alignment_html(healthy_dna: str, mutated_dna: str) -> tuple[str, str, str]:
    """Return colorized HTML lines for healthy, marker, and mutated sequences."""
    aligned_h, aligned_m, marker = build_alignment(healthy_dna, mutated_dna)
    healthy_html = _colored_sequence_html(aligned_h, marker)
    mutated_html = _colored_sequence_html(aligned_m, marker)
    marker_html = marker.replace(" ", "&nbsp;")
    return healthy_html, marker_html, mutated_html


def mutations_to_dataframe(mutations: list[MutationRecord]) -> pd.DataFrame:
    """Convert mutation records into a pandas DataFrame."""
    return pd.DataFrame(
        [
            {
                "mutation_type": mutation.mutation_type,
                "healthy_position": mutation.healthy_position,
                "mutated_position": mutation.mutated_position,
                "healthy_base": mutation.healthy_base,
                "mutated_base": mutation.mutated_base,
            }
            for mutation in mutations
        ]
    )


def mutation_bar_chart(counts: dict[str, int]):
    """Build a simple bar chart of mutation types."""
    df = pd.DataFrame(
        {
            "mutation_type": list(counts.keys()),
            "count": list(counts.values()),
        }
    )
    return px.bar(
        df,
        x="mutation_type",
        y="count",
        title="Mutation Type Counts",
        color="mutation_type",
        color_discrete_sequence=["#DC2626", "#2563EB", "#EA580C"],
    )


def protein_codon_diff_dataframe(healthy_rna: str, mutated_rna: str) -> pd.DataFrame:
    """Build codon-by-codon protein comparison from healthy and mutated RNA."""
    max_codon_count = max(len(healthy_rna), len(mutated_rna)) // 3
    rows = []

    for codon_idx in range(max_codon_count):
        h_start = codon_idx * 3
        m_start = codon_idx * 3
        healthy_codon = healthy_rna[h_start : h_start + 3]
        mutated_codon = mutated_rna[m_start : m_start + 3]

        if len(healthy_codon) != 3:
            healthy_codon = "-"
            healthy_aa = "-"
        else:
            healthy_aa = str(Seq(healthy_codon).translate())

        if len(mutated_codon) != 3:
            mutated_codon = "-"
            mutated_aa = "-"
        else:
            mutated_aa = str(Seq(mutated_codon).translate())

        rows.append(
            {
                "codon_index": codon_idx + 1,
                "healthy_codon": healthy_codon,
                "mutated_codon": mutated_codon,
                "healthy_aa": healthy_aa,
                "mutated_aa": mutated_aa,
                "aa_changed": healthy_aa != mutated_aa,
            }
        )

    return pd.DataFrame(rows)


def classify_protein_effects(codon_df: pd.DataFrame) -> pd.DataFrame:
    """Classify codon changes into beginner-friendly protein effects."""
    if codon_df.empty:
        return codon_df.assign(effect=[])

    effect_df = codon_df.copy()

    def _effect(row):
        h_aa = row["healthy_aa"]
        m_aa = row["mutated_aa"]
        h_codon = row["healthy_codon"]
        m_codon = row["mutated_codon"]

        if h_codon == "-" or m_codon == "-":
            return "indel/frameshift region"
        if h_aa == m_aa:
            return "silent"
        if m_aa == "*" and h_aa != "*":
            return "nonsense (early stop)"
        if h_aa == "*" and m_aa != "*":
            return "stop-loss"
        return "missense"

    effect_df["effect"] = effect_df.apply(_effect, axis=1)
    return effect_df
