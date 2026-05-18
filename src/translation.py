"""RNA to protein translation."""

from src.protein_translation import protein_short_code_sequence, translate_rna_codons


def rna_to_protein(rna_sequence: str, stop_at_stop_codon: bool = False) -> str:
    """Translate RNA sequence to protein one-letter sequence.

    This compatibility helper keeps existing app/tests working,
    while the detailed translation records live in src.protein_translation.
    """
    records = translate_rna_codons(rna_sequence, stop_at_stop_codon=stop_at_stop_codon)
    return protein_short_code_sequence(records, include_stop=not stop_at_stop_codon)
