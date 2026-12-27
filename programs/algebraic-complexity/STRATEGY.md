# Two routes to a Boolean conclusion

## All shifts

For nonconstant $f$ on $N$ bits, take rows from $f^{-1}(1)$ and columns from $f^{-1}(0)$. Let $M_{xy}$ be the Hamming distance from $x$ to $y$ and $J$ the all-ones matrix. Nonnegative rank counts nonnegative rank-one summands over the reals. The Boolean result of [Hrubeš](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf) gives

```math
R(f)=\min_{0<\epsilon\le1}\mathrm{rank}_+(M-\epsilon J)
\le O(C(f)+N).
```

The maximum allowed shift is one because some edge of the cube changes the answer. The unshifted matrix has rank at most $2N$ in this measure by summing the two oriented disagreement indicators per bit. For $`0<\eta<\epsilon`$, add $(\epsilon-\eta)J$ to the matrix at $\epsilon$ to obtain the matrix at $\eta$. Thus a low rank at one shift persists at smaller shifts up to one extra summand. A lower bound at a single fixed shift need not persist.

If examining the [magnification target](../hardness-magnification/STATE.md), require **one fixed** $k$ and an unbounded excess over every $N(\log N)^c$ budget on appropriate lengths, uniformly in the shift. That would imply the lower-bound premise there. Rank and circuit size must use the same $N$, including any padding. This is a sufficient test, with no evidence yet that the ranks grow that fast.

## Formal route

Specify the field, coefficient and witness map, formal degree and Boolean domain. Compile an arbitrary small decision circuit, then charge conversion to the hard formal representative. If cost depends on an encoding-specific property, state a restricted theorem. To reach arbitrary circuits prove a bound on the best equivalent implementation or require every efficient realization to obey the property. Test the transformation $x\mapsto x^{2^t}$, which leaves all Boolean values unchanged, and the [context replay](control.py).

## Verification

For a paper using formal Lean artifacts, compare the quantified theorem type against the intended statement. Record the library revision, axioms and omitted steps. A type match does not verify an additional projection. A peer may adopt only the checked implication with its hypotheses.
