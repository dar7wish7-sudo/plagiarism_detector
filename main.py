"""Main entry point for the Text Similarity & Plagiarism Detector.

Usage:
    python main.py docA.txt docB.txt
    python main.py --run-tests
"""

import argparse
import os
from typing import Dict, List

from features import compute_tfidf_vectors, extract_all_ngrams
from preprocessing import get_sentences, preprocess, read_document
from report import generate_html_report, save_bar_chart
from similarity import (
    compute_cosine_similarity,
    compute_jaccard_similarity,
    compute_overall_score,
    find_matching_passages,
)


def compare_documents(file_a: str, file_b: str) -> Dict:
    """Run all four NLP modules on two documents and return the results.

    Args:
        file_a: Path to document A (or raw text).
        file_b: Path to document B (or raw text).

    Returns:
        Dictionary containing similarity metrics, verdict, and matched passages.
    """
    raw_a = read_document(file_a)
    raw_b = read_document(file_b)

    sentences_a = get_sentences(raw_a)
    sentences_b = get_sentences(raw_b)

    tokens_a = preprocess(raw_a)
    tokens_b = preprocess(raw_b)

    ngrams_a = extract_all_ngrams(tokens_a)
    ngrams_b = extract_all_ngrams(tokens_b)

    tfidf_matrix, _ = compute_tfidf_vectors(tokens_a, tokens_b)

    cosine = compute_cosine_similarity(tfidf_matrix)
    jaccard = compute_jaccard_similarity(
        ngrams_a["trigrams"],
        ngrams_b["trigrams"],
    )
    score, verdict = compute_overall_score(cosine, jaccard)

    passages = find_matching_passages(
        ngrams_a["trigrams"],
        ngrams_b["trigrams"],
        sentences_a,
        sentences_b,
        min_words=5,
    )

    return {
        "file_a": file_a,
        "file_b": file_b,
        "cosine": cosine,
        "jaccard": jaccard,
        "score": score,
        "verdict": verdict,
        "passages": passages,
        "tfidf_shape": tfidf_matrix.shape,
    }


def run_test_suite(tests_dir: str = "tests") -> None:
    """Compare all 5 test pairs in tests/ and generate the summary bar chart.

    Args:
        tests_dir: Directory containing T1-T5 document pairs.
    """
    pairs = [
        ("T1 Identical", "t1_a.txt", "t1_b.txt"),
        ("T2 Word Forms", "t2_a.txt", "t2_b.txt"),
        ("T3 Reordered", "t3_a.txt", "t3_b.txt"),
        ("T4 Half Copied", "t4_a.txt", "t4_b.txt"),
        ("T5 Unrelated", "t5_a.txt", "t5_b.txt"),
    ]

    labels: List[str] = []
    scores: List[float] = []

    print("\n=== Running 5 Test Pairs ===")
    print(f"{'Pair':<16} {'Cosine':>8} {'Jaccard':>8} {'Score':>8} {'Verdict':>10}")
    print("-" * 54)

    for label, name_a, name_b in pairs:
        path_a = os.path.join(tests_dir, name_a)
        path_b = os.path.join(tests_dir, name_b)
        if not (os.path.isfile(path_a) and os.path.isfile(path_b)):
            print(f"{label:<16} MISSING ({name_a}, {name_b})")
            continue

        result = compare_documents(path_a, path_b)
        labels.append(label)
        scores.append(result["score"])

        print(
            f"{label:<16} {result['cosine']:>8.2f} {result['jaccard']:>8.2f} "
            f"{result['score']:>7.1f}% {result['verdict']:>10}"
        )

    if labels:
        chart_path = save_bar_chart(
            labels,
            scores,
            output_path="similarity_chart.png",
            title="Plagiarism Detection Scores Across 5 Test Pairs",
        )
        print(f"\nChart saved to: {chart_path}")


def main() -> None:
    """Parse command-line arguments and execute plagiarism detection."""
    parser = argparse.ArgumentParser(
        description="Text Similarity & Plagiarism Detector"
    )
    parser.add_argument("doc_a", nargs="?", help="Path to the first document.")
    parser.add_argument("doc_b", nargs="?", help="Path to the second document.")
    parser.add_argument(
        "--run-tests",
        action="store_true",
        help="Run all 5 test pairs in tests/ and save similarity_chart.png.",
    )
    args = parser.parse_args()

    if args.run_tests:
        run_test_suite()
        return

    if not args.doc_a or not args.doc_b:
        parser.error("Please provide two documents or use --run-tests.")

    result = compare_documents(args.doc_a, args.doc_b)

    chart_path = save_bar_chart(
        ["Compared Pair"],
        [result["score"]],
        output_path="similarity_chart.png",
        title=f"{os.path.basename(args.doc_a)} vs {os.path.basename(args.doc_b)}",
    )
    report_path = generate_html_report(
        file_a=args.doc_a,
        file_b=args.doc_b,
        cosine=result["cosine"],
        jaccard=result["jaccard"],
        score=result["score"],
        verdict=result["verdict"],
        passages=result["passages"],
        output_path="report.html",
        chart_path=chart_path,
    )

    print(f"\nComparison: {args.doc_a} vs {args.doc_b}")
    print(f"TF-IDF matrix shape: {result['tfidf_shape']}")
    print(f"Cosine similarity : {result['cosine']:.2f}")
    print(f"Jaccard similarity: {result['jaccard']:.2f}")
    print(f"Overall score     : {result['score']:.1f}% ({result['verdict']})")
    print(f"Matched passages  : {len(result['passages'])}")
    print(f"HTML report saved : {report_path}")
    print(f"Chart saved       : {chart_path}")


if __name__ == "__main__":
    main()
