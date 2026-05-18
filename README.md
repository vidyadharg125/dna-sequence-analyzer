# DNA Sequence Analyzer

A beginner-friendly bioinformatics project built with Python, Biopython, and Streamlit.

## Features

- Accept DNA sequences from text input or FASTA files
- Validate DNA sequences
- Convert DNA to RNA
- Translate RNA to proteins
- Detect mutations (substitution, insertion, deletion)
- Compare healthy vs mutated DNA
- Highlight mutations visually
- Deploy on Streamlit Cloud

## Project Structure

```
DNA Sequence Analyzer/
|-- app.py
|-- requirements.txt
|-- README.md
|-- .streamlit/
|   `-- config.toml
|-- data/
|   |-- sample_healthy.fasta
|   `-- sample_mutated.fasta
|-- src/
|   |-- __init__.py
|   |-- config.py
|   |-- io_utils.py
|   |-- validator.py
|   |-- transcription.py
|   |-- translation.py
|   |-- mutation_detector.py
|   |-- comparator.py
|   |-- visualizer.py
|   `-- models.py
`-- tests/
    |-- test_validator.py
    |-- test_transcription.py
    |-- test_translation.py
    `-- test_mutation_detector.py
```

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

4. Open the URL shown in terminal.

## Streamlit Cloud Deployment

1. Push this folder to a GitHub repository.
2. Sign in to Streamlit Cloud.
3. Create a new app and select the repo.
4. Set the main file to `app.py`.
5. Deploy.

## Recommended Learning Path

1. Start with `src/dna_validator.py` and run tests.
2. Move to transcription and translation modules.
3. Study mutation detection and visual alignment.
4. Explore how `app.py` connects UI to analysis logic.
