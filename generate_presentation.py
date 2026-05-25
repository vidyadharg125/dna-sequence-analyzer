#!/usr/bin/env python3
"""
Generate PowerPoint presentation for DNA Sequence Analyzer
For AP Biology class presentation
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define color scheme
    DARK_BLUE = RGBColor(31, 78, 121)
    LIGHT_BLUE = RGBColor(79, 129, 189)
    GREEN = RGBColor(112, 173, 71)
    ACCENT = RGBColor(192, 0, 0)
    TEXT = RGBColor(51, 51, 51)
    
    def add_title_slide(title, subtitle=""):
        """Add title slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BLUE
        
        # Title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(2))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        title_p = title_frame.paragraphs[0]
        title_p.text = title
        title_p.font.size = Pt(60)
        title_p.font.bold = True
        title_p.font.color.rgb = RGBColor(255, 255, 255)
        title_p.alignment = PP_ALIGN.CENTER
        
        # Subtitle
        if subtitle:
            subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(1.5))
            subtitle_frame = subtitle_box.text_frame
            subtitle_p = subtitle_frame.paragraphs[0]
            subtitle_p.text = subtitle
            subtitle_p.font.size = Pt(28)
            subtitle_p.font.color.rgb = LIGHT_BLUE
            subtitle_p.alignment = PP_ALIGN.CENTER
        
        return slide
    
    def add_content_slide(title, bullet_points, notes=""):
        """Add content slide with bullets"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
        
        # Title background
        title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1.2))
        title_shape.fill.solid()
        title_shape.fill.fore_color.rgb = DARK_BLUE
        title_shape.line.fill.background()
        
        # Title text
        title_frame = title_shape.text_frame
        title_p = title_frame.paragraphs[0]
        title_p.text = title
        title_p.font.size = Pt(44)
        title_p.font.bold = True
        title_p.font.color.rgb = RGBColor(255, 255, 255)
        title_p.alignment = PP_ALIGN.LEFT
        title_frame.margin_left = Inches(0.3)
        
        # Content
        left = Inches(0.5)
        top = Inches(1.5)
        width = Inches(9)
        height = Inches(5.5)
        
        text_box = slide.shapes.add_textbox(left, top, width, height)
        text_frame = text_box.text_frame
        text_frame.word_wrap = True
        
        for i, bullet in enumerate(bullet_points):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            
            p.text = bullet
            p.font.size = Pt(24)
            p.font.color.rgb = TEXT
            p.level = 0
            p.space_before = Pt(10)
            p.space_after = Pt(10)
        
        return slide
    
    def add_two_column_slide(title, left_content, right_content):
        """Add slide with two columns"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        
        # Title background
        title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1))
        title_shape.fill.solid()
        title_shape.fill.fore_color.rgb = DARK_BLUE
        title_shape.line.fill.background()
        
        title_frame = title_shape.text_frame
        title_p = title_frame.paragraphs[0]
        title_p.text = title
        title_p.font.size = Pt(40)
        title_p.font.bold = True
        title_p.font.color.rgb = RGBColor(255, 255, 255)
        title_frame.margin_left = Inches(0.3)
        
        # Left column
        left_box = slide.shapes.add_textbox(Inches(0.3), Inches(1.3), Inches(4.5), Inches(5.7))
        left_frame = left_box.text_frame
        left_frame.word_wrap = True
        
        for i, text in enumerate(left_content):
            if i == 0:
                p = left_frame.paragraphs[0]
            else:
                p = left_frame.add_paragraph()
            p.text = text
            p.font.size = Pt(20)
            p.font.color.rgb = TEXT
            p.space_before = Pt(6)
            p.space_after = Pt(6)
        
        # Right column
        right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.3), Inches(4.5), Inches(5.7))
        right_frame = right_box.text_frame
        right_frame.word_wrap = True
        
        for i, text in enumerate(right_content):
            if i == 0:
                p = right_frame.paragraphs[0]
            else:
                p = right_frame.add_paragraph()
            p.text = text
            p.font.size = Pt(20)
            p.font.color.rgb = TEXT
            p.space_before = Pt(6)
            p.space_after = Pt(6)
        
        return slide
    
    # Slide 1: Title Slide
    add_title_slide(
        "🧬 DNA Sequence Analyzer",
        "Understanding Mutations Through Code"
    )
    
    # Slide 2: What is DNA?
    add_content_slide(
        "What is DNA?",
        [
            "• The instruction manual for your body",
            "• Made of 4 bases: A, T, G, C",
            "• Bases pair specifically: A-T and G-C",
            "• Organized into genes (instructions for proteins)",
            "• Found in almost every cell in your body"
        ]
    )
    
    # Slide 3: DNA Base Pairing
    add_two_column_slide(
        "DNA Base Pairing",
        [
            "Strand 1:",
            "A — T",
            "T — A", 
            "G — C",
            "C — G"
        ],
        [
            "Lock & Key System",
            "• A always pairs with T",
            "• G always pairs with C",
            "• This maintains DNA structure",
            "• Allows perfect copying"
        ]
    )
    
    # Slide 4: What Are Mutations?
    add_content_slide(
        "What Are Mutations?",
        [
            "• Changes in DNA sequences",
            "• Happen during cell division or damage",
            "• Can be harmful, neutral, or beneficial",
            "• Most mutations have no noticeable effect",
            "• Some mutations cause diseases"
        ]
    )
    
    # Slide 5: Types of Mutations
    add_two_column_slide(
        "Types of Mutations",
        [
            "SUBSTITUTION",
            "One base replaced",
            "ATCG → AGCG",
            "(T → G)"
        ],
        [
            "INSERTION",
            "New base added",
            "ATCG → ATTCG",
            "",
            "DELETION",
            "Base removed",
            "ATCG → ACG"
        ]
    )
    
    # Slide 6: DNA to Protein
    add_content_slide(
        "From DNA to Protein",
        [
            "• DNA → RNA (transcription)",
            "  T becomes U in RNA",
            "",
            "• RNA → Protein (translation)",
            "  Every 3 bases = 1 amino acid (codon)",
            "",
            "• Proteins do the work in your body",
            "• Mutations can change proteins"
        ]
    )
    
    # Slide 7: Codons
    add_content_slide(
        "Codons: The Genetic Code",
        [
            "AUG → Methionine (Met)",
            "AUA → Isoleucine (Ile)",
            "ACA → Threonine (Thr)",
            "GAA → Glutamic acid (Glu)",
            "UAA → STOP signal",
            "",
            "Every combination codes for a specific amino acid"
        ]
    )
    
    # Slide 8: Why Mutations Matter
    add_content_slide(
        "Why Mutations Matter",
        [
            "• Cancer — mutations in growth control genes",
            "• Cystic Fibrosis — CFTR gene mutation",
            "• Sickle Cell — hemoglobin gene mutation",
            "• Hemophilia — blood clotting gene mutation",
            "• Doctors study mutations to predict disease risk"
        ]
    )
    
    # Slide 9: Genetic Counselor Workflow
    add_content_slide(
        "Genetic Research Workflow",
        [
            "1. Compare healthy vs. diseased DNA sequences",
            "2. Find the differences (mutations)",
            "3. Translate to see protein changes",
            "4. Predict effect: silent, missense, or nonsense",
            "5. Look up in disease databases",
            "6. Advise patient or recommend treatment"
        ]
    )
    
    # Slide 10: Meet the Tool
    add_content_slide(
        "DNA Sequence Analyzer",
        [
            "A web app that automates genetic analysis",
            "",
            "INPUT: Two DNA sequences (healthy & mutated)",
            "",
            "PROCESS: Compare and analyze",
            "",
            "OUTPUT: Mutation report with predictions"
        ]
    )
    
    # Slide 11: Demo Preview
    add_content_slide(
        "Demo: What You'll See",
        [
            "✓ Input sequences (paste or upload)",
            "✓ RNA translation (T → U)",
            "✓ Protein translation (codons → amino acids)",
            "✓ Mutation report (type, position, effect)",
            "✓ Visual highlighting of changes",
            "✓ Download as PDF, CSV, or text"
        ]
    )
    
    # Slide 12: Classification Effects
    add_content_slide(
        "Mutation Effects",
        [
            "SILENT: Same amino acid → no effect",
            "",
            "MISSENSE: Different amino acid → might cause problem",
            "",
            "NONSENSE: Creates stop signal → protein too short",
            "",
            "FRAMESHIFT: Insertion/deletion → everything shifts"
        ]
    )
    
    # Slide 13: Technology Stack
    add_content_slide(
        "How It Works: Technology",
        [
            "Language: Python",
            "  — #1 for biology and data science",
            "",
            "Libraries:",
            "  • Biopython — DNA/RNA/protein tools",
            "  • Streamlit — web interface",
            "  • Plotly — data visualization",
            "  • ReportLab — PDF generation"
        ]
    )
    
    # Slide 14: Why Python?
    add_two_column_slide(
        "Why Python?",
        [
            "Easy to Learn",
            "• Readable syntax",
            "• Gentle learning curve",
            "• Fast to prototype"
        ],
        [
            "Powerful for Bio",
            "• Biopython library",
            "• NumPy, Pandas",
            "• Used by Google, biotech"
        ]
    )
    
    # Slide 15: Open Source
    add_content_slide(
        "Open Source & Free",
        [
            "All tools used are free and open-source:",
            "  • Python (free)",
            "  • Biopython (free)",
            "  • Streamlit (free)",
            "",
            "Anyone can build on this",
            "You can download and modify the code"
        ]
    )
    
    # Slide 16: Project Ideas
    add_content_slide(
        "Project Ideas for Students",
        [
            "• Analyze mutations from genetic disease databases",
            "• Compare DNA sequences across species",
            "• Predict protein effects for custom mutations",
            "• Build your own version with new features",
            "• Write research paper on real genetic cases"
        ]
    )
    
    # Slide 17: Skills You Learn
    add_content_slide(
        "Skills You Learn",
        [
            "Biology: Genetics, mutations, protein synthesis",
            "",
            "Computer Science: Python, algorithms, data structures",
            "",
            "Data Science: Analysis, visualization, reporting",
            "",
            "These skills are in HIGH DEMAND"
        ]
    )
    
    # Slide 18: Career Connections
    add_content_slide(
        "Career Paths",
        [
            "• Bioinformatician (combines bio + coding)",
            "• Genetic counselor",
            "• Research scientist",
            "• Biotech engineer",
            "• Pharmaceutical developer",
            "• Software engineer (biology companies)"
        ]
    )
    
    # Slide 19: Key Takeaways
    add_content_slide(
        "Key Takeaways",
        [
            "1. Mutations are everywhere — mostly harmless",
            "2. Some mutations cause diseases",
            "3. Computers help us understand patterns",
            "4. This is real science used by researchers",
            "5. You can learn to build tools like this"
        ]
    )
    
    # Slide 20: How to Access
    add_content_slide(
        "How to Access the Tool",
        [
            "Today: http://localhost:8501",
            "  (on this classroom network)",
            "",
            "Soon: Coming to Streamlit Cloud",
            "  (public, permanent link)",
            "",
            "GitHub: vidyadharg125/dna-sequence-analyzer",
            "  (full source code)"
        ]
    )
    
    # Slide 21: Questions?
    add_title_slide(
        "Questions?",
        "Let's discuss genetics, code, and your ideas!"
    )
    
    # Save presentation
    output_path = "PRESENTATION_DNA_ANALYZER.pptx"
    prs.save(output_path)
    print(f"✓ PowerPoint presentation created: {output_path}")
    return output_path

if __name__ == "__main__":
    create_presentation()
