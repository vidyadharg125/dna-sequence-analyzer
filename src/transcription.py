"""DNA to RNA conversion.

Sample outputs:
    dna_to_rna("ATCGTT") -> "AUCGUU"
    dna_to_rna(" a t c g ") -> "AUCG"
"""

from Bio.Seq import Seq

from src.dna_validator import validate_dna_sequence


def dna_to_rna(dna_sequence: str) -> str:
    """Convert a DNA sequence into RNA.

    Rules:
    1. Validate sequence first (only A/T/C/G after cleaning spaces/newlines).
    2. Replace T with U (biological transcription step).

    Raises:
        ValueError: If the input sequence is invalid.
    """
    is_valid, cleaned_sequence, errors = validate_dna_sequence(dna_sequence)
    if not is_valid:
        # Join multiple validator messages into one clear error.
        raise ValueError(" ".join(errors))

    # Biopython's transcribe() does DNA -> RNA where T becomes U.
    return str(Seq(cleaned_sequence).transcribe())
