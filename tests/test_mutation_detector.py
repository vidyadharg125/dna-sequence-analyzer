from src.mutation_detector import detect_mutations, detect_mutations_with_summary


def test_detect_mutations_substitution():
    mutations = detect_mutations("ATCG", "ATGG")
    assert len(mutations) == 1
    assert mutations[0].mutation_type == "substitution"
    assert mutations[0].healthy_position == 3


def test_detect_mutations_insertion():
    mutations = detect_mutations("ATCG", "ATCCG")
    assert any(m.mutation_type == "insertion" for m in mutations)


def test_detect_mutations_deletion():
    mutations = detect_mutations("ATCCG", "ATCG")
    assert any(m.mutation_type == "deletion" for m in mutations)


def test_detect_mutations_with_summary_contains_highlights_and_counts():
    analysis = detect_mutations_with_summary("ATCG", "ATGG")

    assert "mutations" in analysis
    assert "highlight" in analysis
    assert "summary" in analysis

    assert analysis["summary"]["total_mutations"] == 1
    assert analysis["summary"]["substitution_count"] == 1
    assert analysis["summary"]["insertion_count"] == 0
    assert analysis["summary"]["deletion_count"] == 0
    assert analysis["summary"]["substitution_positions"] == [3]

    marker = analysis["highlight"]["marker"]
    assert marker.count("^") == 1
