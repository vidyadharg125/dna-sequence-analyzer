import pandas as pd

from src.visualizer import classify_protein_effects


def test_classify_protein_effects_types():
    df = pd.DataFrame(
        [
            {"healthy_codon": "GAA", "mutated_codon": "GAG", "healthy_aa": "E", "mutated_aa": "E", "aa_changed": False},
            {"healthy_codon": "GAA", "mutated_codon": "GAC", "healthy_aa": "E", "mutated_aa": "D", "aa_changed": True},
            {"healthy_codon": "TGG", "mutated_codon": "TGA", "healthy_aa": "W", "mutated_aa": "*", "aa_changed": True},
            {"healthy_codon": "TAA", "mutated_codon": "CAA", "healthy_aa": "*", "mutated_aa": "Q", "aa_changed": True},
            {"healthy_codon": "-", "mutated_codon": "ATG", "healthy_aa": "-", "mutated_aa": "M", "aa_changed": True},
        ]
    )

    out = classify_protein_effects(df)
    effects = out["effect"].tolist()

    assert effects[0] == "silent"
    assert effects[1] == "missense"
    assert effects[2] == "nonsense (early stop)"
    assert effects[3] == "stop-loss"
    assert effects[4] == "indel/frameshift region"
