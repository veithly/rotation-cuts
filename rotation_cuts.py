"""Find square-free cuts in circular sequences, using only item equality."""

from typing import NamedTuple


class Span(NamedTuple):
    """A square starts at each of count consecutive offsets modulo n."""
    period: int
    start: int
    count: int


def square_spans(items):
    """Yield maximal cyclic runs of starts, grouped by increasing period.

    The input must support len and integer indexing. A square is a repetition
    XX with X nonempty and 2*len(X) no larger than one turn of the circle.
    """
    n = len(items)
    for d in range(1, n // 2 + 1):
        equal = [items[i] == items[(i + d) % n] for i in range(n)]
        try:
            barrier = equal.index(False)
        except ValueError:
            yield Span(d, 0, n)
            continue
        run = 0
        for t in range(1, n + 1):
            i = (barrier + t) % n
            if equal[i]:
                run += 1
            else:
                if run >= d:
                    yield Span(d, (i - run) % n, run - d + 1)
                run = 0


def square_free_cuts(items):
    """All offsets i for which the linear rotation beginning at i has no XX.

    For an empty sequence the unique cut is defined to be 0.
    """
    n = len(items)
    if n < 2:
        return [0]
    diff = [0] * (n + 1)
    for d, start, count in square_spans(items):
        length = n - 2 * d + count
        if length >= n:
            return []
        lo = (start + 2 * d) % n
        hi = lo + length
        if hi > n:
            diff[lo] += 1
            diff[n] -= 1
            lo = 0
            hi -= n
        diff[lo] += 1
        diff[hi] -= 1
    cuts = []
    active = 0
    for i in range(n):
        active += diff[i]
        if not active:
            cuts.append(i)
    return cuts
