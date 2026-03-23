def compare_variants(score_a: float, score_b: float) -> dict[str, float | str]:
    winner = "A" if score_a >= score_b else "B"
    delta = round(abs(score_a - score_b), 2)
    return {"winner": winner, "delta": delta}
