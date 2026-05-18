from src.transcription import dna_to_rna


def test_dna_to_rna():
    assert dna_to_rna("ATCGTT") == "AUCGUU"


def test_dna_to_rna_ignores_whitespace():
    assert dna_to_rna(" a t c g ") == "AUCG"


def test_dna_to_rna_raises_for_invalid_input():
    try:
        dna_to_rna("ATXG")
        assert False, "Expected ValueError for invalid DNA"
    except ValueError as exc:
        assert "Invalid DNA characters" in str(exc)
