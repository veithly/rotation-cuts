# Rotation cuts

Find every way to cut a ring of symbols into a line without adjacent copies
of any nonempty block. The symbols need equality but do not need ordering or
hashing. Python 3.9+, standard library only. MIT licensed.

    >>> from rotation_cuts import square_free_cuts, square_spans
    >>> square_free_cuts('abca')
    [0]
    >>> square_free_cuts('abc')
    [0, 1, 2]
    >>> list(square_spans('abcabc'))
    [Span(period=3, start=0, count=6)]
    >>> square_free_cuts('abcabc')
    []
    >>> square_free_cuts('')
    [0]

Offsets are zero based. A cut at i starts with item i. A span represents
count consecutive starting offsets, taken modulo the word length. The two
copies may share a seam, but together cannot exceed one turn of the ring.

## How it works

Compare the ring against its rotation by each candidate period d. A run of
L consecutive equalities contributes max(0, L - d + 1) square starts. If
all comparisons agree, all offsets are starts. One square at s invalidates
the linear rotations starting in the inclusive cyclic interval from
s + 2d - n through s. A run of c consecutive starts invalidates a single
cyclic interval of length min(n, n - 2d + c). A difference array merges
those intervals. The result takes quadratic time and linear auxiliary
space under constant-time indexing and comparison.

## Verification

Run `python -m unittest -v` and `python -m doctest README.md`. The tests
compare both APIs with direct slice checks on every ternary word through
length seven, plus boundary cases and non-hashable symbols.
