"""Module 2: Feature Extraction for the Plagiarism Detector.

Builds unigrams, bigrams, and trigrams from preprocessed stems and computes
shared TF-IDF vectors for two documents using scikit-learn.
"""

from typing import List, Tuple

from nltk.util import ngrams
from sklearn.feature_extraction.text import TfidfVectorizer


def extract_ngrams(tokens: List[str], n: int) -> List[Tuple[str, ...]]:
    """Generate word N-grams of size n from a list of tokens.

    Args:
        tokens: List of preprocessed word stems.
        n: Size of each N-gram (e.g., 1, 2, or 3).

    Returns:
        List of N-gram tuples.
    """
    if n <= 0 or len(tokens) < n:
        return []
    return list(ngrams(tokens, n))


def extract_all_ngrams(tokens: List[str]) -> dict:
    """Extract unigrams, bigrams, and trigrams for a document.

    Args:
        tokens: List of preprocessed word stems.

    Returns:
        Dictionary containing 'unigrams', 'bigrams', and 'trigrams'.
    """
    return {
        "unigrams": extract_ngrams(tokens, 1),
        "bigrams": extract_ngrams(tokens, 2),
        "trigrams": extract_ngrams(tokens, 3),
    }


def compute_tfidf_vectors(tokens_a: List[str], tokens_b: List[str]):
    """Build shared TF-IDF vectors (unigrams and bigrams) for two documents.

    Args:
        tokens_a: Preprocessed stems for document A.
        tokens_b: Preprocessed stems for document B.

    Returns:
        Tuple of (tfidf_matrix, vectorizer) where row 0 is doc A and row 1 is doc B.
    """
    doc_a = " ".join(tokens_a)
    doc_b = " ".join(tokens_b)

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform([doc_a, doc_b])
    return tfidf_matrix, vectorizer


if __name__ == "__main__":
    sample_a = ["student", "read", "book", "librari"]
    sample_b = ["student", "go", "librari", "read", "book"]

    ngrams_a = extract_all_ngrams(sample_a)
    ngrams_b = extract_all_ngrams(sample_b)

    print("Doc A trigrams:", ngrams_a["trigrams"])
    print("Doc B trigrams:", ngrams_b["trigrams"])

    matrix, _ = compute_tfidf_vectors(sample_a, sample_b)
    print("TF-IDF matrix shape:", matrix.shape)
