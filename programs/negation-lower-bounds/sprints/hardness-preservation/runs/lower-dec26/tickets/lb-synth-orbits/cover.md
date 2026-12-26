# Reusing a labelled no graph costs placements

**Transfer for GLOBAL.** An iterated projection that fixes the previous labelled no graph in the next planted inputs gives at most $O(v)$ single-orbit pairs at inverse-polynomial gap on $v$ vertices. A polynomial menu of placements also fails when the gap is sufficiently small relative to its size. This covers a common way to transfer a one-pair separator and pinpoints an additional requirement for other methods. The single-orbit game by itself requires no fixed placements.

## Model and conclusion

Use [the native game](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#averaging-the-alternating-game) with $`N=\binom v2`$ edge bits and clique threshold $`k=\lceil v/2\rceil`$. Tests are arbitrary labelled positive Boolean DAGs with binary AND and OR, free constants, inputs, wires and sharing, with no depth limit. Price is gate count. Use

```math
d_s(P,Q)=\max_{G:\,\text{price}\le s}
\big(\Pr_P[G=1]-\Pr_Q[G=1]\big).
```

An alternating list of $K$ pairs has $2K-1$ links. The odd positions in one-based numbering are yes, the even positions no. Each law is uniform on a single vertex orbit. Call the successive no graphs $`Z_1,\ldots,Z_K`$ up to labelling and use $`Z_0=\varnothing`$ for initialization.

For each forward link $i$ allow **any** distributions $P_i,Q_i$ on the two specified orbits with $`d_s(P_i,Q_i)\le\delta_i`$, where $`0\lt\delta_i\lt1`$. They may be chosen separately, with completely different labellings on either side. Uniformly permuting each of the two laws recovers the required marginals without increasing the gap, by rewiring the test. This includes distributions supplied by a projection before the final relabelling. Call such a choice a lift of the link.

For each $i$, give a menu of $M_i$ labelled copies of $Z_{i-1}$. Suppose $P_i$ contains at least one of these as a subgraph with probability $`\alpha_i\gt\delta_i`$. Use the empty graph with probability one for the first link. It suffices that $`s\ge (M_i+1)N+M_i`$ at each step. Then

```math
\prod_{i=1}^K\frac{\alpha_i}{M_i\delta_i}
\ \le\ |\mathrm{Orb}(Z_K)|\ \le\ v!.
\qquad (1)
```

In particular for one fixed placement at each step with probability one and $`\delta_i=N^{-B}`$ for fixed $`B\gt0`$,

```math
K\le\frac{\log_2(v!)}{B\log_2 N}
\le \left(\frac{1}{2B}+o(1)\right)v .
\qquad (2)
```

Even $`M_i\le N^a`$ and $`\alpha_i\ge N^{-b}`$ suffice for $O(v)$ if $`B\gt a+b`$ and the tests fit. Equivalently one may choose the single most frequent member if $`\alpha_i/M_i\gt\delta_i`$ and pay only for one placement. This last choice suffices for the polynomial consequence even at price $2N+1$.

## Counting copies of the final graph

Let $`\mathcal H`$ be the set of distinct labelled copies of $Z_K$. Let $c_i$ count members of $`\mathcal H`$ containing a fixed labelled $Z_i$. This count is independent of the representative by transitivity. Thus $`c_0=|\mathcal H|`$ and $c_K=1$ since containment at equal edge count is equality.

Fix a link. Write $A$ for the positive test of containing a member of the menu, $`\alpha=P_i(A)`$, $`\beta=Q_i(A)`$, $`\delta=\delta_i`$, and $`E=\{H\in\mathcal H:A(H)=1\}`$. The test $A$ gives $`\beta\ge\alpha-\delta\gt0`$. A union bound gives $`|E|\le M_i c_{i-1}`$. The following argument even allows arbitrary positive $A$ whenever this cardinality bound holds and the tests fit.

For each $`H\in E`$, use the OR of edges absent from $H$, first by itself, then ANDed with $A$. Every yes graph must have an edge outside $H$, since $H$ is a no graph. The first drop is $`Q_i[X\subseteq H]`$. The second is $`\alpha-\beta+Q_i[A(X)=1,\ X\subseteq H]`$. With $X$ denoting the sampled graph this yields

```math
Q_i[A(X)=1,\ X\subseteq H]\le\min(\delta,\delta+\beta-\alpha).
```

Each passing no graph occurs in exactly $c_i$ members of $E$, by monotonicity of $A$ and the **one-orbit** condition on $Q_i$. Sum over $H$ to get

```math
\beta c_i\le\delta |E|,\qquad
\beta c_i\le(\delta+\beta-\alpha)|E|.
\qquad (3)
```

In particular $`c_i\le |E|`$. For $`\alpha\le\beta`$ use the first inequality. Otherwise add $`(\alpha-\beta)c_i\le(\alpha-\beta)|E|`$ to the second. In both cases $`\alpha c_i\le\delta |E|\le\delta M_i c_{i-1}`$. Multiplying proves (1). This uses no independence between links and no assumption that the **sampled** no graph is guaranteed to retain the old placement. The two tests accommodate losses and gains automatically.

## What a projection has to achieve

A common application fixes earlier losing slots, projects a fresh hard instance and then averages vertex labels. If it works at every fixed history and yields a single no orbit at each step, fixing just one such history gives $M_i=1$ and $`\alpha_i=1`$. The test price in the original small instance must pay for any wiring used in the projection. Positive wire substitutions cost nothing. A monotone map computed by $L$ additional shared gates needs the source bound at price at least $s+L$.

There is also a useful variant for the [native matching product](https://github.com/amcnamara/research-complexity/blob/36f5ffd3a76b86cfd4e835fcd37b5fffc4ae21c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/native.md#packing-and-the-first-list). Suppose the successive **labelled** no graphs $X_i$ form a nested sequence from the empty graph. Conditional on each past, the new no law has gap at most $`\delta_i`$ against some yes law in the indicated direction. For any fixed final no graph $H$, the outside-edge test gives conditional probability at most $`\delta_i`$ that $`X_i\subseteq H`$. This event requires $`X_{i-1}\subseteq H`$. Iterated conditioning gives

```math
\Pr[X_K\subseteq H]\le\prod_i\delta_i .
\qquad (4)
```

Consequently **any** collection of $J$ final orbits receives total mass at most $`Jv!\prod_i\delta_i`$, even after uniform relabelling. In the cited product before averaging, each slot puts in a new losing word on previously zero bits and keeps earlier losing words. The conditional comparison is exactly (13) there. At $`K=\Theta(N/\log N)`$ and fixed inverse-polynomial gap this bound is exponentially small in $N$ even for polynomial $J$. One common edge count leaves this much variation in the positions of the edges. The initial graph can include a fixed core, since (4) only uses a bound of one for the initial probability.

The [polynomial-support transfer](https://github.com/amcnamara/research-complexity/blob/de103b29a089a2f5c6962bd86c6587d1368a2cb5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md) asks for an appropriate support cap before pricing the mixed game. Formula (4) explains why the unmodified independent-slot product does not supply that hypothesis. An extraction that chooses different orbits or obtains small gaps only **after** averaging over a large family of placements need not preserve these conditional comparisons.

In particular the reverse directed bound in the game does not give a common labelled copy of $Z_{i-1}$ on a large fraction of the next yes law. Even existence of an embedding for each sampled graph leaves its location unspecified. Conditioning on that location can change the forward gap. Equation (1) is a necessary tradeoff for lifts with the stated coverage. It is not a bound on the full alternating game.

## Checks

[Cover.lean](Cover.lean) proves the double count and two inequalities at one step from the pointwise test premises, plus the product iteration. In `OrbitCover.step` use the passing no outcomes for $S$ with their unnormalized masses and the members containing each outcome for `hits`. The outside-edge comparison implies `cut` by dropping nonpassing outcomes. The reduction from circuits, choice of graph orbits and conditional argument are by hand.

[cover.py](cover.py) uses the native triangle threshold on six vertices, two disjoint triangles as the active choices in turn and two-edge paths as the losing graphs. It tests all 198 link and final-placement combinations for the full group and for permutations internal to the two triples. The containment counts are respectively $`(90,3,1)`$ and $`(9,3,1)`$. The restricted outside tests have maximum drop $1/3$ before relabelling here. A full triangle test would easily separate the small examples. Under full relabelling a specified previous path is present in just $1/15$ of the second yes words and $1/30$ of the second no words. The code also checks 9,261 scalar triples in (3), with 861 tight and 4,200 for which the first estimate alone falls short, likewise for the second.

Run from the ticket directory with the existing sibling Lean 4.19.0 setup pinned to [Mathlib c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). Both declarations passed at trust zero with `propext`, `Classical.choice` and `Quot.sound`.

```sh
python3 -B cover.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Cover.lean")
```
