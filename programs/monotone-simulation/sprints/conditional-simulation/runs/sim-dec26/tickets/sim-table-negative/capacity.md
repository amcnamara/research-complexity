# How many locations can this method hide?

The order $`B=\Theta(N/r^2)`$ in (3) is optimal for independent uniform choices in disjoint data sets, allowing arbitrary vertex sharing and arbitrary fixed graph structure. There is a related limit even for correlated choices. This tests the hiding step in (2). It is **not** a lower bound on the number of copies an efficient redesign must buy.

## Price of a common template

Take even $`v=2k`$ with $`k\ge4`$ and $`r=\binom v2`$. Consider a distribution on raw projections of old HC to native HC on $V$ vertices, with threshold $`K=\lceil V/2\rceil`$ and length $`N=\binom V2`$. Each old position has its own fixed set $`U_i`$ of possible physical edges. These sets are disjoint. One position $`u_i\in U_i`$ carries $`x_i`$, all other positions of the set are zero. Other graph edges are constants. The choices and constants can be correlated. Every projection must preserve HC at least on the single old weight

```math
a=2d,\qquad d=\binom{k}{2}.
```

This is central. Require also that the low inputs go to weight $w$ when using this as a test of a jump. We only need preservation of the HC bit for the counting argument.

Fix $k$ old vertices $A$. The vector of locations for the $d$ internal edges has support size at most

```math
Z=\binom{V-K+2d}{2d}. \qquad (16)
```

To see this, take the old graph with $A$ complete and $d$ further high edges from outsiders to a fixed $`k-2`$ members of $A$. There is room for one additional unused such edge since $`k(k-2)\ge d+1`$. For any internal edge replace it by that unused edge. The new graph is false at the same weight, since no outsider can meet a $k$-clique. Thus on the initial graph **each** physical $K$-clique must contain the endpoints of **every** internal location. A clique missing one of these links survives the replacement. Compare [NATIVE's same-weight exchange](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/result.md#one-central-weight-suffices-for-the-obstruction).

Choose one projection and one such clique per distinct internal location vector. Form the set pair consisting of the union of the $d$ required pairs of endpoints and the complement of the chosen clique. The two sets are disjoint, with sizes at most $`2d`$ and exactly $`V-K`$. For any different vector some required edge of the first is **zero** in the second, by disjointness of the position sets. Its endpoints therefore meet the second complement. This holds in both directions.

Apply the [Bollobás set-pairs inequality, Theorem 3.1.2](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Bollobas/Bollobas.pdf#page=21). In a uniform ordering of physical vertices, all members of the first set precede all members of the second with probability at least $`1/Z`$. These events are disjoint, since two different pairs would force opposite orders on elements from the two cross intersections. This proves (16).

In particular $`B^d\le Z`$ for independent choices with $B$ possibilities per label. The geometric mean of the support sizes under independence is at most

```math
Z^{1/d}\le\left(\frac{\mathrm e (V-K+2d)}{2d}\right)^2
=O\!\left((1+V/r)^2\right). \qquad (17)
```

This matches the order of (3) when $`V\ge1024r`$. The same counting proof allows different numbers of possibilities and multiple successful cliques.

## A hidden zero after revealing true inputs

There is a low yes input and a rule using **only its presented graph** to guess an absent live position with probability at least $`Z^{-1/d}`$. This conclusion concerns one request and allows an arbitrary distribution on the projections above.

Order the $d$ internal labels once. Write $z$ for a realized vector, $`p(z)`$ for its probability and $`p_i(z)`$ for the conditional probability of its actual entry at step $i$ given the preceding entries. The product is $`p(z)`$. Consequently

```math
\frac1d\sum_i\mathbb E p_i(z)
\ge\sum_z p(z)^{1+1/d}
\ge Z^{-1/d}.
```

The first inequality is arithmetic-geometric mean, the second convexity and (16). Fix an index at least this good. Given the preceding entries, guessing its most likely location is at least as successful as a fresh conditional sample, whose success averaged over prefixes is $`\mathbb E p_i(z)`$.

Now take the old graph with the complementary $k$ vertices complete, all but the selected edge of $A$ present, and one fixed cross edge present. This is true at weight $a$. Inspecting the high positions in the disjoint data sets reveals the entire preceding prefix. The guessed edge lies in an all-zero set, so is a legal negative request on this graph. When $`V\ge1024r`$ the bound is $`\Omega(r^2/N)`$, matching the one-request scale of (2). In particular a uniform improvement of that scale cannot be justified merely by correlating the locations.

This is a statement about how much a revealed graph can disclose to an unrestricted request rule. It does not force the cheapest proof of an arbitrary signed source to request that edge or price the prediction rule as a circuit. A simpler finite attack against sharing the **same** random slot number in every set does have small syntax. A disjunction over slot numbers can pair a positive read of a present label with the negative of the same slot of an absent label. The prediction is then always right. [The finite count](circuits.py) compares this attack with independent slots.
