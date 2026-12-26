# What triangle removal actually excludes

The [star restriction](stars.md) defeats a general density prohibition. There is still a restriction on the geometry of **every** positive projection. A whole panel in one clique is sufficient for some uses of the restriction. The precise test needs only one large matching of occurrences in a single witness per block.

## Simultaneous edges

Consider any projection of the exact OR of $`B=O(v)`$ independent nonconstant monotone functions $`f_b`$ rejecting zero into $v$-vertex HALF-CLIQUE, at $`k=\lceil v/2\rceil`$ and $`n=\binom v2`$. Each physical edge is constant or reads a single positive bit of a single block, with arbitrary repetitions. Let $`E_b`$ be the physical edges labeled by block $b$, including useless occurrences. The sets are disjoint, so $`\sum_b |E_b|\le n`$. Even without a block count assumption, $`\Omega(v)`$ essential bits per block imply $`B=O(v)`$ by varying one bit at a time.

An isolated witness for $b$ is a $k$-clique $C$ when that block is all ones and every other block is zero. These are exactly the cliques possible with the other blocks off, by positivity. Write $`E_b[C]`$ for the occurrences with both endpoints in $C$, and $`\nu`$ for matching number. Then

```math
\mu_b=\max_{C\text{ isolated for } b}\nu(E_b[C]),\qquad
T=\sum_b\mu_b=o(v^2).
\qquad (3)
```

Choose one maximizing witness $`C_b`$ and one maximum matching $`M_b`$ in it per block. An edge from $`M_c`$ for $`c\ne b`$ cannot lie inside $`C_b`$, since its bit is zero there. Thus each $`M_b`$ is induced **in the union of the selected matchings**. The ambient clique has many extra constant pairs.

Here is the triangle-removal argument, to specify the quantifiers. Orient every selected edge once. Use two copies of the vertex set and a third part of block names. For each $`(x,y)\in M_b`$ add the triangle on $`x_L,y_R,b`$. No two such triangles share an edge, by unique ownership and the matching property. Conversely every triangle on $`x_L,y_R,b`$ requires $`x,y\in C_b`$ and a selected edge from some block between them. That block can only be $b$. Hence there are exactly $`T\le n`$ triangles on $`2v+B`$ vertices. This is a vanishing fraction of all triples. [Fox, Theorem 1, p. 562](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p17-p.pdf#page=2) gives a deletion of $`o(v^2)`$ edges destroying all triangles. At least $T$ are necessary. This is the usual Ruzsa–Szemerédi obstruction, see also [Alon, Moitra and Sudakov, introduction](https://people.math.ethz.ch/~sudakovb/induced-matchings.pdf#page=1).

In particular linear density fails if linearly many blocks each admit even **one** isolated clique containing linearly many pairwise vertex-disjoint variable edges. The labels on those edges may repeat. For a matching seed of side $`h=\Omega(v)`$, put just the labels of a given isolated clique high. Exactness forces the resulting set to contain a perfect matching. So at least $h$ different labels are needed there. If the occurrence graph in one such witness per block had bounded degree, a greedy matching would have linear size, contradicting (3) for linearly many blocks. This also excludes assigning all flags to disjoint pairs, even if a certificate needs only a subset. At the other extreme the star has $`\mu_b=1`$.

An arbitrary clique on mixed input also certifies some passing block. Turn on just the labels read inside it and use exactness. Extra edges bearing labels of other blocks may be present in that clique. The prohibition on other owners inside $`C_b`$ uses isolation. It cannot be inferred just from acceptance on a mixed input.

## One fixed set of vertices for all isolated witnesses

Assume $`B=\Theta(v)`$. For every block there is a set $`H_b`$ chosen **before** seeing the input. For all but $`o(v)`$ blocks, it has size $`o(v)`$ and every isolated witness has only $`o(v)`$ variable edges avoiding it. This assertion is uniform over the witnesses, including those for different minterms.

Indeed, put in $`H_b`$ all vertices of degree greater than $D$ in $`E_b`$, and let $`r_b`$ be the maximum over the isolated witnesses of the number of occurrences missing $`H_b`$ at both ends. After deleting $`H_b`$ the endpoints of a maximal matching cover the remaining edges of each witness, giving

```math
\sum_b |H_b|\le 2n/D,\qquad
r_b\le 2D\mu_b,\qquad R=\sum_b r_b\le 2DT.
```

Take $`D=\lfloor v/\sqrt{\max(1,T)}\rfloor`$. Then $`D\to\infty`$ and $`DT=o(v^2)`$. Both totals are $`o(v^2)`$. Discarding the indices whose combined contribution exceeds the square root of their sum discards $`o(v)`$ indices. For a perfect matching minterm every witnessing clique on that minterm must read every required flag. Thus for every perfect matching in a typical block all but $`o(v)`$ of its flags are read at this fixed set. The exceptional flags can vary with the matching.

## Hardness must survive on incident wires

For a typical block we can also keep exponential monotone hardness using only variable occurrences meeting $`H_b`$. This deduction uses circuit cost in addition to the witness geometry.

Fix the other blocks to zero. Let $`U_b`$ be the physical occurrences of $b$ avoiding $`H_b`$. For $`S\subseteq U_b`$ let $`F_{b,S}`$ keep all incident variable wires and set the occurrences in $`U_b`$ to one on $S$ and zero elsewhere. Let $`\lambda(e)`$ be the bit read at occurrence $e$. On the full cube,

```math
f_b(X)=
\bigvee_{\substack{S\subseteq U_b\\ |S|\le r_b}}
\left[
\left(\bigwedge_{e\in S} X_{\lambda(e)}\right)
\land F_{b,S}(X)
\right].
\qquad (4)
```

A witnessing clique supplies $S$ by taking its occurrences in $`U_b`$. Conversely the guard ensures that every enabled edge of the specialization is present in the original graph. This works even if an enabled occurrence shares a label with a disabled one or with an incident edge. Omitting the guard can accept spurious inputs.

Let $`P_b`$ count the summands. Across blocks choices determine distinct subsets of the $n$ coordinates, since the $`U_b`$ are disjoint. Hence

```math
\prod_b P_b\le\sum_{j=0}^R\binom nj=2^{o(v^2)}.
```

For positive $`R=o(n)`$ use $`(R+1)(\mathrm e n/R)^R`$ as an upper bound eventually. The zero case is immediate. So $`\log_2 P_b=o(v)`$ outside another $`o(v)`$ blocks, by the same square-root cutoff on the sum of logarithms. In the binary monotone gate basis (4) costs at most $`P_b(\max_S M(F_{b,S})+n+2)`$ gates, where $M$ denotes minimum size with arbitrary sharing. This is a construction of an upper bound. It assumes no additivity of minimum size.

If $`M(f_b)\ge 2^{cv}`$ for a fixed $`c\gt0`$, some specialization therefore needs $`2^{cv-o(v)}`$ gates for each such typical block. For one occurrence per bit this is a restriction of the seed. With repetitions it is a specialization of **physical wires** and can split repeated labels. To get a literal restriction instead, take as exceptions just the labels with no incident occurrence and set all their occurrences together. Every witness uses at most $`r_b`$ such distinct labels. The same guarded argument applies, with no more patterns. In that version every surviving label has an incident occurrence, though other reads of the same bit may remain elsewhere.

These are single-block statements. Specializations from separate blocks need not combine into one projection with no mixed successes. A sublinear vertex set itself gives no subexponential simulation, as [one selector already supports the hard seed](stars.md).

**Verification.** [Isolation.lean](Isolation.lean) checks the implication from isolated adjacency and the labeling of selected pairs to inducedness, the exact triangle description and edge disjointness. The three printed declarations use no axioms. `Isolation.split` checks (4) at the level of required occurrence sets and an abstract bound per witness, using `propext`, `Classical.choice` and `Quot.sound`. Replay with `lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Isolation.lean`. The finite graph interpretation, extremal choices, removal theorem, counting and circuit inequalities are hand or cited steps.

[repetitions.py](repetitions.py) independently clamps the wires in every allowed subset in (4). Run `python3 -B repetitions.py`. On four core vertices and two isolates the native threshold is three. Try every labeling by zero, one and two logical variables. For each nonconstant function try all sixteen vertex sets in the core. All 48,512 truth table comparisons passed, including 42,464 with repetitions and 16,472 with a label on both sides of the cut. Removing the guard gave 15,004 wrong tables.
