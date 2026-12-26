# Independent check of the tournament bounds

**Confirmed for every positive order.** This review of `ge-order` covers the two statements in the [historical ordering note](https://github.com/amcnamara/research-complexity/blob/0973310e48aeda02d2b3d6c5df159930118f523f/metrics/2026-12-25-total-search/ordering.md) pinned at `0973310e48aeda02d2b3d6c5df159930118f523f`. It gives no verdict on later signed constructions or reported LP optima. I had seen only the assignment and startup material when I froze the tests for missing incidence rows, forced overlaps and signed equality.

On $n\ge1$ labels a tournament $x$ orients every pair. The bare events are the $n$ outgoing stars and the two cyclic orientations on each triple. Write $M=n+2\binom{n}{3}$ for their number and $v(x)$ for the number present at $x$. Every bare event and every refinement fixing further edge directions has total real weight in $[-1,1]$ under the **same** weights $y_x$. Put

```math
Y=\sum_x y_x,\qquad N=\sum_x(v(x)-1)\max(0,-y_x).
```

## Independent proof using one refinement per cycle

For each bare star keep the star. For each bare cycle require in addition that all three vertices beat every outsider. Call the number of these selected events present at $x$ the count $h(x)$. At most one is present. Two distinct vertex sets of size three would each have a vertex outside the other and the two vertices would have to beat one another. The two orientations on the same triple are incompatible. A source excludes another source and any such dominating cycle.

**Coverage and the case of a single violation.** Choose a vertex $p$ of maximum outdegree. If it is a source, a star is present. Otherwise, for each $u\to p$ there is a $z$ with $p\to z\to u$. Indeed, beating all outneighbors of $p$ as well as $p$ would give $u$ greater outdegree. Thus $v(x)\ge1$.

If there is no source and only one violation, the pair $(u,z)$ must be unique, since the cycle specifies both neighbors of $p$ on it. Every outsider $t$ then loses to $p$ by uniqueness of $u$, and to $u$ by uniqueness of $z$. It also loses to $z$, since $t\to z$ would give the second cycle $t\to z\to u\to t$. Consequently $h(x)=1$ whenever $v(x)=1$, including the case of a lone star.

**Sign test.** Sum the $M$ bare upper bounds and the $M$ selected upper bounds, each with coefficient one half. Repeated constraints count with their coefficients. The multiplicity in this average satisfies

```math
1\le w(x)=\frac{v(x)+h(x)}{2}\le 1+\frac{v(x)-1}{2},
\qquad \sum_x w(x)y_x\le M.
```

For a nonnegative entry, replacing its coefficient one by $w(x)$ can only increase its contribution. For a negative entry the loss is at most half its contribution to $N$. Hence

```math
Y\le M+\frac{N}{2}\le M+N.
```

This proves the requested signed comparison and rules out equality in it for $N\gt0$. The factor one half is a byproduct of the equality test, with no claim of sharpness. The pinned argument using only bare bounds also works directly. Its slack is

```math
M+N-Y=\sum_{E\ \mathrm{bare}}\left(1-\sum_{x\in E}y_x\right)
+\sum_x(v(x)-1)\max(0,y_x).
```

**Attainment for nonnegative weights.** Start with one vertex for a requested star, or the requested oriented triple for a cycle. Append all unused labels one at a time as sinks. Each insertion preserves existing sources, introduces no source and creates no cycle. The initial single vertex has the empty outgoing star. Thus each requested event has a tournament belonging only to it, a distinct unit row in the incidence matrix. Weight these $M$ tournaments by one and all others by zero. Any refinement is inside one bare event, so its weight is zero or one. This attains the upper bound for $N=0$ with exactly $M$ unit entries.

## Finite checks and boundary cases

Run `python3 -B check.py` in this directory. The [replay](check.py) uses integer arithmetic. It constructs incidence rows for every complete orientation, tests the two coefficient comparisons at both signs, and enumerates partial orientations with at least one bare event fixed. Inconsistent literals give the empty set and automatically pass.

| Labels | Tournaments | Distinct unit rows | Distinct nonempty subcubes tested |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 8 | 5 | 11 |
| 4 | 64 | 12 | 280 |
| 5 | 1,024 | 25 | 31,259 |

* **Negative weight with equality.** For $n\ge4$, choose the natural order on labels starting at zero as the representative for the source zero. Replace its unit mass by $-1$ there and $+1$ at each of the orders from separately swapping adjacent pairs $(1,2)$ and $(2,3)$. All three have only the same star. Any subcube containing both neighbors also contains the original order, since the two swaps change different edges. Every allowed sum stays within bounds and $Y=M$ with $N=0$.
* **Rejected equality with overlap.** At five labels the enumeration finds a tournament with five violations. Give it weight $-1$ and add one more distinct private unit point for each of its five events to the nonnegative witness. This gives $Y=29$ and $N=4$, passing every bare and singleton bound. A dominating cycle refinement has weight two. It includes both private points for its cycle and excludes the negative tournament. This is a counterexample only to testing the stronger comparison on bare events and singletons alone.

## Scope and sources

[Potechin and Zhang, ICALP 2024, Definition 30](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) gives the orientation and two transitivity axioms per triple. Their [arXiv version 1, §§2 and 4](https://arxiv.org/pdf/2205.03577v1) supplies the weakening and ordering context. On Boolean assignments a product of edge literals fixes a partial orientation. The proof above uses no external theorem or computed LP value. The local program search and citation checks under both identifiers are partial (S2AG CS, 2026-11-10, and arXiv metadata through 2026-12-23, with no S2AG match for the conference DOI). Priority remains open.

The verification consists of a hand proof and finite replay, with no Lean claim. For the **order** obligation a proposed gain $Y-M\gt0$ requires $N\ge2(Y-M)$. Meeting this necessary condition leaves feasibility on all refinements to prove. The comparison alone gives no signed optimum or asymptotic proof size separation.
