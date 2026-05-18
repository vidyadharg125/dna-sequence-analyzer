"""Helpers to read and normalize DNA sequence input."""

from io import StringIO
from pathlib import Path

from Bio import SeqIO


def normalize_sequence(seq: str) -> str:
    """Uppercase and remove whitespace/newlines from sequence text."""
    return "".join(seq.split()).upper()


def read_fasta_file(file_path: str) -> str:
    """Read first FASTA sequence from a file path."""
    record = next(SeqIO.parse(file_path, "fasta"), None)
    if record is None:
        raise ValueError("No FASTA record found in file.")
    return normalize_sequence(str(record.seq))


def read_fasta_text(raw_text: str) -> str:
    """Read first FASTA sequence from in-memory text."""
    handle = StringIO(raw_text)
    record = next(SeqIO.parse(handle, "fasta"), None)
    if record is None:
        raise ValueError("No FASTA record found in uploaded file.")
    return normalize_sequence(str(record.seq))


def sequence_from_text_or_file(text_value: str, uploaded_file) -> str:
    """Choose sequence source: uploaded FASTA first, then direct text input."""
    if uploaded_file is not None:
        content = uploaded_file.getvalue().decode("utf-8")
        return read_fasta_text(content)

    if text_value.strip():
        return normalize_sequence(text_value)

    raise ValueError("Please provide either text input or a FASTA file.")


def sample_sequence_path(filename: str) -> str:
    """Return absolute path to a sample data file."""
    project_root = Path(__file__).resolve().parents[1]
    return str(project_root / "data" / filename)
