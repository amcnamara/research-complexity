# A positive law with far fewer errors than yes words

Retain $`N=\binom v2`$, $`k=\lceil v/2\rceil`$, $`K=\binom k2`$ and the labelled yes counts $`Y_w`$ of [the rate calculation](rates.md). Here is a stronger control than the constant zero answer.

**Claim.** Given any constant $`L\gt0`$, for all sufficiently large $v$ there is **one** positive circuit of size $`v^{O_L(1)}`$ accepting every yes word and with at most

```math
Y_w\,2^{-Lv\log v}
\qquad (13)
```

false positives on **each** layer $`N/3\le w\le 2N/3`$. This is a deterministic single-output, binary AND/OR size assertion with free constants, wires and sharing. All partitions below are fixed before the input, and every test in the chosen lists is paid for. The degree can be very large. This supplies an exceptional-set law with $`\mu=0`$ and $`\gamma=1`$. It gives no exactness on a whole central layer.

We first describe positive upper bounds on how many vertices of a candidate clique can lie in a set $U$ given by membership **wires**. This last requirement matters. A test valid for each fixed $U$ might use absence of membership, which becomes unavailable after composition.

## A local score on colors

Fix a coloring of all vertices. Let $`V_Q`$ be the vertices with colors in a subset $Q$, and $`U_Q=U\cap V_Q`$. On colors in $Q$ put an edge for each missing pair in $`U_Q`$, using the colors of its endpoints. Retain loops. Let $`\tau_Q`$ be the minimum cardinality of a vertex cover of this color graph, counting a loop as requiring its own vertex. Set

```math
F_Q=|U_Q|-\tau_Q.
```

This bounds the clique contribution from above. The vertices outside any clique cover all missing pairs in $`U_Q`$, and their image covers the color graph. A cover exists with size at most $`|U_Q|`$.

All thresholds of $`F_Q`$ have a positive recurrence. Write $`C_x`$ for the singleton containing the color of $x$. For $`x\in V_Q`$ form

```math
T_Q(x)=|U_{C_x}\setminus\{x\}|+F_{Q\setminus C_x}.
\qquad (14)
```

Then $`F_\varnothing=0`$ and

```math
F_Q=\min\left(\{|U_Q|\}\ \cup\space
\left\{\max(T_Q(x),T_Q(y)): x,y\in V_Q,\ x\ne y,\ xy\ \text{absent}\right\}\right).
\qquad (15)
```

* If $`x\notin U`$, its term alone is at least $`F_Q`$, because dropping a color cannot increase the cover number. Thus the constraint from an inactive pair cannot lower the score.
* For an active missing pair, every cover contains at least one endpoint color. Deleting that color from the cover leaves a cover of the remaining graph. Conversely either endpoint color together with a cover after deleting it covers all edges. Thus $`\tau_Q=1+\min(\tau_{Q\setminus C_x},\tau_{Q\setminus C_y})`$. This also holds for a loop. Both endpoint counts in (14) omit exactly one active vertex, so the maximum is exactly $`F_Q`$.
* If there are no active missing pairs the baseline suffices.

For a cut at $j$, enforce $`|U_Q|\ge j`$ and for each **raw** pair require the OR of its edge wire, $`[T_Q(x)\ge j]`$ and $`[T_Q(y)\ge j]`$. This implements the apparently negative condition in (15) using only positive inputs. Counts excluding designated positions use the other wires. Thresholds of sums use OR over splits of the threshold with an AND of the two tests at each split. Use all integer thresholds through $v$, with zero cut always true. The subsets in (14) have strictly fewer colors. Sharing them costs $`2^m v^{O(1)}`$ gates per coloring on $`m\le v`$ colors. We also use just singleton scores for palettes of size up to $`4v`$, at polynomial cost.

## Two lists of necessary tests

**Small excess.** Choose $`A=\lfloor C\log v\rfloor`$ with $C$ a fixed positive constant to be set at the end. Use $`m=2(A+1)`$. Fix a list of $`O(v\exp(m))`$ colorings into $m$ colors so that every set of at most $m$ vertices has distinct colors in at least one coloring. A random coloring works on each given set with probability at least $`m!/m^m\ge\exp(-m)`$. Independent repetitions and a union bound over at most $`2^v`$ sets give the list. Require $`F_Q\ge k`$ for the full palette of **every** coloring.

When $`|U|=k+a`$ with $`0\le a\le A`$ these tests together are exact. If there is no clique of size $k$, the missing pairs on $U$ require cover size greater than $a$. Take a vertex-minimal induced subgraph $W$ of the missing-pair graph with this property. Its cover number is $`a+1`$ since deleting any vertex drops it by at most one. Every vertex is omitted by some maximum independent set of $W$, since the independence number $`\alpha=|W|-(a+1)`$ stays the same upon any vertex deletion.

For completeness, for any nonempty collection of maximum independent sets, the sum of the sizes of their intersection $X$ and union $Z$ is at least $`2\alpha`$. It starts at equality. Adding a maximum set $I$ loses $`|X\setminus I|`$ from the intersection and gains $`|I\setminus Z|`$ in the union. The former is at most the latter, since $`(X\setminus I)\cup(I\cap Z)`$ is independent. Each vertex in $`I\cap Z`$ belongs to an old set containing $X$. Applying this to all maximum sets gives $`|W|\ge2\alpha`$, hence $`|W|\le 2(a+1)`$. Some coloring is injective there. Its color graph contains a copy of $W$, forcing $`F_Q\lt k`$.

This uses the critical graph and perfect hash argument of [Andreev and Jukna, preliminary Theorem 2.2](https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol06111/DagSemProc.06111.22/DagSemProc.06111.22.pdf#page=3) and the [maximum-set inequality of Hajnal, see Levit and Mandrescu, Corollary 2.3](https://arxiv.org/pdf/1101.4564v5#page=4). We need (14)–(15) to handle variable membership and to pay for subsets of colors with sharing. Enumerating all critical graphs on logarithmically many colors would give an inadequate size estimate.

**Density at intermediate excess.** For each integer $`1\le a\le v-k`$ fix a list of partitions into $`4a`$ buckets, allowing empty buckets. For every partition require the sum of the individual one-color scores to be at least $k$. A bucket contributes its active count minus one if it contains an active missing pair, and its full active count otherwise. This follows from (15) on a singleton. Every clique of size $k$ passes. Nothing tests the value of $a$ on the input.

Suppose $`|U|=k+a`$ and the graph of missing pairs in $U$ has maximum degree at most $a$. We can choose the lists to ensure that passage implies at most $`256a^2`$ missing pairs. Indeed if there are $`M\gt256a^2`$, assign vertices independently to $`b=4a`$ buckets uniformly. In a fixed bucket the number $X$ of internal missing pairs satisfies

```math
\lambda=\mathbb E X=M/b^2\gt16,\qquad
\mathop{\mathrm{Var}} X\le\lambda+2aM/b^3\le 3\lambda/2 .
```

Disjoint pairs contribute no covariance. At most $`2aM`$ ordered pairs of distinct edges share a vertex, with joint probability $`1/b^3`$. By Chebyshev the probability of zero internal pairs is less than $`1/8`$. Markov bounds the probability that at least $`3a`$ buckets have zero pairs by $`1/6`$. Otherwise more than $a$ buckets lose one, so the test fails. Use $`N+1`$ independent partitions for this $a$ and a union bound over at most $`2^N`$ missing-pair graphs, treating vertices outside $U$ as isolated. Fix such a list separately for each $a$. This accounts for adversarial inputs chosen after all lists are fixed.

## From an accepting word to many forced ones

Take small absolute constants $`\xi,\eta\gt0`$ as specified below. Use a tree of tests of depth $`D=\lceil1/\eta\rceil+1`$. The root receives all vertices. Each node first replaces its incoming set by the set left after $v$ simultaneous rounds of retaining a member only if it has at least $`k-1`$ neighbors in the current set. These are positive membership and threshold operations. Stabilization holds after $v$ rounds because the sets decrease. Call the final set at this node $U$. Require $`|U|\ge k`$ and both lists of tests on $U$. With $`a=|U|-k`$, every member has at most $a$ nonneighbors among the other members.

At each nonleaf also require at least $k$ members $x$ of $U$ whose child test passes, where that child receives $`U\cap N[x]`$, using the **closed** neighborhood of $x$. Pay for one child per vertex and gate its answer by membership of $x$. These operations are all positive in the parent wires. By induction from the leaves, a clique of size $k$ in the incoming set survives all rounds and makes its node accept, using its own vertices for the child count. There are at most $`(D+1)v^D`$ nodes and each uses $`v^{O(1)}2^{O(A)}`$ gates. This pays for the full tree and all lists, with no input-dependent choices of wires.

Consider an accepting word without a $k$-clique. Follow accepting nodes for the **analysis** only. At every one the small-excess test forces $`a\gt A`$.

1. If $`a\le\xi v`$, the positions inside $U$ number $`K+\Delta`$, where $`\Delta=ka+\binom a2\ge av/2`$. At most $`256a^2`$ are zero.
2. Otherwise, if an accepting member has a child receiving fewer than $`|U|-\eta v`$ vertices, descend to that child. Its final set shrinks at least as much. There cannot be $D$ such steps. Consequently, unless case 1 was reached, at some nonleaf there are $k$ accepting members, forming a set $R$, each missing at most $`\eta v`$ neighbors within $U$. The positions inside $R$ or between $R$ and $`U\setminus R`$ number $`K+\Delta`$ with $`\Delta=ka\gt k\xi v`$. At most $`k\eta v`$ are zero, since counting incidences can only overcount defects inside $R$.

The two descriptions depend only on $U$ or on $`(R,U)`$. Their counts need no factor for paths through the tree.

## Counting false positives without replacement

For a fixed choice of $`K+\Delta`$ positions, allow at most $`e_0\le\Delta`$ zeros, rounding down. The number of labelled words of weight $w$ satisfying this requirement is at most

```math
\binom{N-K}{w-K}
\left(\sum_{j=0}^{\lfloor e_0\rfloor}\binom{K+\Delta}j\right)
(2/3)^{\Delta-e_0}.
\qquad (16)
```

Indeed, specify a possible set of $j$ defects, ignoring their zeros thereafter. Force the first $K$ remaining positions high in a fixed order. Conditioned on those, the chance of all $`\Delta-j`$ additional ones is at most $`((w-K)/(N-K))^{\Delta-j}`$ by sampling without replacement. This ratio of available ones is at most $`2/3`$.

Write $`\beta=\log(3/2)`$. In both cases $`e_0\le\Delta/2`$ and the log of the sum in (16) is bounded by $`e_0\log(\mathrm e v^2/e_0)`$, using the binary entropy bound on a binomial lower tail. At zero use the limit. Here $`\mathrm e`$ is Euler's number.

* In case 1 choose $`\xi=2^{-20}`$. With $`e_0=256a^2`$ the log bound divided by $av$ is $`256x\log(\mathrm e/(256x^2))`$ at $`x=a/v\le\xi`$. This increases up to $`\xi`$ on the indicated range and is less than $`\beta/8`$ there. Thus (16) saves at least $`\beta av/8`$ bits from the first factor. For each $a$ the number of choices of $U$ is $`\binom v{k+a}\le\binom vk`$.
* In case 2 take $`\eta=\xi^2`$. Now $`e_0=k\eta v\le\eta v^2`$. The log bound is at most $`\eta v^2\log(\mathrm e/\eta)\lt\beta\xi v^2/8`$, saving at least $`\beta\xi v^2/8`$ bits in (16). There are at most $`3^v`$ choices of the nested sets.

Divide by [the lower estimate (12)](rates.md#uniform-estimates-and-proof). The ratio of false positives to $`Y_w`$ is at most

```math
2v\,2^{-\beta (A+1)v/8}+2\cdot 3^v 2^{-\beta\xi v^2/8}
```

eventually, uniformly over all central weights. Take $`C\gt 8(L+1)/\beta`$ for (13). The coefficient may be chosen arbitrarily **before** fixing the polynomial degree. The result does not give all coefficients at the same degree.

## Checks and limits

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions
python3 -B "$p/control.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/Control.lean")
```

[Control.lean](Control.lean) proves both deletion bounds on minimum cover size for an arbitrary edge relation, equality for an edge including a loop, inactive and active endpoint score bounds and combination by the minimum. All five axiom reports in Lean 4.19.0 use at most `propext`, `Classical.choice` and `Quot.sound`. The statements take the optimum cover witnesses and numerical sizes as hypotheses. The graph interpretation, positive circuit construction, set lemma, density argument, tree, tails and asymptotics are hand proofs.

[Finite replay](control.py) checks (14)–(15) against direct cover counts in 82,944 four-position configurations with three colors. Among 248,832 pair terms, 62,208 are tight by activity and the other 186,624 satisfy the required inequality. Omitting loops changes 3,339 scores, charging every endpoint changes 48,033, and never charging changes 33,615. It also checks the variance inequality in 2,067 small instances, (16) in 32,837 cases using exact integer counts, and 90 numerical samples of the entropy margins. These are local checks. No circuit is tested on large input graphs, and no independent review is claimed.
