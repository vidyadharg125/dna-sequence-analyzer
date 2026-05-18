"""Protein translation helpers using Biopython.

Biology notes (beginner-friendly):
1. RNA is read in groups of 3 bases called codons.
2. Each codon maps to one amino acid.
3. A stop codon ends protein synthesis.
"""

from Bio.Seq import Seq


# One-letter amino acid code -> full amino acid name.
AMINO_ACID_NAMES = {
    "A": "Alanine",
    "R": "Arginine",
    "N": "Asparagine",
    "D": "Aspartic acid",
    "C": "Cysteine",
    "Q": "Glutamine",
    "E": "Glutamic acid",
    "G": "Glycine",
    "H": "Histidine",
    "I": "Isoleucine",
    "L": "Leucine",
    "K": "Lysine",
    "M": "Methionine",
    "F": "Phenylalanine",
    "P": "Proline",
    "S": "Serine",
    "T": "Threonine",
    "W": "Tryptophan",
    "Y": "Tyrosine",
    "V": "Valine",
    "*": "Stop",
}


def _clean_rna_sequence(raw_rna: str) -> str:
    """Remove whitespace and uppercase sequence text."""
    return "".join(raw_rna.split()).upper()


def _validate_rna_sequence(raw_rna: str) -> tuple[bool, str, list[str]]:
    """Validate RNA sequence and return cleaned sequence + errors."""
    cleaned = _clean_rna_sequence(raw_rna)
    errors: list[str] = []

    if not cleaned:
        return False, cleaned, ["RNA sequence is empty after removing spaces/newlines."]

    allowed = {"A", "U", "C", "G"}
    invalid = []
    for idx, base in enumerate(cleaned, start=1):
        if base not in allowed:
            invalid.append(f"{base} at position {idx}")

    if invalid:
        errors.append("Invalid RNA characters found: " + ", ".join(invalid) + ".")
        errors.append("Allowed RNA characters are: A, U, C, G.")

    return len(errors) == 0, cleaned, errors


def translate_rna_codons(rna_sequence: str, stop_at_stop_codon: bool = False) -> list[dict]:
    """Translate RNA codons into amino acids with names and short codes.

    Returns one record per translated codon:
    - codon_index: 1-based codon number
    - codon: RNA codon (3 bases)
    - amino_acid_code: one-letter amino acid code
    - amino_acid_name: full amino acid name
    - is_stop: True if stop codon

    Notes:
    - Incomplete trailing bases (length not multiple of 3) are ignored.
    - If stop_at_stop_codon=True, translation stops at first stop codon.
    """
    is_valid, cleaned, errors = _validate_rna_sequence(rna_sequence)
    if not is_valid:
        raise ValueError(" ".join(errors))

    records: list[dict] = []
    codon_count = len(cleaned) // 3

    for codon_idx in range(codon_count):
        start = codon_idx * 3
        codon = cleaned[start : start + 3]

        # Translate one codon at a time so we can attach rich metadata.
        aa_code = str(Seq(codon).translate())
        is_stop = aa_code == "*"
        aa_name = AMINO_ACID_NAMES.get(aa_code, "Unknown")

        records.append(
            {
                "codon_index": codon_idx + 1,
                "codon": codon,
                "amino_acid_code": aa_code,
                "amino_acid_name": aa_name,
                "is_stop": is_stop,
            }
        )

        if is_stop and stop_at_stop_codon:
            break

    return records


def protein_short_code_sequence(records: list[dict], include_stop: bool = True) -> str:
    """Build protein one-letter sequence from translation records."""
    chars = []
    for rec in records:
        if rec["is_stop"] and not include_stop:
            continue
        chars.append(rec["amino_acid_code"])
    return "".join(chars)
