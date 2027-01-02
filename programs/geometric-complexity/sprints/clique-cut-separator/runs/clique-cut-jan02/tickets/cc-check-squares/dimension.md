# Full dimension even at one fixed mass

Independent lower-bound check for [the two-mask test](../cc-marginal-quadratic/switch.md) at `c01d4f5769b873f53e15ae2603b3fa43791c0d86`. The requested fixed-mass bound follows already from the zero encodings. In fact the required names alone force **at least $N+1$ inequalities in all three questions**, including at $`M=2^w-1`$. This strengthening uses the two-mask allowance as well as zero.

## An affine equation on every accepted name

Write $`d=\binom{k}{2}`$ and $N=2dw$. Take any positive integer field width $w$ and $`1\le M\le 2^w-1`$. All names in this argument are mandatory in each of the three problems. For $`2\le r\le k-2`$ consider a real affine equation vanishing on these raw names. The all-zero name forces its constant term to be zero. Denote the coefficients on the two bits of edge $e$ at position $b$ by $`u_{eb},v_{eb}`$, low digit first.

1. Set both fields on one edge to $`2^b`$ and leave all others zero. This gives $`u_{eb}+v_{eb}=0`$. These $dw$ independent cancellation directions already give the requested fixed-mass dimension floor.
2. For each edge use weight one on a mask containing it and weight $M-1$ on another mask omitting it, dropping the second mask if $M=1$. Every reading is representable, including at maximum mass. On just this edge compare $`(1,0)`$ with $`(2^b,2^b-1)`$, two names of one. Thus

```math
u_{eb}+\sum_{t=0}^{b-1}v_{et}=u_{e0}
\quad (0\le b\lt w).
```

Subtracting consecutive equations and using step 1 yields $`u_{e,b+1}=2u_{eb}`$ whenever both positions exist. Thus the entire functional is $`\sum_e u_{e0}Y_e`$. This is where access to **every** encoding matters.

3. The positive field alone can name any pure mask of weight $M$. Therefore $`M\sum_{e\subseteq A}u_{e0}=0`$ on every $r$-set $A$. Since $M$ is nonzero the clique sums vanish.

For completeness, put $`c_{ij}=u_{\{i,j\},0}`$ off the diagonal and set the diagonal to zero. Given distinct labels $x,y$, compare cliques obtained by adjoining either one to the same $`(r-1)`$-set avoiding both. The sums of $`c_{xz}-c_{yz}`$ vanish over all such sets. Their size is positive and strictly smaller than $k-2$. Exchanging one element shows that all these differences agree. Their zero sum forces each to be zero. Each column is constant off the diagonal. Symmetry gives one common value, and a clique sum forces that value to zero. This is the edge case of [Gottlieb, Section 5, Corollary 1, pp. 1236–1237](https://www.math.purdue.edu/~gottlieb/Bibliography/5.pdf#page=5), also stated as [Grosu, Person and Szabó, Theorem 2](https://arxiv.org/pdf/1306.2197#page=2).

## From full span to the physical price

The accepted names have affine hull $`\mathbb R^N`$. Choose a feasible preimage of the origin and lift $N$ linearly independent accepted points. Their differences from that preimage span a space of dimension $N$ on which the linear part of the projection is injective. All affine equations hold on the translated space. If at most $N$ inequalities remained, their restricted normal matrix would either have a nonzero kernel vector or be square and invertible. In the second case choose the direction giving slope $-1$ on each row written as an upper bound. Either direction gives an unbounded projected ray from the chosen origin, contradicting containment in the cube. No bounded-fiber or face-description assumption enters.

## Verification

[Carries.lean](Carries.lean) proves the exchange and incidence claims for arbitrary finite label sets, the digit recurrence, and `annihilator` from the three name identities. It sums edges in both orientations and takes $B$ to be the set of one-bits of $M$. The reduction from raw names to those equations and the lift argument above are manual. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for the four printed theorems.

[span.py](span.py) gives another check directly on raw coordinates. For $r=3$ on nine labels it combines the pure triangle names with coefficients

```math
42\,\mathbf1[e\subseteq A]-7|e\cap A|+2.
```

Summing this coefficient over triangles containing a given edge gives $210$ at $e$ and zero elsewhere. The carry and zero names then isolate $210M$ times each individual bit axis. For widths one through four and **all** allowed fixed masses this gives 6,336 verified integer combinations. These reduced widths test the construction. The proof above applies to the registered width without materializing its cube.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-squares
python3 -B "$D/span.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Carries.lean")
```
