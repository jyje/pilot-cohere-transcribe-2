"""Word and character error rates for quick comparisons (not a benchmark)."""

import itertools
import unicodedata
from collections.abc import Sequence


def normalize(text: str) -> str:
    """Lowercase, drop punctuation and collapse whitespace."""
    folded = unicodedata.normalize("NFKC", text).lower()
    kept = "".join(" " if unicodedata.category(c).startswith("P") else c for c in folded)
    return " ".join(kept.split())


def edit_distance(a: Sequence, b: Sequence) -> int:
    previous = list(range(len(b) + 1))
    for i, left in enumerate(a, start=1):
        current = [i]
        for j, right in enumerate(b, start=1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (left != right))
            )
        previous = current
    return previous[-1]


def error_rate(reference: Sequence, hypothesis: Sequence) -> float:
    if not reference:
        return 0.0 if not hypothesis else 1.0
    return edit_distance(reference, hypothesis) / len(reference)


def _is_hangul(char: str) -> bool:
    code = ord(char)
    return (0xAC00 <= code <= 0xD7A3) or (0x1100 <= code <= 0x11FF) or (0x3130 <= code <= 0x318F)


def _hangul_boundary(left: str, right: str) -> bool:
    return bool(left and right and (_is_hangul(left[-1]) or _is_hangul(right[0])))


def _can_join_korean(tokens: Sequence[str]) -> bool:
    return all(_hangul_boundary(a, b) for a, b in itertools.pairwise(tokens))


def wer(reference: str, hypothesis: str) -> float:
    return error_rate(normalize(reference).split(), normalize(hypothesis).split())


def wer_ignore_korean_spacing(reference: str, hypothesis: str, max_span: int = 4) -> float:
    """Word error rate that ignores spacing differences touching Hangul characters."""
    ref = normalize(reference).split()
    hyp = normalize(hypothesis).split()
    if not ref:
        return 0.0 if not hyp else 1.0
    if not hyp:
        return 1.0

    m, n = len(ref), len(hyp)
    inf = m + n + 1
    dp = [[inf] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0
    for i in range(1, m + 1):
        dp[i][0] = i
    for j in range(1, n + 1):
        dp[0][j] = j

    for i in range(m + 1):
        for j in range(n + 1):
            base = dp[i][j]
            if base == inf:
                continue
            if i < m:
                dp[i + 1][j] = min(dp[i + 1][j], base + 1)
            if j < n:
                dp[i][j + 1] = min(dp[i][j + 1], base + 1)
            if i < m and j < n:
                cost = 0 if ref[i] == hyp[j] else 1
                dp[i + 1][j + 1] = min(dp[i + 1][j + 1], base + cost)
            # Allow re-spacing across Hangul boundaries without changing non-Hangul spacing rules.
            for r_len in range(1, min(max_span, m - i) + 1):
                r_span = ref[i : i + r_len]
                if not _can_join_korean(r_span):
                    break
                r_joined = "".join(r_span)
                for h_len in range(1, min(max_span, n - j) + 1):
                    if r_len == 1 and h_len == 1:
                        continue
                    h_span = hyp[j : j + h_len]
                    if not _can_join_korean(h_span):
                        break
                    h_joined = "".join(h_span)
                    if r_joined == h_joined:
                        dp[i + r_len][j + h_len] = min(dp[i + r_len][j + h_len], base)
                    elif r_len == 1:
                        dp[i + 1][j + h_len] = min(dp[i + 1][j + h_len], base + 1)
    return dp[m][n] / m


def cer(reference: str, hypothesis: str) -> float:
    """Ignores spaces, which Korean transcripts often place differently."""
    return error_rate(normalize(reference).replace(" ", ""), normalize(hypothesis).replace(" ", ""))
