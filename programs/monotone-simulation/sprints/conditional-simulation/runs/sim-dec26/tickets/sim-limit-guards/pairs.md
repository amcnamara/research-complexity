# Two-edge guards on native HALF-CLIQUE

## Claim and cost model

Write $`n=\binom v2`$ for the labelled edge count, $`v\ge 4`$, and let $f$ test a clique of size $`\lceil v/2\rceil`$. Gates are binary AND, binary OR and unary NOT including input negations, one output, unrestricted depth, free constants, wires and fan-out. Positive means zero NOTs. All size assertions are nonuniform.

Suppose a finite external law of mean size $S$ chooses a circuit independently of the input. Each draw is positive or has a single NOT on a two-edge AND of distinct edges. The output $y$ has signed advantage $`\gamma\gt0`$ on each word of a band of weights $`[l,h]`$, i.e. success probability at least $`(1+\gamma)/2`$. This is an additional hypothesis even if ordinary circuits are assumed small. Let $`\mu`$ be the mass of draws with the guard. The pair distribution may depend arbitrarily on the rest of the draw.

**Every such law converts to a positive circuit exact on the band if**

```math
2\mu(h-l)/n\le\gamma-\varepsilon,\qquad\varepsilon\gt0. \qquad (1)
```

The size is $`O(JS+J^2)`$ for $`J=\lceil128(n+1)/\varepsilon^2\rceil`$. Thus polynomial mean size, inverse-polynomial slack and all bands of $`1+\lfloor\gamma n/4\rfloor`$ consecutive weights work with one degree when the advantage holds on the full cube. In particular $`\gamma\ge c\log n/n`$ gives logarithmically many weights. We give a sharper test and its optimality for additive corrections below. No law is constructed from ordinary polynomial size alone.

## Positive score and simultaneous accuracy

Independently permute vertices uniformly in each draw. The promise and target are invariant, so the pointwise guarantee survives. Write $g$ for the positive guard bit, taking zero on positive draws. Freezing the output of its NOT to zero and one gives positive continuations $A\le B$, respectively. On positive draws take both equal to $y$. Even with arbitrary sharing,

```math
y+g=(B\lor g)+(A\land g).
```

The equality follows by the two values of $g$. Add one more positive bit $C$ chosen by external randomness if desired. The resulting score is in $`[0,3]`$, costs $`O(S+1)`$ in expectation and has expectation $`\Pr(y=1\mid x)+L(x)`$ where $`L(x)=\mathbb E[g+C\mid x]`$. Any correction making $`\max L-\min L\le\gamma-\varepsilon`$ on the band separates all yes scores above all no scores by at least $`\varepsilon`$ in expectation.

For $J$ independent score draws, Hoeffding and a union bound give failure probability at most $`2^{n+1}\exp(-J\varepsilon^2/72)\lt1/4`$ for simultaneous accuracy within $`\varepsilon/4`$ in empirical means. With probability at least $`3/4`$ total gate count is at most four times its mean by Markov. Fix one good list for the band. Take the integer threshold separating the two classes of sums (a constant suffices if one class is absent). Count at most $`3J`$ positive bits by the usual prefix table of tests for at least $i$ ones, costing $`O(J^2)`$ gates. There are no coin inputs or real weights in this circuit.

For (1), on guarded draws choose $`C=x_e\lor x_{e'}`$ on the very same pair, otherwise zero. Then $`g+C=x_e+x_{e'}`$ on the guarded part. Each endpoint of the pair in edge space is uniform by vertex transitivity on edges. This gives $`L=2\mu |x|/n`$ without requiring pair transitivity or any independence from $y$.

## Exact uncorrected variation

Assume $`\mu\gt0`$ and condition on a guarded draw. The adjacent and disjoint orbits have sizes

```math
A_2=v\binom{v-1}2,\qquad D_2=3\binom v4,\qquad
\rho=\frac{A_2}{A_2+D_2}=\frac4{v+1}.
```

Let $p$ be the adjacent probability in this conditional law. Relabelling makes each orbit uniform. For $`w=|x|`$ write $`W=\sum_i\binom{\deg_x(i)}2`$. The two AND means, the conditional mixture and the mean for uniform distinct pairs are

```math
J_x=W/A_2,\qquad Q_x=\left(\binom w2-W\right)/D_2,\qquad
G=pJ_x+(1-p)Q_x,\qquad U(w)=\rho J_x+(1-\rho)Q_x=\frac{w(w-1)}{n(n-1)}.
```

Without a helper $`L=\mu G`$. The exact oscillation at weight $w$ is

```math
\mu |p-\rho|(A_2^{-1}+D_2^{-1}) (W_{\max}(v,w)-W_{\min}(v,w)). \qquad (2)
```

For $`2w=qv+r`$, $`0\le r\lt v`$, the minimum is $`v\binom q2+rq`$. A gap of two or more between degrees allows moving a private neighbour of the higher to the lower, strictly decreasing $W$. For the maximum $M$ take $`M(1,0)=0`$ and omit invalid terms in

```math
M(v,w)=\max\left\{M(v-1,w),\ M(v-1,w-v+1)+\binom{v-1}2+2(w-v+1)\right\}.
```

Indeed with no isolate a maximum-degree vertex must be universal in an extremizer. For a non-neighbour, move an edge from that non-neighbour's neighbour to the maximum-degree vertex, keeping the non-neighbour as the other endpoint. The gain is at least one. Deleting an isolate or a universal vertex gives the recursion with both extensions feasible when defined. This is the classical sum-of-squared-degrees extremum, since $`2W=\sum_i\deg_x(i)^2-2w`$. See [Ábrego et al., *Sum of squares of degrees in a graph*](https://arxiv.org/abs/0808.2234) for the stronger extremal description.

For the entire band, use $`\mu(\max_{|x|=h}G-\min_{|x|=l}G)`$ by monotonicity. Insert the maximum and minimum wedge counts respectively for $`p\ge\rho`$, interchanging them otherwise. For uniform distinct pairs this is exactly $`\mu(h-l)(h+l-1)/(n(n-1))`$. In general it is bounded above by this value plus $`2\mu|p-\rho|`$, since $`G-U=(p-\rho)(J_x-Q_x)`$. Compare these quantities directly with $`\gamma-\varepsilon`$.

The equal-weight loss can really face the wrong way across target labels. Take $`v=2k`$ large and $`w=\lfloor n/2\rfloor`$.

* Minimum wedges with label yes come from two disjoint $k$-cliques and a partial matching between them to reach $w$. For no take a complete balanced bipartite graph minus a partial matching. Both degree spreads are at most one.
* Set $`s=\lceil k/\sqrt 3\rceil`$. Use only $`3s`$ vertices. For yes start with a $k$-clique and fill to $w$. For no trim the balanced complete tripartite graph with parts of size $s$ to $w$. It has $`3s^2\ge w`$ edges before trimming. Both have $`\Theta(v)`$ isolates or more and hence $`\Theta(v^3)`$ excess wedges by squared deviations of degrees from $`2w/v`$.

Use low wedges on yes for $`p\gt\rho`$ and high wedges on yes for $`p\lt\rho`$, reversing the choice for no. The adverse difference is $`\Theta(\mu|p-\rho|)`$. For unit guard mass it is constant for adjacent pairs and of order $`1/v`$ for disjoint pairs. Both exceed a guaranteed margin of order $`\log n/n`$. This only defeats the estimate from bias alone. Actual margins could be larger or correlated with the load, and some negations could be redundant.

## Best additive correction on short central bands

Assume $`v\ge7`$ so all helper probabilities below lie in $`[0,1]`$. Keep the continuation and output law unchanged. On a guarded draw sample the indicated positive helper independently of the pair. On all other draws use zero. In each row the corrected conditional load $F$ is flat within every weight.

| Condition | Probability | Positive helper | $F(w)$ |
|---|---|---|---|
| $`p\ge\rho`$ | $`a=(p-\rho)/(1-\rho)`$ | OR on a fresh uniform adjacent pair | $`(1-a)U(w)+2aw/n`$ |
| $`p\le\rho`$ | $`b=(\rho-p)/(1-\rho)`$ | AND on a fresh uniform adjacent pair | $`(1+b)U(w)`$ |

The first OR has mean $`2w/n-J_x`$. In the first row $`G=(1-a)U+aJ_x`$, and in the second $`G=(1+b)U-bJ_x`$. Therefore one may replace the left side of (1) by

```math
\mu\min\left\{2(h-l)/n,\ F(h)-F(l)\right\}. \qquad (3)
```

In particular one can use the simpler same-pair helper at high weights. For central bands of span $`t=h-l=o(v)`$ around half, uniform and disjoint pairs cost $`(1+o(1))\mu t/n`$, adjacent pairs $`2\mu t/n`$.

**Optimality for fixed guard load.** Put $`2t\le v`$ and $`R=\binom{v-2t}2`$. In the first row suppose $`l\ge n-R-t`$, in the second suppose $`l\le R`$. These conditions hold for short central bands as above. Then $`\mu(F(h)-F(l))`$ is the least possible oscillation of $`\mu G+H`$ on the band for **any increasing** real function $H$, even with no size limit or flatness requirement.

To see this, take a matching of $t$ absent edges and add them all. In the first row include every other edge meeting their vertices at weight $l$. In the second include none. Fill to $l$ away from those vertices, possible by the stated inequalities. In the first row the OR on every adjacent pair is unchanged by the addition. In the second the AND on every adjacent pair is unchanged. Indeed a pair contains at most one added edge and the other then has its prescribed value. Thus on these comparable endpoints the raw load already rises by exactly the displayed difference. Every increasing correction preserves at least that rise. The chosen helper attains it. For a law before symmetrization, averaging a proposed correction and load over vertex permutations cannot increase oscillation, so this is also a lower bound before averaging.

One may first cancel dispensable NOTs and then count the mass and orbits of the remaining guards. The optimum above concerns the given score after any such choice. It puts no lower bound on reweighting the output distribution, changing continuations or arbitrary circuit redesign.

## Checks

[Pairs.lean](Pairs.lean) proves the Boolean cuts and pair sum, both real correction identities, and the comparable-endpoint inequality. Checked at Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` using `lake env lean --trust=0 -DwarningAsError=true`. The printed axioms are within propext, Classical.choice and Quot.sound. [pairs.py](pairs.py) checks all 33,856 labelled graphs at $`4\le v\le6`$ for the degree count and extrema, tests five mixtures and all band endpoints there, and exercises 3,445 comparable witnesses up to 32 vertices with exact fractions. The general combinatorics, sampling and cost bounds are hand proofs. The local starting point is [the literal score](../sim-limit-padding/votes.md) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`.
