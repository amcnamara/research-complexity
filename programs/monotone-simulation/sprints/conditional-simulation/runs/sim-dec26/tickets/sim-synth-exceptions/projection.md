# A single clean projection through exceptional HALF-CLIQUE layers

Fix $`N=\binom v2`$, $`k=\lceil v/2\rceil`$ and distinct weights $`w_0\lt\cdots\lt w_{d-1}`$. At weight $`w_i`$ fix an arbitrary set of $`E_i`$ exceptional labelled words. The sets are common to the entire law. We first give a finite projection test. The asymptotic rate will follow by counting its choices.

## What has to be protected

Use the [common model](../../../../../../../negation-bounds.md) of nonuniform circuits. Binary AND and OR and all unary NOTs, including at inputs, cost one gate. Constants, wires and fan-out are free. One output is required, with arbitrary depth. Positive means zero NOTs.

Take a finite input-independent law of mean size $S$ at the native graph length. Each draw is positive or has a single NOT applied to an AND of two distinct edges. Let $`\mu`$ be the total mass of guarded draws. At **each** nonexceptional word at a selected weight, require success at least $`(1+\gamma)/2`$ for native HALF-CLIQUE. This extra hypothesis is independent of any small ordinary circuit assumption.

The [pair correction of LIMIT](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-guards/pairs.md#positive-score-and-simultaneous-accuracy) uses vertex relabelling. Arbitrary holes break its pointwise justification. For instance at $v=2k$ take the orbit of two disjoint $k$-cliques. Its weight $`k(k-1)`$ is central eventually and its cardinality is $`\binom{2k}k/2`$. A positive OR of the full weight terms for all other yes words on this layer rejects that entire orbit under every relabelling. This example tests the averaging step alone, with no efficiency claim.

Instead prepare a small set of relabellings **before** selecting a common clean image. For each guarded draw attach one unit of load to each of its two edges, and use zero load on positive draws. Let $a$ be the vector of expected loads, of sum $`2\mu`$. Relabelling the tested word by a vertex permutation permutes the entries of $a$ by the inverse action. The average over permutations is constant $`2\mu/N`$ by transitivity on single edges. This average is a convex combination of at most $N$ permuted vectors. Indeed they lie in an affine hyperplane of dimension at most $N-1$. Given a larger positive support, move its coefficients along a nonzero affine dependence until the first coefficient reaches zero. Iterate. This is the finite [Carathéodory argument](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Analysis/Convex/Caratheodory.lean#L124).

Write $m$ for this support size. By a common change of input labels take one of its permutations to be the identity. Use the resulting relabellings as part of the law, independently of the original draw. Only their **incidence vector** has been balanced. We still need every supported relabelling of the same projection to avoid the holes, for every source input.

## Core, offsets and an exact inequality

Use a compatibility graph of $a_0$ independent parts on $`a_0+z`$ vertices, with $r$ data edges each carrying a different source bit exactly once. A transversal clique tests the source answer on the entire cube. Add $`b=k-a_0\ge1`$ singleton parts, completely joined to each other and the original graph. This gives a core of $`c=k+z\le v`$ vertices. Write $C$ for its fixed ones. There are $`J=N-\binom c2`$ positions meeting the outsiders. In particular

```math
\binom b2\le C,\qquad C+r\le\binom c2 .
\qquad (1)
```

For an increasing source on $r$ inputs of ordinary size $s$ we may take $`a_0+z\le4s+2r+2`$. Use [LIMIT's records and anchor](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit). The two values of each input, up to four local assignments per gate, an output demand and an anchor form the parts. Join compatible records across parts. The anchor edge to the one record of input $j$ carries $`x_j`$. Constant outputs can be handled separately. A transversal witnesses acceptance on some $`y\le x`$, equivalent to acceptance at $x$ by monotonicity. The signed source gates only specify records. They do not enter the substituted circuit.

Map source weights $`\ell,\ldots,\ell+d-1`$ in $[0,r]$ to the selected weights. Put

```math
t_i=w_i-C-\ell-i,\qquad 0\le t_0\le\cdots\le t_{d-1}=T\le J .
\qquad (2)
```

Check both endpoints. The middle inequalities follow from integral gaps. Choose one order of the $J$ positions. Set the first $`t_0`$ high. For $`i\ge1`$ feed the next $`t_i-t_{i-1}`$ positions the positive threshold $`[|x|\ge\ell+i]`$. The remaining positions stay low. The shared prefix-count table costs at most $`2r^2`$ binary gates, zero extra gates for consecutive weights. The weight identity holds on all requested layers. The largest prefix contains every set ever activated.

For an integer $`1\le h\le k`$ define the following fraction, taking a numerator binomial with too large a lower index as zero.

```math
m_u=u(h-u)+\binom u2,\qquad
P_h=\sum_{u=1}^{\min(h,v-c)}
\binom{v-c}u\binom c{h-u}
\frac{\binom T{m_u}}{\binom J{m_u}} .
\qquad (3)
```

**Clean image test.** Either row of this table suffices when (2) holds.

| Construction | Size $h$ tested for outsiders | Placement factor $L$ |
|---|---|---|
| Fixed core | $k$ | $1$ |
| Variable core | $b$ | $`\binom vc`$ |

```math
P_h + m\sum_{i=0}^{d-1}\frac{E_i}{L\binom J{t_i}} \lt 1 .
\qquad (4)
```

To prove this, use a uniform order. In the second row also choose a uniform core set and use any fixed placement of its internal vertices there. Test danger with the core temporarily complete and the largest prefix high. A specified $h$-set using $u$ outsiders needs $`m_u`$ specified optional edges, giving exactly the ratio in (3). Thus $`P_h`$ bounds the probability of any such clique. Outside danger, no $k$-clique can use an outsider, since it would contain an $h$-subset meeting the outsiders. This argument works simultaneously for all data assignments and all prefixes.

In the variable-core row, the union of the vertex sets of all $b$-cliques in **any actual image** is exactly the core. The added singletons form one such clique and any remaining core vertex can join $b-1$ of them. Safety excludes outsiders. This identifies the core on no words as well as on yes words. It is only a counting argument. No circuit is charged with finding the core.

Fix a supported permutation and one exceptional word. Undo the permutation. If a safe image ever hits this word on layer $i$, it identifies the core set in the second row, and in either row fixes exactly the first $`t_i`$ positions as a set. A random order has this prefix set with probability $`1/\binom J{t_i}`$. The probability of a safe hit on **some source word** is thus bounded by $`1/(L\binom J{t_i})`$. There is no factor $`2^r`$. No independence among the prefixes, errors or relabellings was used. The union bound proves (4). Fix one successful projection. Its placement and all filler wires are common to all inputs, relabellings and draws.

## From the clean image to positive gates

Suppose the following holds for some $`\varepsilon\gt0`$.

```math
2\mu(w_{d-1}-w_0)/N\le\gamma-\varepsilon .
\qquad (5)
```

On each guarded draw freeze the output of the NOT to zero or one, giving positive continuations $`A\le B`$. With guard $`g=x_e\land x_f`$ and actual output $y$ take three positive bits. Their sum satisfies

```math
(B\lor g)+(A\land g)+(x_e\lor x_f)=y+x_e+x_f .
```

On positive draws take $y,0,0$. This uses at most two copies of the binary gates plus constant overhead. Make the correction on the original edge wires before substituting the projection. After substitution, even edges that become constants, coincide, or read a threshold satisfy the identity. The expected score on a source word in layer $i$ is exactly the probability of accepting its relabelled image plus $`2\mu w_i/N`$. By (4) every relabelling used has the original pointwise guarantee. Thus every yes score exceeds every no score in expectation by at least $`\varepsilon`$. It is the **full selected span** that enters this argument. Replacing it by $d-1$ for scattered weights would be unjustified.

Sample $`D=\lceil128(r+1)/\varepsilon^2\rceil`$ independent votes from the balanced law. Scores lie in $[0,3]$. By Hoeffding, the probability of any empirical mean deviating by more than $`\varepsilon/4`$ on the band is at most $`2^{r+1}\exp(-D\varepsilon^2/72)\lt1/4`$. By Markov, total sampled gate cost exceeds four times its mean with probability at most $1/4$. Fix one simultaneous list. An integer threshold of the summed bits now gives the answer, using a constant if one class is absent. The threshold table has quadratic cost in $D$. This gives **zero NOTs**, exact agreement on every requested input, and size

```math
O\big(r^2+D(S+1)+D^2\big).
\qquad (6)
```

The projection is paid once. There is no multiplication by the permutation support or by the number of candidate fillings. The finite law and all choices are external to the final DAG.

**Signed alternative.** For an arbitrary deterministic circuit or a pointwise law with per-draw size $s'$ and at most $q$ NOTs use (4) with identity only, $m=1$. No span condition is needed for projection. This gives size at most $`s'+2r^2`$ per draw with the same NOT cap and the same pointwise guarantee on the smaller band. Sampling a majority of such signed circuits would generally increase the NOT count. The zero-NOT conclusion (6) uses the specific guard structure.

## A deterministic supply of safe positions

There is a simpler alternative to (3). Partition $`v-c`$ outsiders into $t$ balanced independent groups of sizes $`n_j`$ with $`1\le t\lt b`$. Permit every edge between groups. From outsiders to the core omit the same $t+1$ added singleton parts and permit all other edges. Use only these positions in a fixed placement. Every clique meeting an outsider has at most $`t+k-(t+1)=k-1`$ vertices. With just $t$ omissions an outsider clique can reach $k$ on a yes word. This still preserves the answer because such a clique has to use every original part. With $t-1$ omissions even preservation can fail. Take two original singleton parts with their mutual edge absent, all allowed edges high and one vertex per group. Drop one of the two conflicting parts, use the other part and all remaining added singletons. Together with the group representatives these give $k$ vertices on a no word.

Use (2) and (4) with zero danger, $L=1$, and with $J$ reduced by

```math
(v-c)(t+1)+\sum_j\binom{n_j}2=O(vt+v^2/t).
```

For $`t=\lfloor\sqrt v\rfloor`$ when the core before padding is sublinear, this loses $`O(v^{3/2})`$ positions. The random order test can use **all** $J$ positions.

## Verification

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions
python3 -B "$p/fill.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/Clean.lean")
```

[Finite replay](fill.py) tests one missing word at each of weights 8, 10, 11 and 12 on seven vertices. Its 21 affine relabellings balance every edge. The risk and exception terms sum to $146/165$. Among 495 equally likely nested choices, 60 fail safety and 18 hit exceptions, leaving 417 clean choices. There are 83,160 labelled rows. A second test on nine vertices verifies the core recovery and disjointness for both answers, with 165 safe pairs and 27,720 distinct words. The code also checks all 12 local score cases, 4,047 group capacities and three omission counts for each and 192 entropy estimates.

[Clean.lean](Clean.lean) proves a simultaneous clean-choice lemma with varying cell costs and a separate danger set. It checks recovery from support and coverage, the gap recurrence, the crossing-edge inequality, the group count and the score inequality for cleared integer denominators. The six axiom reports on Lean 4.19.0 use at most `propext`, `Classical.choice` and `Quot.sound`. Prefix multiplicities, the graph interpretation, real expectations, sampling, gate costs and asymptotics remain hand arguments. There is no independent verdict on this extension.
