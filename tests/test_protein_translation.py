from src.protein_translation import protein_short_code_sequence, translate_rna_codons


def test_translate_rna_codons_includes_short_code_and_full_name():
    records = translate_rna_codons("AUGGCU")
    assert records[0]["codon"] == "AUG"
    assert records[0]["amino_acid_code"] == "M"
    assert records[0]["amino_acid_name"] == "Methionine"
    assert records[1]["codon"] == "GCU"
    assert records[1]["amino_acid_code"] == "A"
    assert records[1]["amino_acid_name"] == "Alanine"


def test_translate_rna_codons_handles_stop_codon():
    records = translate_rna_codons("AUGUAA")
    assert records[-1]["amino_acid_code"] == "*"
    assert records[-1]["amino_acid_name"] == "Stop"
    assert records[-1]["is_stop"] is True


def test_translate_rna_codons_stops_early_when_requested():
    records = translate_rna_codons("AUGUAAUGG", stop_at_stop_codon=True)
    assert len(records) == 2
    assert records[-1]["is_stop"] is True


def test_translate_rna_codons_validates_input():
    try:
        translate_rna_codons("AUGX")
        assert False, "Expected ValueError for invalid RNA input"
    except ValueError as exc:
        assert "Invalid RNA characters" in str(exc)


def test_protein_short_code_sequence_optionally_omits_stop():
    records = translate_rna_codons("AUGUAA")
    assert protein_short_code_sequence(records, include_stop=True) == "M*"
    assert protein_short_code_sequence(records, include_stop=False) == "M"
