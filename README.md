# Text Similarity & Plagiarism Detector

A Python NLP application that compares two documents (`.txt`, `.pdf`, or `.docx`), computes their similarity using **TF-IDF Cosine Similarity** and **Word Trigram Jaccard Similarity**, highlights matched passages, and generates an HTML report and a bar chart.

## Project Structure

- `preprocessing.py` — Module 1: Text reading, regex cleaning, tokenization, stopword removal, and Porter stemming.
- `features.py` — Module 2: Unigram, bigram, and trigram extraction plus shared TF-IDF vectors (`ngram_range=(1, 2)`).
- `similarity.py` — Module 3: Cosine similarity, Jaccard similarity, combined 0–100% score, verdict, and matched passage extraction (≥ 5 consecutive stemmed words).
- `report.py` — Module 4: HTML report generator and matplotlib bar chart (`similarity_chart.png`) with 40% and 70% threshold lines.
- `main.py` — CLI entry point integrating all four modules.
- `tests/` — Five test document pairs (`T1`–`T5`).

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
