# What vertex symmetry buys for HALF-CLIQUE

**NATIVE · candidate decision for [native](../../../../../../OBLIGATIONS.md).** Symmetry lets one transport a whole circuit at unchanged cost. It also bounds the *number of translates* needed in a guarded OR when each positive orbit has adequate coverage. It does not justify identifying relabelled child wires in the recursive construction below. Even choosing a fresh polynomial ordinary source after each deletion leaves that construction too large for an unbounded saving.

Use every large vertex count $v$, with $`n=\binom v2`$ labelled edge bits, $`k=\lceil v/2\rceil`$, and $`F(X)=1`$ iff $X$ contains a $k$-clique. Use zero off triangular lengths. Assume eventual ordinary size $`n^A`$ for a fixed $A$ whenever a small source is invoked. We count binary AND, binary OR and unary NOT, including input negations, once per gate in a nonuniform DAG. Depth, fan-out, wires and constants are free. The goal is one exact bit everywhere. Use the [benchmark](../../../../../../../negation-bounds.md) and [interval accounting](../../../../../../STRATEGY.md) as at `e93b986580eac9cc8016c5acef6bf0d7d4d42fa0`.

## A choice of circuit and a choice inside a circuit

For $`\pi\in S_v`$, prewiring $`C(\pi^{-1}X)`$ computes the same bit as $C$ for any exact HC source. Pick one permutation for the length. This costs no selector. The same identity for a predicate with labels $S$ usually transports it to a *different* predicate indexed by $`\pi S`$. One output gate cannot supply two distinct Boolean functions of the same input. A permutation fixed when wiring the circuit and one chosen from the input have different costs.

At six vertices, attach a path of length three to a triangle. The resulting graph has $`6!/2=360`$ labelled images. The edge choices $`F(X\setminus\{e\})`$ have only 15 labels. Each of the 15 columns on those images is distinct and true 288 times. Each row has 12 true columns, since only the three triangle edges are pivotal. Neither 360 copies nor a single common column is the correct count for that list of functions.

## A valid use of symmetry for a union

Fix a permutation-invariant domain, for example an interval of edge weights. Suppose a branch $B$ including its guard is sound there, meaning $`B\le F`$. On each positive orbit measure the fraction accepted by $B$. Let $p$ be the minimum, assuming there are positives. If $p=0$ all translates together fail. Otherwise the minimum number $L$ of translates whose OR is exact on the domain satisfies

```math
1/p\le L\le \lceil(n+1)/p\rceil. \qquad (1)
```

On a least-covered orbit each translate covers the same fraction, proving the lower bound. For a fixed positive word a uniformly random relabelling is uniform on its orbit. The probability that $L$ independent translations all miss is at most $`\exp(-Lp)`$. A union bound over at most $`2^n`$ words proves the upper bound. Fix the successful list once for this length. This is exact with no random bits at evaluation. If each guarded branch costs $s$ gates and $q$ NOTs, disjoint implementation costs at most $`Ls+L-1`$ gates and $`Lq`$ NOTs, before any proved sharing. An invariant output alone supplies neither the soundness nor the coverage premise. Formula (1) measures branch count without assuming that a single branch is cheap.

### How many edge deletions can a guarded union afford?

Let $`[a,b]\subseteq[\lceil n/3\rceil,\lfloor2n/3\rfloor]`$. Take a matching $S$ of $t$ edges and a circuit on the remaining edges for $`F(X\setminus S)`$ when $`|X\setminus S|\in[a,b]`$. Mask its answer by $`[|X\setminus S|\ge a]`$. This costs at most $`2n^2+1`$ positive gates by the threshold recurrence. The mask makes it sound throughout the original interval, since deleting edges cannot create a clique and the upper boundary cannot be exceeded. It accepts every positive graph in the interval missing all of $S$.

For $`t\le v/128`$ a uniformly relabelled matching misses any fixed input there with probability at least $`4^{-t}`$. Expose edges successively on unused vertices. At least $`n/3-2tv\ge n/4`$ absent edges remain at each step for large $v$, out of at most $n$ choices. By (1), $`(n+1)4^t`$ copies suffice. Thus at $`t=O(\log v)`$ one positive polynomial residual on the same interval gives a positive polynomial answer. The converse is immediate by fixing $S$ low. An ordinary source by itself only gives an ordinary residual. In the copy bound the original inputs and constants remain free, and guard and union gates are charged. A design that encodes the chosen label and computes only the selected answer is outside this count.

There is a matching order-of-growth converse for this guard, **even with different deletion shapes**. At weight $a$ a passing branch must delete only absent edges. Fix a $k$-clique of $`m=\binom k2`$ edges and choose the other $`a-m`$ present edges uniformly from the remaining $`n-m`$. Every such graph is positive. Any fixed set of at least $t$ deletions meets the clique or has probability of passing at most

```math
\frac{\binom{n-a}{t}}{\binom{n-m}{t}}
\ \le\ \left(1-\frac{a-m}{n-m}\right)^t
\ \le\ (15/16)^t
```

for large $v$, interpreting impossible avoidance as zero. Indeed $`m/n\to1/4`$ and $`a\ge n/3`$. At least $`(16/15)^t`$ branches are necessary. This also prices distinct branch outputs in a materialized OR, since duplicates cover nothing new. Other guards are outside the converse. Shape still matters for sufficiency. On two disjoint triangles at six vertices and bottom weight six, no triangle of absent edges exists.

## A simultaneous recursion pays for nearly every matching

The comparison is with [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) and its [reuse by deletion sets](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md#why-the-sum-of-band-costs-fits). State the interface explicitly.

* A root wire $R$ agrees with $F$ on a band containing $`[w,w+t-1]`$ in the central third. Take $`1\le t\le v/128`$. A path fixing distinct edges has forgotten set $S$. Its wire $`G_S`$ ignores all edges of $S$ on the whole cube. Different histories reaching $S$ may have different wires.
* For a step forgetting $`e\notin S`$, the new wire lies between the parent evaluated at $`x_e=0`$ and at $`x_e=1`$ for every input. This is the pseudo-complement inequality. It implies by induction

```math
R(X\setminus S)\le G_S(X)\le R(X\cup S). \qquad (2)
```

* Each required child is an actual Boolean signal on the common input, with arbitrary reuse allowed. A guard, a program description or a code for such a signal counts as that signal only if its wire has the required values. The counting result first applies to **any** set of materialized paths. The branching hypothesis below specifies when many are required.

The standard construction fits. At depth $j$ it clips the ordinary residual to zero below the original lower endpoint and to one above the original upper endpoint minus $j$, measuring weight after deletion. In the next child, the low cofactor is retained except at the new upper cutoff where the high cofactor is one. At remaining width zero the child is just the lower threshold. All these children satisfy (2). On consistent inputs a De Morgan source agrees with the target. Replacing a required negative edge by its child preserves a positive parent answer because clearing a zero keeps that answer, and preserves a negative answer because setting a one keeps that answer. Monotonicity of the signed circuit in its literal inputs suffices inside the band. Exterior thresholds enforce the clip. For the canonical construction, merging the orders of the same deletions gives the upper bill

```math
O\!\left((n^A+n^2+1)\sum_{j=0}^D\binom nj\right)
```

on a band of $D$ weights, using the restricted small source, both polarities, and positive thresholds at each set. This is an upper bound on a particular implementation.

### Separation on labelled inputs

**Every two different depth-$`t`$ deletion sets require different wires**, even with arbitrary choices between cofactors. Fix $`S\ne T`$, $`|S|=|T|=t`$ and $`e\in T\setminus S`$. Reserve the two ends of $e$. Set aside all other endpoints of $`S\cup T`$, at most $`4t`$ vertices. On $`k-2`$ fresh vertices form a complete graph and join both ends of $e$ to all of it, leaving $e$ absent. Add edges only from this core to further fresh vertices, until the graph $Y$ has weight $`w-1`$. This is possible for all sufficiently large $v$ because

```math
\binom k2-1\le w-1\le
\binom k2-1+(k-2)(v-k-4t).
```

The right endpoint divided by $n$ is at least $`3/4-1/32-o(1)`$. The left endpoint divided by $n$ tends to $`1/4`$.

Now $Y$ avoids $`S\cup T`$. Adding $e$ completes a clique. Even restoring all of $S$ cannot do so. Every added edge has at least one set-aside endpoint, and such a vertex has degree at most $`t\lt k-1`$. On the other vertices the noncore set is independent. Thus (2) forces

```math
G_S(Y)=0,\qquad G_S(Y\cup\{e\})=1,
```

since the root is tested at weights $`w-1+t`$ and $w$ respectively. The wire for $T$ ignores $e$. This proves separation, and the construction with any $`e\notin S`$ shows that every surviving variable is essential. Hence none of these wires can be free inputs or constants.

For exact residuals there is also a test at **equal residual weight**, requiring only correctness at $w$. Pick $`g\in S\setminus T`$ and feed the same $`Y\cup\{e,g\}`$ to both. Clearing $S$ leaves $`Y\cup\{e\}`$, while clearing $T$ leaves $`Y\cup\{g\}\subseteq Y\cup S`$. Both have weight $w$ and their answers differ.

### Why adaptive ordinary sources still branch

Suppose through depth $`t-1`$ each visited node takes a signed source of size at most $`n^C`$ for the **whole** HC residual with its path edges set to zero. The source, wiring, and order may change at each node. The rule materializes a cofactor child for each distinct remaining negative input of that source. It may avoid every unused negative input. Restricting the original small source always supplies such ordinary circuits, with one fixed exponent after pushing negations down. The [support bound](support.md) using the external degree-three matching theorem shows that at depth $j$ at least

```math
\binom{v-2j}{2}-O_C(\log^2 v)
```

negative labels remain on vertices untouched by the path. Follow only those labels, so the deleted edges always form a matching. Each depth-$`t`$ set accounts for at most $`t!`$ orders. By separation the number of distinct gates in the common DAG is at least

```math
\frac{1}{t!}\prod_{j=0}^{t-1}
\left(\binom{v-2j}{2}-O_C(\log^2 v)\right)
\ \ge\ (1-o(1))\frac{v!}{(v-2t)!\,2^t t!}. \qquad (3)
```

The relative loss is $`O_C(t\log^2 v/v^2)`$ since each factor before subtraction is of order $`v^2`$. The last count is one orbit of matchings by orbit-stabilizer. Reordering the pairs, swapping their ends and permuting the unused vertices are exactly the stabilizer. This is a count of charged output gates, with no lower bound assumed on the cost of subcircuits feeding them.

For fixed $t$ this costs $`\Omega_t(n^t)`$. For growing $t$ in range it exceeds every polynomial, since $`t!\le t^t`$ and $`n/t=\Omega(v)`$. At $`t=\lfloor\log_2 v\rfloor`$ this same orbit admits the polynomial guarded cover above. Needing all the child signals and needing an OR over some good labels are different obligations.

In particular, at total size $`n^B`$ take the fixed integer $`t=\lfloor B\rfloor+1`$. No interval built by this full rule can contain $t$ consecutive central weights eventually. The central third alone forces $`\Omega_B(n)`$ intervals if every interval is built this way. Thus the usual charge $`\lceil\log_2 K\rceil`$ for $K$ intervals certifies at most a bounded additive saving. This says nothing necessary about the NOT count of a redesigned circuit. The [padding and sparse branch test](padding.md) gives an independent qualitative argument and isolates the escape when sources need work only on a band.

## Checks

[Lean](Cofactors.lean) checks (2), the distinct-wire inference from two root values and blindness to the other deletion set, and transport when both endpoints agree. It uses abstract predicates on words. The graph construction, paths-to-gates count, source implementations, coverage and asymptotics are hand arguments. [Finite controls](orbits.py) at six vertices check all 5,460 pairs of two-edge sets at equal residual weight five, then all 10,920 ordered pairs by the cofactor test from base weight six with root evaluations at seven and eight. At weight six every positive graph avoids 12 to 18 of the 45 two-edge matchings. See [replay and attribution](padding.md#replay-and-attribution).
