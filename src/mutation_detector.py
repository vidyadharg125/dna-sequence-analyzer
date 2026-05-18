"""Detect mutations between healthy and mutated DNA sequences."""

from Bio.Align import PairwiseAligner

from src.models import MutationRecord


def _global_alignment(healthy_dna: str, mutated_dna: str):
    """Create a global alignment tuned for simple mutation interpretation."""
    aligner = PairwiseAligner(mode="global")
    # Prefer substitution over insertion+deletion for single-base changes.
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -2.0
    aligner.extend_gap_score = -0.5
    return aligner.align(healthy_dna, mutated_dna)[0]


def detect_mutations(healthy_dna: str, mutated_dna: str) -> list[MutationRecord]:
    """Return list of mutation records using global pairwise alignment."""
    alignment = _global_alignment(healthy_dna, mutated_dna)
    aligned_healthy, aligned_mutated = alignment[0], alignment[1]

    mutations: list[MutationRecord] = []
    healthy_pos = 0
    mutated_pos = 0

    for old_base, new_base in zip(aligned_healthy, aligned_mutated):
        if old_base != "-":
            healthy_pos += 1
        if new_base != "-":
            mutated_pos += 1

        if old_base == new_base:
            continue

        if old_base == "-":
            mutation_type = "insertion"
            record_healthy_pos = healthy_pos
            record_mutated_pos = mutated_pos
        elif new_base == "-":
            mutation_type = "deletion"
            record_healthy_pos = healthy_pos
            record_mutated_pos = mutated_pos
        else:
            mutation_type = "substitution"
            record_healthy_pos = healthy_pos
            record_mutated_pos = mutated_pos

        mutations.append(
            MutationRecord(
                mutation_type=mutation_type,
                healthy_position=record_healthy_pos,
                mutated_position=record_mutated_pos,
                healthy_base=old_base,
                mutated_base=new_base,
            )
        )

    return mutations


def detect_mutations_with_summary(healthy_dna: str, mutated_dna: str) -> dict:
    """Compare healthy vs mutated DNA and return detailed mutation analysis.

    Returned dictionary contains:
    - mutations: list of per-mutation dictionaries
    - highlight: alignment lines + marker line for visual mutation positions
    - summary: counts and position lists by mutation type
    """
    alignment = _global_alignment(healthy_dna, mutated_dna)
    aligned_healthy, aligned_mutated = alignment[0], alignment[1]
    mutations = detect_mutations(healthy_dna, mutated_dna)

    marker_chars = []
    for old_base, new_base in zip(aligned_healthy, aligned_mutated):
        marker_chars.append("^" if old_base != new_base else " ")
    marker_line = "".join(marker_chars)

    substitutions = [m for m in mutations if m.mutation_type == "substitution"]
    insertions = [m for m in mutations if m.mutation_type == "insertion"]
    deletions = [m for m in mutations if m.mutation_type == "deletion"]

    summary = {
        "total_mutations": len(mutations),
        "substitution_count": len(substitutions),
        "insertion_count": len(insertions),
        "deletion_count": len(deletions),
        "substitution_positions": [m.healthy_position for m in substitutions],
        "insertion_positions": [m.mutated_position for m in insertions],
        "deletion_positions": [m.healthy_position for m in deletions],
    }

    return {
        "mutations": [
            {
                "mutation_type": m.mutation_type,
                "healthy_position": m.healthy_position,
                "mutated_position": m.mutated_position,
                "healthy_base": m.healthy_base,
                "mutated_base": m.mutated_base,
            }
            for m in mutations
        ],
        "highlight": {
            "aligned_healthy": aligned_healthy,
            "marker": marker_line,
            "aligned_mutated": aligned_mutated,
        },
        "summary": summary,
    }
