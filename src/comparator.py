"""High-level comparison metrics for DNA sequences."""

from src.models import MutationRecord


def similarity_percent(healthy_dna: str, mutated_dna: str, mutations: list[MutationRecord]) -> float:
    """Compute similarity percentage from mutation count and max length."""
    total_length = max(len(healthy_dna), len(mutated_dna))
    if total_length == 0:
        return 0.0
    matches = total_length - len(mutations)
    return round((matches / total_length) * 100, 2)


def mutation_type_counts(mutations: list[MutationRecord]) -> dict[str, int]:
    """Count mutations by type."""
    counts = {"substitution": 0, "insertion": 0, "deletion": 0}
    for mutation in mutations:
        counts[mutation.mutation_type] = counts.get(mutation.mutation_type, 0) + 1
    return counts
