from itertools import product
from unittest import TestCase, main
from rotation_cuts import Span, square_free_cuts, square_spans


def brute_hits(seq):
    n, seq2 = len(seq), seq + seq
    return {(d, i) for d in range(1, n // 2 + 1) for i in range(n)
            if seq2[i:i+d] == seq2[i+d:i+2*d]}


def brute_cuts(seq):
    n = len(seq)
    out = []
    for r in range(n or 1):
        x = seq[r:] + seq[:r]
        if all(x[i:i+d] != x[i+d:i+2*d]
               for d in range(1, n // 2 + 1) for i in range(n-2*d+1)):
            out.append(r)
    return out


class Check(TestCase):
    def compare(self, seq):
        n = len(seq)
        spans = list(square_spans(seq))
        hits = [(d, (start+j) % n) for d, start, count in spans
                for j in range(count)]
        exp = brute_hits(seq)
        self.assertEqual(set(hits), exp)
        self.assertEqual(len(hits), len(exp))
        for d, start, count in spans:
            if count != n:
                self.assertNotIn((d, (start-1) % n), exp)
                self.assertNotIn((d, (start+count) % n), exp)
        self.assertEqual(square_free_cuts(seq), brute_cuts(seq))

    def test_empty(self):
        self.compare(())
        self.compare("a")

    def test_seam(self):
        self.compare("baacbcb")
        self.assertEqual(square_free_cuts("abca"), [0])

    def test_repeated(self):
        self.assertEqual(list(square_spans("xxxx")), [Span(1,0,4), Span(2,0,4)])
        self.compare("xyxyxyx")

    def test_full_turn(self):
        self.compare("abcabc")
        self.assertEqual(square_free_cuts("abcabc"), [])

    def test_unhashable(self):
        self.compare([[1], [3], [3], [4], [2]])

    def test_exhaustive(self):
        for n in range(8):
            for w in product("abc", repeat=n):
                self.compare(w)


if __name__ == "__main__":
    main()
