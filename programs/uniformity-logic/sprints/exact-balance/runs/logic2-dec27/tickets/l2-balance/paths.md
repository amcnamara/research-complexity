# One excess vote already defeats replacement

BALANCE · [Realization obligation](../../../../../../OBLIGATIONS.md) · hand proof

Fix an integer $`h\ge1`$. There is a fixed ordinary two-variable sentence on simple undirected graphs with a singleton $F$ whose minimum distance from half at every size $`n=2h(2k+1)`$, $`k\ge1`$, is **exactly** $h$ successes. Both signs are attainable. Even allowing a completely different simple subcubic graph on the same vertices cannot restore balance.

* For $h=1$ this is one excess success, or a difference of two between successes and failures. No smaller positive discrepancy is possible at even size.
* For $h=2$ a whole extra pair of successes is necessary and sufficient in this family. More generally each $h$ fixes the sentence before $k$ varies. The example with $h=1$ alone defeats every allowance of at least one success.

The ticket prediction concerned isolated edges. The extension uses paths, so the maximum degree of the two examples is at most two. The lower bound applies to all simple graphs. We keep the input size fixed and change only the edges when comparing witnesses. Zero is rejected separately.

## A two-name test

Accept the marking exactly when it belongs to a component isomorphic to the path on $2h$ vertices. For $h=1$ require the neighbourhood of $F$ to be a singleton whose neighbourhood is $F$. More generally, for a unary expression $U$ use

```math
N(U)(x)=\exists y\,(E(x,y)\land U(y)),\qquad
\mathit{One}(U)=(\exists x\,U(x))\land
\forall x\forall y\,((U(x)\land U(y))\to x=y).
```

Expand each unary expression by rebinding the other name locally. Equality of two unary sets is a universal biconditional. Distances from the marked point have unary layers, obtained by taking neighbours and subtracting all earlier layers, starting with $F$.

Try a distance from $h$ to $2h-1$ in a finite disjunction. Require that layer to be a singleton $`U_0`$. Take $`U_1=N(U_0)`$ and then $`U_{i+1}=N(U_i)\setminus U_{i-1}`$ up to $`U_{2h-1}`$. Require pairwise disjoint singletons throughout, the mark in their union, and the neighbourhood of each to equal precisely the union of its predecessor and successor, omitting missing terms. These are textual abbreviations of a finite formula using just $x,y$.

Acceptance forces an entire path with no exits. Conversely every marked vertex of an even path has a unique farther endpoint since its two endpoint distances sum to the odd number $2h-1$. This includes a mark at an endpoint. The farther endpoint supplies the indicated layer, and the scan verifies the path.

## One graph and one capped vector

Every component of the specified kind contributes all $2h$ successes. All other components contribute zero. In particular the overlap among the $2h$ rooted descriptions is compulsory. With $b$ successes the distance to half is at least $h$ by divisibility. At the claimed sizes the following two disjoint unions attain the bound.

| Path copies | Isolates | $b-n/2$ |
|---|---|---|
| $k$ | $2h(k+1)$ | $-h$ |
| $k+1$ | $2hk$ | $+h$ |

For **any** fixed radius and positive truncation threshold $T$, take $`k\ge T`$. The two unmarked histograms capped coordinatewise at $T$ now agree. Each present type occurs at least $T$ times, and every other type is absent. This also works for any fixed finite list of radii and thresholds, and for the capped isolate and nonisolate totals. These are unmarked global statistics. No equality of the diagrams with an arbitrary vertex marked is assumed.

Even the midpoint of the two *uncapped* rooted histograms is integral. Reversal pairs all positions on the even path, and the isolate counts are even. The midpoint passes every linear equality and weak inequality common to the examples, including total size. At a radius seeing whole components it additionally gives equal numbers of the two signs. Yet its half count is unrealizable. At a radius of at least $2h$ the path endpoint type alone would have the odd count $2k+1$. Averaging counts loses the pairing imposed by overlapping views. This does not challenge tests that impose integrality on the **number of components**.

For comparison, in this saturated profile at radius at least $2h$ and $`n\ge4hT`$, exact replacement exists precisely when $`4h\mid n`$. Necessity follows on every graph. For sufficiency take $`n/(4h)`$ paths and $n/2$ isolates. This reconstructs the same capped entries. The size check takes one pass on unary input with fixed modulus. Writing the examples uses a linear number of vertex and edge records with $`O(\log(n+2))`$ bits per index. All claims concern existence, with no bound on the number of edits.

## What the earlier results control

The [inclusive slack review](https://github.com/amcnamara/research-complexity/blob/43c2bfe688e7d83df62f2b623a7569ebb86c2e78/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-slack/review.md) compares existence **through** a unary bound with bounded order disagreement. Its forward construction extracts some legal side at most the budgeted side. At our failing sizes even the smaller size $4hk$ has an exact witness. The inclusive bit cannot detect the obstruction.

The [sublinear minority review](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) treats exact size with at least $`f(n)=o(n)`$ starts of each sign, for a polynomial-time unary threshold. Its sufficient room for $a$ designated starts of each sign is $`n\ge 2Ba+5`$, with $`B=\sum_{i=0}^{q+1}3^i`$ at rank $q$. At $`a=n/2-h`$ this fails eventually. The two examples do have both minorities for all sufficiently large $k$. An [earlier private-leaf example](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/balance.md) bounded success by one third. Here the shortfall can be the smallest positive one.

The capped counts use the convention of [Dawar and Kopczyński, Theorem 5.1](https://lmcs.episciences.org/4050/pdf#page=12). Locality concerns evaluation on structures. It does not assert every integral average is a structure. The periodic answer here is compatible with the semilinearity of ordinary counting spectra in [Kopczyński and Tan, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4). This is an elementary control, with no priority or decision lower bound claimed.

Run `python3 -B paths.py` here. The unary operations agreed with independent component and degree checks on all 33,867 labelled simple graphs of orders one through six for $h=1,2,3$. At order six and $h=1$ the subcubic graphs gave success counts $0,2,4,6$. Eighteen larger pairs of path unions tested the saturated profiles and integral midpoints. These are finite checks of the hand argument.
