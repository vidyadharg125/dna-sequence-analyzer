from src.translation import rna_to_protein


def test_rna_to_protein_full():
    assert rna_to_protein("AUGGCC") == "MA"
