def diagnostic_accuracy(tp, tn, fp, fn):
    """Calculate diagnostic test performance."""
    counts = (tp, tn, fp, fn)
    if any(not isinstance(x, int) or x < 0 for x in counts):
        raise ValueError("Use non-negative integer counts.")

    def percentage(a, b):
        return round(100 * a / b, 2) if b else None

    return {
        "Sensitivity (%)": percentage(tp, tp + fn),
        "Specificity (%)": percentage(tn, tn + fp),
        "PPV (%)": percentage(tp, tp + fp),
        "NPV (%)": percentage(tn, tn + fn),
        "Accuracy (%)": percentage(tp + tn, sum(counts))
    }


if __name__ == "__main__":
    results = diagnostic_accuracy(90, 85, 15, 10)
    for name, value in results.items():
        print(f"{name}: {value}")
