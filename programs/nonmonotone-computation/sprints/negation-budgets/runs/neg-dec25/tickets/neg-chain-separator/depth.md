# Polynomial depth above all the pinned gates

For every sufficiently large $`N=4^j`$ there is one linear-size source with guard $`C_j`$ and linear-size positive answer as in [the construction](source.md) for which the following hold simultaneously. Logs are binary. Set $`p=\lfloor n^{1/126}/2\rfloor=\Theta(N^{1/756})`$, using the construction's $`n=\Theta(N^{1/6})`$.

| New positive computation over the library | Necessary resources |
|---|---|
| Binary AND and OR, arbitrary size | Additional depth $`\Omega(p\log N)`$ |
| Formula with arbitrary sharing confined to the library | $`2^{\Omega(p\log N)}`$ leaf occurrences |
| Arbitrary fan-in AND and OR, depth $d$, size $S$ including distinct selected inputs | $`(d+1)\log(2+S)=\Omega(p\log N)`$ |
| Nonnegative weighted threshold gates, depth $d$, size $S$ as above | $`(d+1)\log^2(2+S)=\Omega(p\log N)`$ |

The library includes independent raw-input pinnings of every gate in either frozen branch and in the guard, and their positive duals. Count only the work **above** these signals in the lower bounds. In particular any fixed positive AND/OR depth costs $`N^{\Omega(p)}`$ even with arbitrary fan-in, both root types and source-specific selection. Polynomial size requires $`\Omega(p)`$ extra levels. Linear gate count suffices with $`O(p)`$ unbounded fan-in levels or $`O(p\log N)`$ binary levels. The first two bounds and the polynomial-size depth bound for AND and OR are tight up to constant factors in depth or log size.

## The parameter supplied by Raz and McKenzie

Use [Raz and McKenzie, FOCS 1997, Sections 3.4–3.5, Proposition 3.7 and Corollary 3.9](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/RazMcKenzie_1999_focs.pdf#page=5). This established external theorem gives binary monotone depth $`\Theta(p\log m)`$ for PYRAMID-GEN with height $p$ and $`m\ge p^{40}`$ elements per position. It gives a lower bound even allowing unlimited size. Use

```math
m=\lfloor n^{40/126}\rfloor,\qquad
\ell=2+m\binom{p+1}{2}.
```

Then $`m\ge p^{40}`$, $`\log m=\Theta(\log N)`$ and $`\ell^3\le n`$ eventually. Take this function on $`\ell^3`$ independent triple bits as $H$ and ignore any additional inputs up to $n$. Substitution of constants for ignored bits recovers the original lower bound.

For clarity, use a triangular array with $i$ positions at level $i$ for $`1\le i\le p`$. The elements consist of a source, a target and $m$ elements at each position. Starting with the source, an enabled triple generates its third element if both predecessors are generated. Use only source-source triples to bottom elements, triples from the two adjacent children of a position to that position in left-to-right order, and triples from two top elements to the target. A legal triple gives a three-way product of its bit and the predecessor flags. OR the products for each consequent, evaluating from bottom to top. The output is the target flag. The nonconstant circuit uses at most $`3\ell^3`$ binary gates, with unbounded fan-in depth at most $`2(p+1)`$ and binary depth $`O(p\log m)`$ by balancing each OR. The same computation on the **unmodified** row outputs $z$ in (2) of [the source](source.md#positive-implementation) gives the stated upper bounds with the full gate charge. The lookup tests, validation, masks and outer expression use a constant number of unbounded fan-in layers or $`O(\log N)`$ binary depth. Unfold the resulting binary circuit for the formula upper bound.

## Why the bounds transfer

First prove the formula lower bound. Let $T$ count leaves after any unbounded ANDs and ORs in the assembly have been changed to binary trees. This does not increase leaf count. Suppose $`T\le n^p`$, since otherwise the bound holds. Put $`a=3p`$. Then $`t\le T`$ in [the transfer](transfer.md) and

```math
\delta(t,3p)\le n^p 2^{1-\sqrt n/2}+(2r+2)n^{-2p}=o(1).
```

The resulting monotone formula for $H$ has at most $`T\cdot O(N^2+(3p+1)2^{3p})`$ leaves. A positive formula with $M$ leaves can be balanced to binary depth $`O(\log(2M))`$. In a binary formula take a subtree with between one and two thirds of the leaves by descending through a larger child. If its context is $K$ and subtree is $Q$, use $`K(0)\lor(Q\land K(1))`$ and simplify constants in both contexts. All recursive arguments have at most two thirds of the old leaves. This is also the [balancing step used for the guard family](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/balanced.md#equivalence).

Consequently $`\log(2T)+O(\log N+p)=\Omega(p\log N)`$. The additive term is lower order, proving the claim. Unfolding a binary DAG of depth $d$ gives at most $`2^d`$ leaves. For arbitrary fan-in remove repeated wires and unfold to at most $`(2+S)^{d+1}`$ leaves. This proves the first three rows without assuming that the cheap source cannot share.

For the last row use [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). A nonnegative weighted threshold on $s$ variables has a polynomial-size positive circuit of unbounded fan-in depth $`O(\log(2+s))`$. Real weights introduce no extra assumption here. The two finite classes have a strict gap in score for a nonconstant threshold, so rational nonnegative approximations and scaling suffice. Merge repeated inputs by adding weights. Balancing each gate gives binary depth $`O(\log^2(2+S))`$ per vote, with polynomial size. Apply the first row.

In particular the [distribution criterion for child duties](https://github.com/amcnamara/research-complexity/blob/c892f3993f596804e01648a8a6d8ca87c267baa8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-internal/votes.md#the-distribution-test) cannot have polynomially many states and polylogarithmic height on every linear-size easy source. Each successful state gives one such vote on the outputs of its children. This comparison permits arbitrary overlapping domains and reusing a state at any number of parents. The number of distinct selected terminals is included. No claim here rules out polynomially many states with unrestricted height.

## Randomization

All lower bounds also apply to distributions over assemblies with the stated per-draw caps and any fixed pointwise advantage on both sides. Take independent samples and a fixed odd majority large enough to make error at most $`1/8`$. Repeatedly take majorities of three independent copies. An error $z$ becomes at most $`3z^2`$, so $`O(\log N)`$ further rounds suffice for error below $`2^{-N}`$. A union bound fixes a single correct assembly. Use the positive formula $`(x\land y)\lor((x\lor y)\land z)`$ for each majority of three, keeping the same draws at duplicated occurrences. This adds $`O(\log N)`$ binary depth or a polynomial factor in formula size. To apply the depth bounds with arbitrary fan-in, first unfold each draw, or convert each vote to a binary circuit and then unfold. Thus the loss in log formula size is only $`O(\log N)`$, absorbed since $p$ diverges.

These are restrictions on building on a specified library. In particular a polynomial binary depth lower bound does not imply a superpolynomial total size lower bound. Here (2) is a linear-size positive implementation of the very same function.
