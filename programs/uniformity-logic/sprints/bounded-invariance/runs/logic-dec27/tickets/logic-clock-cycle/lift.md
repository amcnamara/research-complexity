# A return test using only short segments and three colors

CLOCK · [clock obligation](../../../../../../OBLIGATIONS.md) · original trigger $g=2$

**Criterion.** There are two permutation matrices of orders $b$ and $3b$ with $`b=\Theta(4^n/n)`$. Their construction uses segments of at most $n$ physical moves, with no seed or return time as input. A quotient of their characteristic determinants stays bounded away from zero along a subsequence exactly when some **fixed** cache yields infinitely many eligible lengths for the given binary verifier. There is also a version using only consistency of linear equations over three elements. The same construction works with both [alternate triggers](cuts.md).

## Entries from one overlap

Use the completed permutation $F$ and increment digits in [the cut proof](cuts.md), including the fixed all-zero queue. Let $B$ be [the selected set](marks.md) and $`b=|B|`$. The score test always uses digit two, even when testing another trigger. Put $`M=4^n`$.

For selected $u,v$ draw an edge with duration $d$, $`1\le d\le n`$, precisely under the following conditions.

1. The suffix of $u$ of length $n-d$ is the prefix of $v$ of that length. Glue to obtain one word $w$ of length $n+d$.
2. At offsets $`0\le i\lt d`$, digit $`w_{i+n}`$ equals $`w_i`$ plus one modulo four if the last nonzero digit strictly between the two is $g$, and equals $`w_i`$ otherwise. An entirely zero middle leaves the digit unchanged.
3. None of the windows of length $n$ at offsets one through $d-1$ belongs to $B$.

Give this edge label $`e(u)`$ equal to the count of digit $g$ in the final $d$ digits of $w$ modulo three. Write $`d(u)=d`$. All the tests are on a single word of length at most $2n$. The second test includes the completed exit edge exactly as in $F$.

The [coverage proof](marks.md) and determinism give exactly one outgoing edge. One can generate it by successive comparisons on the actual queue until the first selected window. Each cycle of $F$ contributes one cycle on the selected states in order. Hence the endpoint map $T$ is a permutation of $B$. On each cycle the durations sum to its physical length. The sum of its labels modulo three counts all trigger emissions, including those at the last move of a block.

## A test without timing weights

Define $U$ as the matrix with a one in column $T(u)$ of row $u$ and zeros elsewhere. On three copies define $V$ by the permutation

```math
(u,a)\longmapsto (T(u),a+e(u)\bmod3).
```

By the [digit sum identity](cuts.md), all cycles except one have total label zero. Write $s$ for the number of states in the exceptional cycle on $B$ and put $q=s/b$. Its total label is one. Its physical length $L$ equals $`J_n+1`$ for the original trigger.

A neutral cycle of size $k$ gives three copies of size $k$ in $V$. The exceptional cycle gives one of size $3s$. A cycle of size $k$ contributes $`1-z^k`$ to $`\det(I-zU)`$ by expanding on its rows. Therefore for $`0\lt z\lt1`$,

```math
\frac{\det(I-zU)^3}{\det(I-zV)}
=\frac{(1-z^s)^3}{1-z^{3s}}
=\frac{(1-z^s)^2}{1+z^s+z^{2s}} .
\qquad (1)
```

Take $`z=1-1/b`$ and denote the left side by $`R_n`$. Then

```math
\frac{q^2}{12}\le R_n\le q^2.
```

Indeed $`1-z^s\le s/b`$ and $`z^{-s}\ge1+s/b`$ by the binomial inequality, so $`1-z^s\ge q/(1+q)\ge q/2`$. The denominator on the right of (1) lies between one and three. The two-sided [density transfer](marks.md) now gives absolute positive constants $c,C$ with

```math
cR_n\le (J_n+1)/4^n\le C\sqrt{R_n} .
\qquad (2)
```

In particular a positive upper limit of the **unweighted** determinant quotient is necessary and sufficient. A large cycle in some other component cancels exactly. The estimate would be unsupported with just a small hitting set and a bound on the longest wait between visits.

Equivalently let $D$ be the map $`f\mapsto(f(T(u))-f(u))_{u\in B}`$ over $`\mathbb F_3`$. Test the fraction of coordinates $v$ for which the vector $`e-\mathbf 1_{\{v\}}`$ lies in its image. That fraction is exactly $q$. Indeed a difference sums to zero on each cycle, and conversely one may prescribe the value at a starting point of each cycle and sum the differences around it. Subtracting a unit at $v$ repairs all sums exactly on the exceptional cycle. This test needs neither a real determinant nor a search for the longest cycle. For example, a proof that a fixed positive fraction of the unit corrections work for infinitely many widths would suffice.

## Exact elapsed time

There is a separate finite test including the actual durations. Replace the one on each outgoing edge in both matrices by $`z^{d(u)}`$, giving $`U(z),V(z)`$. Put

```math
W_n(z)=\frac{\det(I-U(z))^3}{\det(I-V(z))}.
```

A weighted cycle contributes one minus the product of its edge weights. The same factorization gives

```math
W_n(z)=f(z^L),\qquad f(t)=\frac{(1-t)^2}{1+t+t^2} .
\qquad (3)
```

This compression admits a block elimination proof. Start from the full single-step matrix with weight $z$ per move. On the unselected states the restricted transition matrix is nilpotent of index at most $n$ because there cannot be that many consecutive unselected moves. In $I$ minus the full matrix the corresponding diagonal block has determinant one. Its inverse is the finite geometric sum. Eliminating the unselected rows and columns leaves $`I-U(z)`$, since the surviving terms are precisely paths between selected words with no internal selected word. The three-copy version retains the sum of labels along each such path and leaves $`I-V(z)`$.

For a cache of $`0\le k\le n-2`$ letters let $`H=4^{n-k-1}-n+1`$. If $`H\le0`$ the raw word always passes. Otherwise the unit test at this width for any fixed $`0\lt z\lt1`$ is exactly

```math
W_n(z)\ge f(z^H).
```

This follows because $f$ strictly decreases on the open unit interval and the [whole-word test](cuts.md) is $`L\ge H`$. The subtraction of the closing move distinguishes $L$ from the accepting move count.

## Scope and checks

The entry rules, the determinant and the linear tests give mathematical criteria. Matrix orders still grow exponentially. No speed improvement over following a trajectory is claimed. In particular cancellation by itself proves no positive lower bound. With either of the two other triggers the quotient in (1) at the specified evaluation tends to zero by the [two single-path bounds](cuts.md).

Run `python3 -B lift.py` here with [cuts.py](cuts.py). [The check](lift.py) forms the selected graph and the actual three-copy permutation for each trigger at widths two through eight. It compares both multisets of cycle factors after cross multiplication, weighted and unweighted, with a separate physical traversal from the seed. This checks the product identities exactly without numerical determinants. Through width seven the selection convention takes all words. At width eight it takes 48,796 of 65,536. The maximum duration is six for each trigger. For digit two the exceptional cycle has 32,310 selected positions and 45,013 physical moves. The matrix arguments are hand proofs.
