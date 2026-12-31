"""Module 3: Similarity Computation for the Plagiarism Detector.

Computes Cosine similarity on TF-IDF vectors, Jaccard similarity on word
trigrams, the combined 0-100% score, the verdict, and matching passages of
at least 5 consecutive stemmed words along with their original sentences.
"""

from typing import Dict, List, Set, Tuple

from sklearn.metrics.pairwise import cosine_similarity

from preprocessing import preprocess


def compute_cosine_similarity(tfidf_matrix) -> float:
    """Compute cosine similarity between row 0 (doc A) and row 1 (doc B).

    Args:
        tfidf_matrix: Shared TF-IDF matrix of shape (2, n_features).

    Returns:
        Cosine similarity score between 0.0 and 1.0.
    """
    score = float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0])
    return max(0.0, min(1.0, score))


def compute_jaccard_similarity(
    trigrams_a: List[Tuple[str, ...]],
    trigrams_b: List[Tuple[str, ...]],
) -> float:
    """Compute Jaccard similarity between two documents' word trigrams.

    Args:
        trigrams_a: List of trigrams from document A.
        trigrams_b: List of trigrams from document B.

    Returns:
        Jaccard similarity score between 0.0 and 1.0.
    """
    set_a: Set[Tuple[str, ...]] = set(trigrams_a)
    set_b: Set[Tuple[str, ...]] = set(trigrams_b)
    union = set_a | set_b
    if not union:
        return 0.0
    return len(set_a & set_b) / len(union)


def compute_overall_score(cosine: float, jaccard: float) -> Tuple[float, str]:
    """Compute the combined percentage score and plagiarism verdict.

    Args:
        cosine: Cosine similarity between 0.0 and 1.0.
        jaccard: Jaccard similarity between 0.0 and 1.0.

    Returns:
        Tuple of (score_percent rounded to 1 decimal, verdict label).
    """
    score = round((0.5 * cosine + 0.5 * jaccard) * 100, 1)
    if score >= 70.0:
        verdict = "High"
    elif score >= 40.0:
        verdict = "Medium"
    else:
        verdict = "Low"
    return score, verdict


def _find_best_sentence(
    passage_tokens: List[str],
    sentences: List[str],
) -> str:
    """Find the original sentence with the highest stem overlap with a passage.

    Args:
        passage_tokens: List of stemmed tokens forming the matched passage.
        sentences: List of original sentences from a document.

    Returns:
        The best-matching original sentence, or an empty string if none exist.
    """
    if not sentences:
        return ""

    passage_set = set(passage_tokens)
    best_sentence = ""
    best_overlap = 0

    for sentence in sentences:
        sent_tokens = set(preprocess(sentence))
        overlap = len(passage_set & sent_tokens)
        if overlap > best_overlap:
            best_overlap = overlap
            best_sentence = sentence

    return best_sentence


def find_matching_passages(
    trigrams_a: List[Tuple[str, ...]],
    trigrams_b: List[Tuple[str, ...]],
    sentences_a: List[str],
    sentences_b: List[str],
    min_words: int = 5,
) -> List[Dict[str, str]]:
    """Merge consecutive shared trigrams in doc A into matched passages.

    Keeps passages with at least min_words stems and maps each passage back
    to its closest original sentence in both documents.

    Args:
        trigrams_a: Ordered trigrams from document A.
        trigrams_b: Ordered trigrams from document B.
        sentences_a: Original sentences from document A.
        sentences_b: Original sentences from document B.
        min_words: Minimum number of words required to keep a passage.

    Returns:
        List of dictionaries with 'passage', 'sentence_a', and 'sentence_b'.
    """
    shared = set(trigrams_a) & set(trigrams_b)
    if not shared:
        return []

    raw_passages: List[List[str]] = []
    current: List[str] = []

    for tri in trigrams_a:
        if tri in shared:
            if not current:
                current = list(tri)
            else:
                current.append(tri[-1])
        else:
            if len(current) >= min_words:
                raw_passages.append(current)
            current = []

    if len(current) >= min_words:
        raw_passages.append(current)

    seen_passages: Set[str] = set()
    results: List[Dict[str, str]] = []

    for tokens in raw_passages:
        passage_text = " ".join(tokens)
        if passage_text in seen_passages:
            continue
        seen_passages.add(passage_text)

        results.append(
            {
                "passage": passage_text,
                "sentence_a": _find_best_sentence(tokens, sentences_a),
                "sentence_b": _find_best_sentence(tokens, sentences_b),
            }
        )

    return results


if __name__ == "__main__":
    from features import compute_tfidf_vectors, extract_ngrams
    from preprocessing import get_sentences

    text = "The students went to the library to read new books about machine learning."
    tokens = preprocess(text)
    trigrams = extract_ngrams(tokens, 3)
    matrix, _ = compute_tfidf_vectors(tokens, tokens)

    cos = compute_cosine_similarity(matrix)
    jac = compute_jaccard_similarity(trigrams, trigrams)
    score, verdict = compute_overall_score(cos, jac)
    sentences = get_sentences(text)
    passages = find_matching_passages(trigrams, trigrams, sentences, sentences)

    print(f"Cosine: {cos:.2f}, Jaccard: {jac:.2f}, Score: {score}%, Verdict: {verdict}")
    print(f"Matched passages: {len(passages)}")
    for item in passages:
        print(" ->", item["passage"])
