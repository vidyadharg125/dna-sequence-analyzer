#!/usr/bin/env python3
"""
Quick test script for 3D DNA helix visualization
Run this to see the helix in action before the full app integration
"""

import streamlit as st
from src.helix_3d import show_helix_in_streamlit

st.set_page_config(page_title="DNA Helix Viewer", page_icon="🧬", layout="wide")

st.title("🧬 3D DNA Double Helix Viewer - Test")
st.markdown("Quick test of the 3D DNA double helix visualization")

# Example sequences
st.subheader("Test Visualizations")

tab1, tab2, tab3 = st.tabs(["Simple Helix", "With Mutations", "Large Sequence"])

with tab1:
    st.markdown("### Simple DNA Helix (no mutations)")
    sequence = "ATGATCGTACGTGACTAGC"
    show_helix_in_streamlit(sequence, "Healthy DNA Double Helix", mutations=None, use_3d=True)

with tab2:
    st.markdown("### DNA Helix with Mutations Highlighted")
    sequence = "ATGATCGTACGTGACTAGC"
    mutations = [(17, "G", "A")]  # Position, original, new
    show_helix_in_streamlit(sequence, "Mutated DNA Double Helix", mutations=mutations, use_3d=True)

with tab3:
    st.markdown("### Larger Sequence (uses 2D SVG)")
    sequence = "ATGATCGTACGTGACTAGCTAGCTACGTACGTACGATCGATCGTAGCTAATGATCGTACGTGACTAGCTAGCTACGTACGTACGATCGATCGTAGCTA"
    show_helix_in_streamlit(sequence, "Large DNA Sequence", mutations=None, use_3d=False)

# Interactive test
st.divider()
st.subheader("Interactive Test: Enter Your Own Sequence")

user_seq = st.text_area("Enter DNA sequence (A,T,G,C only)", value="ATGATCGTAGCTGACTAGC", height=100)

if user_seq:
    cleaned = user_seq.upper().replace("\n", "").replace(" ", "")
    valid_chars = all(c in "ATCG" for c in cleaned)
    
    if valid_chars and len(cleaned) > 0:
        st.success(f"✓ Valid DNA sequence ({len(cleaned)} bp)")
        show_helix_in_streamlit(cleaned, "Your DNA Sequence", mutations=None, use_3d=len(cleaned) <= 100)
    else:
        st.error("❌ Invalid DNA sequence. Use only A, T, G, C")

st.divider()
st.markdown("""
### How to Use in Main App

1. Import: `from src.helix_3d import show_helix_in_streamlit`
2. Display: `show_helix_in_streamlit(sequence, "Title", mutations=None, use_3d=True)`

See `HELIX_3D_GUIDE.md` for full integration instructions.
""")
