# Decision problem and opening evidence

For $N=2^n$ let $f_{n,k}$ accept the truth tables of $n$-input Boolean functions of circuit size at most $n^k$. Fix one positive integer $k$. Use the exact decision slice, the De Morgan basis and the library's gate accounting. The input to the decision circuit is the entire truth table. A fixed threshold is implicit. Its cost is distinct from the size of a witness describing that table.

## Sufficient endpoint

The [CSLib theorem](https://github.com/cslib-community/cslib-frontier/blob/main/CslibFrontier/Computability/MCSP/Magnification.lean) named `P_ne_NP_of_yesSet_pow_hard` uses

```math
\forall c\in\mathbb N_{>0}\quad \exists n\qquad
C(f_{n,k})>2^n c(n+1)^c.
```

The library derives noncontainment of NP in P/poly and then P different from NP. It specializes [McKay, Murray and Williams](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf) to decision and a size-only condition. The lower-bound premise is unproved here. Replacing the outer quantifier by one chosen exponent or choosing a new $k$ for each $c$ loses the stated application.

## Opening evidence

The [local observation test](BASELINE.md) is a candidate obstruction to a particular transfer into a sparse set. It applies to any decoder and does not imply a lower bound for MCSP. The recent Element Distinctness result concerns a different decision bit and one logarithmic exponent. The [literature record](LITERATURE.md) separates those claims. No published lower bound in that record supplies the endpoint above.
