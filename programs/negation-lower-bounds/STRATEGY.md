# Preserving hardness

## Where independent copies stop

If a proposed argument needs $2^q$ disjoint blocks each of $b$ independent input bits, then $b\le n/2^q$. At $q=\lceil\log n\rceil-c$ this leaves at most $2^c$ bits. Even at $q\ge\log n-\log\log n-C$ the block has at most $2^C\log n$ bits. A monotone truth table there has a positive DNF of size at most $O(1+b2^b)$, polynomial in $n$ for fixed $C$. An argument that needs a superpolynomial monotone lower bound **on just that block** cannot succeed in either range. This counting test leaves collective lower bounds open. See the [disjoint-copy comparison](../../metrics/2026-12-25-circuits/README.md).

## What to test instead

1. Freeze a single output and the ambient length. Record a projection with its surviving independent variables and one assignment for every shared bit. Disallow contradictory substitutions across branches.
2. Quantify over an arbitrary first monotone signal. Account for later signals that depend on its value. A recurrence must preserve the right target or state the new one and the loss.
3. Try each claimed obstruction on an efficiently computable increasing control and on the full K3 family. Explain which premise distinguishes them. If the proof uses only a disjoint part, calculate the ceiling above.
4. Price the whole directed acyclic circuit. Record whichever of input loss, size growth, quantifier order or a hidden restriction first defeats the argument. A failure of one extraction is evidence about that method only.
