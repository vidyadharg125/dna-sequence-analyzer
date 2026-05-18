"""Beginner-friendly DNA validation module.

This module validates DNA sequences with these rules:
1. Only A, T, C, G are allowed.
2. Spaces, tabs, and newlines are ignored.
3. Clear error messages are returned for invalid input.
"""


def _clean_sequence(raw_sequence: str) -> str:
    """Remove whitespace and convert text to uppercase.

    Example:
    "a t\nc" -> "ATC"
    """
    return "".join(raw_sequence.split()).upper()


def validate_dna_sequence(raw_sequence: str) -> tuple[bool, str, list[str]]:
    """Validate a DNA sequence.

    Returns a tuple:
    - is_valid: True if valid, False otherwise
    - cleaned_sequence: sequence after removing spaces/newlines and uppercasing
    - errors: list of meaningful error messages
    """
    cleaned = _clean_sequence(raw_sequence)
    errors: list[str] = []

    # Check for empty input after cleaning.
    if not cleaned:
        errors.append("Sequence is empty after removing spaces/newlines.")
        return False, cleaned, errors

    allowed_bases = {"A", "T", "C", "G"}

    # Collect all invalid bases with their 1-based positions.
    invalid_entries = []
    for index, base in enumerate(cleaned, start=1):
        if base not in allowed_bases:
            invalid_entries.append(f"{base} at position {index}")

    if invalid_entries:
        errors.append("Invalid DNA characters found: " + ", ".join(invalid_entries) + ".")
        errors.append("Allowed DNA characters are: A, T, C, G.")

    return len(errors) == 0, cleaned, errors
