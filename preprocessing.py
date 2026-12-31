"""Module 1: Text Preprocessing for the Plagiarism Detector.

Handles reading .txt, .pdf, and .docx files, cleaning text with regex,
sentence/word tokenization, stopword removal, and Porter stemming.
"""

import os
import re
from typing import List

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import sent_tokenize, word_tokenize

# Ensure required NLTK resources are available.
for resource_path, resource_name in [
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
]:
    try:
        nltk.data.find(resource_path)
    except LookupError:
        nltk.download(resource_name, quiet=True)

_STOP_WORDS = set(stopwords.words("english"))
_STEMMER = PorterStemmer()


def read_document(source: str) -> str:
    """Read text from a .txt, .pdf, or .docx file, or return raw text.

    Args:
        source: File path or raw text string.

    Returns:
        Extracted document text as a string.
    """
    if not os.path.isfile(source):
        return source

    ext = os.path.splitext(source)[1].lower()

    if ext == ".txt":
        with open(source, "r", encoding="utf-8", errors="ignore") as file:
            return file.read()

    if ext == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(source)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)

    if ext == ".docx":
        from docx import Document

        doc = Document(source)
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)

    raise ValueError(f"Unsupported file format: {ext}. Use .txt, .pdf, or .docx.")


def clean_text(text: str) -> str:
    """Remove HTML tags, non-letter characters, extra spaces, and lowercase.

    Args:
        text: Raw input text.

    Returns:
        Cleaned and lowercased text string.
    """
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text.lower()


def get_sentences(text: str) -> List[str]:
    """Split raw text into original sentences for Module 4 reporting.

    Args:
        text: Raw input text.

    Returns:
        List of original sentences.
    """
    cleaned_html = re.sub(r"<[^>]+>", " ", text)
    cleaned_html = re.sub(r"\s+", " ", cleaned_html).strip()
    if not cleaned_html:
        return []
    return sent_tokenize(cleaned_html)


def preprocess(text: str) -> List[str]:
    """Clean, lowercase, tokenize, remove stopwords, and stem the input text.

    Args:
        text: Raw input text.

    Returns:
        List of stemmed tokens.
    """
    cleaned = clean_text(text)
    tokens = word_tokenize(cleaned)
    filtered = [word for word in tokens if word not in _STOP_WORDS]
    stems = [_STEMMER.stem(word) for word in filtered]
    return stems


if __name__ == "__main__":
    sample = "<p>The Students ARE running to the Library!! </p>"
    print("Sentences:", get_sentences(sample))
    print("Stems:", preprocess(sample))
