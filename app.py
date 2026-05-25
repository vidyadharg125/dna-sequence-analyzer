"""Streamlit UI for DNA Sequence Analyzer."""

import streamlit as st
import pandas as pd
from io import BytesIO

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from src.comparator import mutation_type_counts, similarity_percent
from src.dna_validator import validate_dna_sequence as validate_dna_sequence_beginner
from src.io_utils import read_fasta_file, sequence_from_text_or_file, sample_sequence_path
from src.models import AnalysisResult
from src.mutation_detector import detect_mutations
from src.protein_translation import translate_rna_codons
from src.transcription import dna_to_rna
from src.translation import rna_to_protein
from src.helix_3d import show_helix_in_streamlit
from src.visualizer import (
    alignment_html,
    classify_protein_effects,
    mutation_bar_chart,
    mutations_to_dataframe,
    protein_codon_diff_dataframe,
)


st.set_page_config(
    page_title="DNA Sequence Analyzer",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
/* Global spacing/typography polish */
.main > div {
    padding-top: 1.1rem;
}

.hero {
    background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 45%, #0ea5e9 100%);
    color: #f8fafc;
    border-radius: 16px;
    padding: 1.1rem 1.2rem;
    margin-bottom: 0.8rem;
    box-shadow: 0 10px 30px rgba(2, 6, 23, 0.25);
}

.hero h1 {
    margin: 0;
    font-size: 1.6rem;
    letter-spacing: 0.2px;
}

.hero p {
    margin-top: 0.4rem;
    margin-bottom: 0;
    color: #dbeafe;
}

.section-label {
    margin-top: 0.75rem;
    margin-bottom: 0.25rem;
    font-weight: 700;
    color: #0f172a;
    font-size: 1.02rem;
}

/* Smoother card-like visuals */
div[data-testid="stMetric"] {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 0.65rem 0.8rem;
}

div[data-testid="stExpander"] {
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}

/* Improve text area/readability */
textarea {
    font-family: "Consolas", "Menlo", monospace !important;
    line-height: 1.35 !important;
}

/* Responsive tweaks */
@media (max-width: 900px) {
    .hero h1 { font-size: 1.25rem; }
    .hero p { font-size: 0.92rem; }
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="hero">
  <h1>🧬 DNA Sequence Analyzer</h1>
  <p>Validate sequences, convert DNA → RNA, translate RNA → protein, and explore mutations with visual, classroom-friendly outputs.</p>
</div>
""",
    unsafe_allow_html=True,
)


def load_sample_sequences() -> tuple[str, str]:
    healthy = read_fasta_file(sample_sequence_path("sample_healthy.fasta"))
    mutated = read_fasta_file(sample_sequence_path("sample_mutated.fasta"))
    return healthy, mutated


def build_text_report(result: AnalysisResult, counts: dict[str, int], codon_df: pd.DataFrame) -> str:
    """Create a downloadable plain-text report for analysis results."""
    changed_codons = int(codon_df["aa_changed"].sum()) if not codon_df.empty else 0
    return "\n".join(
        [
            "DNA Sequence Analyzer Report",
            "=" * 40,
            "",
            f"Similarity: {result.similarity_percent}%",
            f"Total DNA mutations: {result.mutation_count}",
            f"Substitutions: {counts.get('substitution', 0)}",
            f"Insertions: {counts.get('insertion', 0)}",
            f"Deletions: {counts.get('deletion', 0)}",
            f"Changed codons (AA change): {changed_codons}",
            "",
            "Healthy DNA:",
            result.healthy_dna,
            "",
            "Mutated DNA:",
            result.mutated_dna,
            "",
            "Healthy RNA:",
            result.healthy_rna,
            "",
            "Mutated RNA:",
            result.mutated_rna,
            "",
            "Healthy Protein:",
            result.healthy_protein,
            "",
            "Mutated Protein:",
            result.mutated_protein,
        ]
    )


def build_pdf_report_bytes(result: AnalysisResult, counts: dict[str, int], codon_df: pd.DataFrame) -> bytes:
    """Create a simple PDF report and return bytes for download."""
    changed_codons = int(codon_df["aa_changed"].sum()) if not codon_df.empty else 0

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 50

    lines = [
        "DNA Sequence Analyzer Report",
        "",
        f"Similarity: {result.similarity_percent}%",
        f"Total DNA mutations: {result.mutation_count}",
        f"Substitutions: {counts.get('substitution', 0)}",
        f"Insertions: {counts.get('insertion', 0)}",
        f"Deletions: {counts.get('deletion', 0)}",
        f"Changed codons (AA change): {changed_codons}",
        "",
        f"Healthy Protein: {result.healthy_protein}",
        f"Mutated Protein: {result.mutated_protein}",
    ]

    pdf.setFont("Helvetica", 11)
    for line in lines:
        if y < 50:
            pdf.showPage()
            pdf.setFont("Helvetica", 11)
            y = height - 50
        pdf.drawString(50, y, line)
        y -= 18

    pdf.save()
    return buffer.getvalue()


with st.sidebar:
    st.header("Analysis Options")
    allow_n = st.checkbox("Allow 'N' base", value=False)
    stop_at_stop_codon = st.checkbox("Stop translation at first stop codon", value=False)
    classroom_mode = st.checkbox("Classroom mode (simple explanations)", value=True)
    helix_3d_mode = st.checkbox("3D DNA helix visualization", value=True)

    if st.button("Load sample data"):
        sample_healthy, sample_mutated = load_sample_sequences()
        st.session_state["healthy_text"] = sample_healthy
        st.session_state["mutated_text"] = sample_mutated


st.markdown('<div class="section-label">Input Sequences</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("Healthy DNA")
    healthy_text = st.text_area(
        "Paste healthy DNA sequence",
        value=st.session_state.get("healthy_text", ""),
        height=160,
    )
    healthy_file = st.file_uploader("Or upload healthy FASTA", type=["fasta", "fa", "txt"], key="healthy_file")

with col2:
    st.subheader("Mutated DNA")
    mutated_text = st.text_area(
        "Paste mutated DNA sequence",
        value=st.session_state.get("mutated_text", ""),
        height=160,
    )
    mutated_file = st.file_uploader("Or upload mutated FASTA", type=["fasta", "fa", "txt"], key="mutated_file")


if st.button("Analyze Sequences", type="primary"):
    try:
        healthy_dna = sequence_from_text_or_file(healthy_text, healthy_file)
        mutated_dna = sequence_from_text_or_file(mutated_text, mutated_file)

        if allow_n:
            st.info("Classroom validator allows only A/T/C/G. Turn off 'Allow N' for strict mode.")

        is_valid_h, healthy_dna, errors_h = validate_dna_sequence_beginner(healthy_dna)
        is_valid_m, mutated_dna, errors_m = validate_dna_sequence_beginner(mutated_dna)

        if not is_valid_h or not is_valid_m:
            st.error("Validation failed. Please fix sequence errors.")
            if errors_h:
                st.write("Healthy DNA errors:")
                for err in errors_h:
                    st.write(f"- {err}")
            if errors_m:
                st.write("Mutated DNA errors:")
                for err in errors_m:
                    st.write(f"- {err}")
            st.stop()

        healthy_rna = dna_to_rna(healthy_dna)
        mutated_rna = dna_to_rna(mutated_dna)

        healthy_protein = rna_to_protein(healthy_rna, stop_at_stop_codon=stop_at_stop_codon)
        mutated_protein = rna_to_protein(mutated_rna, stop_at_stop_codon=stop_at_stop_codon)
        healthy_codon_records = translate_rna_codons(healthy_rna, stop_at_stop_codon=stop_at_stop_codon)
        mutated_codon_records = translate_rna_codons(mutated_rna, stop_at_stop_codon=stop_at_stop_codon)

        mutations = detect_mutations(healthy_dna, mutated_dna)
        sim = similarity_percent(healthy_dna, mutated_dna, mutations)
        counts = mutation_type_counts(mutations)

        result = AnalysisResult(
            healthy_dna=healthy_dna,
            mutated_dna=mutated_dna,
            healthy_rna=healthy_rna,
            mutated_rna=mutated_rna,
            healthy_protein=healthy_protein,
            mutated_protein=mutated_protein,
            similarity_percent=sim,
            mutation_count=len(mutations),
        )

        mutation_df = mutations_to_dataframe(mutations)
        codon_df = protein_codon_diff_dataframe(result.healthy_rna, result.mutated_rna)
        codon_effect_df = classify_protein_effects(codon_df)
        report_text = build_text_report(result, counts, codon_df)
        report_pdf = build_pdf_report_bytes(result, counts, codon_df)

        st.session_state["analysis_result"] = result
        st.session_state["mutation_counts"] = counts
        st.session_state["mutations"] = mutations
        st.session_state["mutation_df"] = mutation_df
        st.session_state["codon_df"] = codon_df
        st.session_state["codon_effect_df"] = codon_effect_df
        st.session_state["healthy_codon_records"] = healthy_codon_records
        st.session_state["mutated_codon_records"] = mutated_codon_records
        st.session_state["report_text"] = report_text
        st.session_state["report_pdf"] = report_pdf
        st.session_state["classroom_mode"] = classroom_mode
        st.session_state["helix_3d_mode"] = helix_3d_mode

    except Exception as exc:
        st.error(f"Error: {exc}")


if "analysis_result" in st.session_state:
    result = st.session_state["analysis_result"]
    counts = st.session_state["mutation_counts"]
    mutations = st.session_state.get("mutations", [])
    mutation_df = st.session_state["mutation_df"]
    codon_df = st.session_state["codon_df"]
    codon_effect_df = st.session_state["codon_effect_df"]
    healthy_codon_records = st.session_state["healthy_codon_records"]
    mutated_codon_records = st.session_state["mutated_codon_records"]
    report_text = st.session_state["report_text"]
    report_pdf = st.session_state["report_pdf"]
    classroom_mode = st.session_state.get("classroom_mode", True)
    helix_3d_mode = st.session_state.get("helix_3d_mode", True)

    st.success("Analysis complete")

    m1, m2, m3 = st.columns(3)
    m1.metric("Sequence similarity", f"{result.similarity_percent}%")
    m2.metric("Total mutations", result.mutation_count)
    m3.metric("Healthy length / Mutated length", f"{len(result.healthy_dna)} / {len(result.mutated_dna)}")

    st.markdown('<div class="section-label">Analysis Outputs</div>', unsafe_allow_html=True)

    with st.expander("DNA -> RNA -> Protein", expanded=True):
        a, b = st.columns(2)
        with a:
            st.markdown("**Healthy RNA**")
            st.code(result.healthy_rna)
            st.markdown("**Healthy Protein**")
            st.code(result.healthy_protein)
        with b:
            st.markdown("**Mutated RNA**")
            st.code(result.mutated_rna)
            st.markdown("**Mutated Protein**")
            st.code(result.mutated_protein)

    with st.expander("3D DNA double helix", expanded=True):
        max_bases = 80
        healthy_view = result.healthy_dna[:max_bases]
        mutated_view = result.mutated_dna[:max_bases]

        mutation_markers = []
        for m in mutations:
            if m.healthy_position is not None and m.healthy_base and m.mutated_base:
                if 0 <= m.healthy_position < len(mutated_view):
                    mutation_markers.append((m.healthy_position, m.healthy_base, m.mutated_base))

        # Render one 3D chart at a time in tabs for better Streamlit Cloud/WebGL reliability.
        t1, t2 = st.tabs(["Healthy DNA", "Mutated DNA"])
        with t1:
            show_helix_in_streamlit(
                healthy_view,
                title=f"Healthy DNA (first {len(healthy_view)} bases)",
                mutations=None,
                use_3d=helix_3d_mode and len(healthy_view) <= 100,
            )
        with t2:
            show_helix_in_streamlit(
                mutated_view,
                title=f"Mutated DNA (first {len(mutated_view)} bases)",
                mutations=mutation_markers,
                use_3d=helix_3d_mode and len(mutated_view) <= 100,
            )

    with st.expander("Codon-by-codon protein differences", expanded=True):
        st.dataframe(codon_effect_df, use_container_width=True)

    with st.expander("Codon to amino-acid mapping (module output)", expanded=False):
        tab_h, tab_m = st.tabs(["Healthy translation map", "Mutated translation map"])
        with tab_h:
            st.dataframe(pd.DataFrame(healthy_codon_records), use_container_width=True)
        with tab_m:
            st.dataframe(pd.DataFrame(mutated_codon_records), use_container_width=True)

    if classroom_mode:
        with st.expander("Classroom mode: What these mutations mean", expanded=True):
            effect_counts = codon_effect_df["effect"].value_counts().to_dict() if not codon_effect_df.empty else {}
            st.write("- **Silent mutation**: DNA changed, but amino acid stayed the same.")
            st.write("- **Missense mutation**: DNA change caused a different amino acid.")
            st.write("- **Nonsense mutation**: DNA change created an early stop codon.")
            st.write("- **Stop-loss mutation**: Stop codon changed to a regular amino acid.")
            st.write("- **Indel/frameshift region**: insertion/deletion can shift codon reading frame.")
            if effect_counts:
                st.markdown("**Detected effect counts**")
                st.json(effect_counts)

    with st.expander("Visual mutation highlighting", expanded=True):
        healthy_html, marker_html, mutated_html = alignment_html(result.healthy_dna, result.mutated_dna)
        st.markdown("**Healthy (green=match, red=change, gray=gap)**")
        st.markdown(f"<div style='font-family:monospace'>{healthy_html}</div>", unsafe_allow_html=True)
        st.markdown(f"<div style='font-family:monospace'>{marker_html}</div>", unsafe_allow_html=True)
        st.markdown(f"<div style='font-family:monospace'>{mutated_html}</div>", unsafe_allow_html=True)

    with st.expander("Mutation table and chart", expanded=True):
        if mutation_df.empty:
            st.info("No mutations detected.")
        else:
            st.dataframe(mutation_df, use_container_width=True)
            st.plotly_chart(mutation_bar_chart(counts), use_container_width=True)

    with st.expander("Download results", expanded=True):
        csv_bytes = mutation_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download mutation table (CSV)",
            data=csv_bytes,
            file_name="mutations.csv",
            mime="text/csv",
        )
        st.download_button(
            label="Download analysis report (TXT)",
            data=report_text,
            file_name="analysis_report.txt",
            mime="text/plain",
        )
        st.download_button(
            label="Download analysis report (PDF)",
            data=report_pdf,
            file_name="analysis_report.pdf",
            mime="application/pdf",
        )
