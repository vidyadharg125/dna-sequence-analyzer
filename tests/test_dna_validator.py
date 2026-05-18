from src.dna_validator import validate_dna_sequence


def test_validator_accepts_valid_dna_and_ignores_whitespace():
    is_valid, cleaned, errors = validate_dna_sequence(" a t c\n g ")
    assert is_valid is True
    assert cleaned == "ATCG"
    assert errors == []


def test_validator_rejects_invalid_characters_with_meaningful_errors():
    is_valid, cleaned, errors = validate_dna_sequence("ATXGZ")
    assert is_valid is False
    assert cleaned == "ATXGZ"
    assert any("position 3" in err for err in errors)
    assert any("position 5" in err for err in errors)
    assert any("Allowed DNA characters" in err for err in errors)


def test_validator_rejects_empty_sequence_after_cleaning():
    is_valid, cleaned, errors = validate_dna_sequence("  \n\t  ")
    assert is_valid is False
    assert cleaned == ""
    assert errors == ["Sequence is empty after removing spaces/newlines."]
