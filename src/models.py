"""Data models used across analysis modules."""

from dataclasses import dataclass


@dataclass
class MutationRecord:
    mutation_type: str
    healthy_position: int
    mutated_position: int
    healthy_base: str
    mutated_base: str


@dataclass
class AnalysisResult:
    healthy_dna: str
    mutated_dna: str
    healthy_rna: str
    mutated_rna: str
    healthy_protein: str
    mutated_protein: str
    similarity_percent: float
    mutation_count: int
