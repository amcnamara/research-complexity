# Matching tribes under the original restriction

**Decision.** The old restriction at triple vertex count fails to keep the mean residual support bounded already at depth two. Charging the number of surviving inputs can overestimate the cost by a polynomial factor. Even the best increasing additive correction to the original guard load can require order $`\log V/N`$ per step at the middle of the smaller cube. This last bound concerns a fixed score and embedding. It does not limit an arbitrary positive circuit.

Use the [plain embedding](../sim-limit-guards/restriction.md#embeddings) at `f2f7757e934c7be460b6883a14b0e3aac6ca46a2`. There are $V=3v$ vertices, $`N=\binom V2`$ edges, $`n=\binom v2`$ data inputs. Split vertices uniformly into three sets of size $v$. Isolate $Z$, make $H$ a clique joined completely to $D$, and leave just the edges in $D$ free. Label $D$ by a uniform bijection to the data vertices. This preserves HALF-CLIQUE (HC), since $`\lceil V/2\rceil=v+\lceil v/2\rceil`$. The number of fixed ones is $B=N/3$. At data weight $w$ the full graph has density $`p=(B+w)/N`$, which at $`w=\lfloor n/2\rfloor`$ is $`p_*=7/18`$ up to $`O(1/V)`$.

Use the [tribes construction of Ben-Or and Linial](https://www.cs.cmu.edu/~odonnell/boolean-analysis/lecture14.pdf#page=4) on the edges of a **matching**, with guard $g$ the OR of $m$ ANDs of $r$ edges each. Assume $`2mr\le V`$. Charge $mr-1$ binary gates. We use a convenient infinite schedule $`v=2mr`$ unless specified. Equivalently the guard is applied to an ordered random matching in the fixed full graph. Nothing in this note assumes that these guards alone provide a successful law.

## What is left on the residual cube?

Independently colouring vertices $Z,H,D$ in equal proportions would give each edge in the matching probabilities

```math
a=1/3\quad\text{fixed high},\qquad b=1/9\quad\text{free},\qquad c=a+b=4/9\quad\text{not fixed low}.
```

For the actual partition a specified colour pattern on $s$ distinct vertices has probability $`\prod_i(v)_{s_i}/(V)_s`$ with falling factorials and colour counts $`s_i`$. Relative to independent colours the factor is $`1+O(s^2/V)`$ for $`s=o(\sqrt V)`$, by expanding the products. This uniform **relative** estimate extends by addition to arbitrary events on those vertices, however rare. It does not justify treating the entire matching as independent.

Let $X$ count semantically relevant residual edges. A slot contributes exactly if free, no edge of its own block is fixed low and no other block is forced high. The remaining bits of that block can then be set high while killing all other blocks, by disjointness. Suppose $`r\to\infty`$, $`r=O(\log V)`$ and $`ma^r\to\lambda_a\lt\infty`$. Then

```math
\mathbb E X=(1+o(1))\,mr\,b c^{r-1}e^{-\lambda_a}. \qquad (1)
```

Indeed for any fixed $j$, the marked slot event in its own block together with $j$ specified other forced blocks has probability $`(1+o(1))bc^{r-1}a^{rj}`$. Divide inclusion-exclusion by $`bc^{r-1}`$. Each fixed truncation converges to the corresponding partial sum of the exponential series for $`e^{-\lambda_a}`$. Odd and even Bonferroni bounds give (1). The zero-limit case also follows by a union bound.

Here are three meanings of balance. Take $`m=\lfloor(\ln 2)q^{-r}\rfloor`$.

| Reference density $q$ | Mean support to constant factors | Consequence |
|---|---|---|
| $`1/2`$ | $`r(8/9)^r`$ | Classical fair-input balance costs vanishing support here. |
| $`1/3`$ | $`r(4/3)^r`$ | Many inputs can remain relevant even though the guard is nearly always high on the central promise. |
| $`7/18`$ | $`r(8/7)^r`$ | On the central promise the guard is balanced and the support grows polynomially in $V$. |

For the second row, near the central data layer take any $`1/3\lt q'\lt7/18`$. During the first $`\delta m`$ blocks with sufficiently small fixed $`\delta\gt0`$, removing the already used vertices leaves density at least $`q'`$, including partway through a block. At most $`2\delta mr+2r`$ vertices have gone and removing $s$ vertices loses at most $sV$ edges. Conditionally each block succeeds with probability at least $`(q')^r`$. Failure of all is at most $`\exp(-\lfloor\delta m\rfloor(q')^r)`$, smaller than every inverse polynomial. Thus on this promise one may replace the guard by one with negligible pointwise error after averaging the embedding, whatever the continuation. Large support by itself need not cost advantage.

## What the raw correction pays in the third row

Suppose an external input-independent law has signed advantage $`\gamma`$, namely success at least $`(1+\gamma)/2`$ on each required word. Each draw has at most one NOT fed by a positive guard $g$. Its output is $y$. With positive continuations $A\le C$ obtained by setting the NOT output to zero and one, respectively,

```math
y+g=(C\lor g)+(A\land g).
```

The mean load $`G=\mathbb E g`$ may be augmented by the mean of additional positive bits. The oscillation test requires the resulting load to vary by at most $`\gamma-\varepsilon`$ on the band, for inverse-polynomial slack $`\varepsilon\gt0`$. This suffices for simultaneous positive thresholding. The variation bound is not necessary for an actual law with favourable margins.

**Comparable endpoints.** Take $`q=p_*`$ and $`\lambda=\ln 2`$. In the central window $`|w-n/2|\le v`$, the probability of an all-high matching of $s$ slots in the full graph is $`p^s(1+O(s^2/V))`$ for $`s=o(\sqrt V)`$, uniformly over graphs. More generally this relative estimate holds for every pattern and every event, because the conditional probability of either colour at step $i$ differs from its product value by $`O(i/V)`$, and both product probabilities are bounded away from zero. It still holds after excluding any fixed two vertices.

Hence $`mp^r\to\lambda`$ and $`G\to1-e^{-\lambda}=1/2`$ by the same Bonferroni argument. When a particular missing data edge is added, it must land in one of the $mr$ slots, the rest of that block must be high, and no other block may be high. Conditional on hitting the slot, the remaining matching is uniform off those two vertices. Thus uniformly in the window,

```math
G(x+e)-G(x)=\frac{mr}{N}p^{r-1}(e^{-\lambda}+o(1))
=\Theta(r/N). \qquad (2)
```

Every increasing additive correction preserves at least this rise. Along a chain across $s$ steps the charge is $`\Omega(sr/N)`$. This persists with the guard as a constant fraction of the draws, since all other guard loads are increasing. With $`\gamma=\Theta(\log N/N)`$ the oscillation test therefore pays for at most a bounded number of weights here.

**Even at equal weights.** This raw load need not be flat. Let $P$ be the probability two independent uniformly chosen present edges meet, counting equality, and $`P_0`$ its complete-graph value. For $L=B+w$ present edges and full graph degrees $`d_i`$,

```math
P=\frac{\sum_i d_i^2}{L^2}-\frac1L,\qquad P_0=\frac4V-\frac1N .
```

The probability $`T_s`$ that a uniform matching of $s$ edges is present equals $`p^s`$ times the ratio of disjointness probabilities for independent present and complete-graph samples. Two distinct pair-collision events have joint probability $`O(V^{-2})`$ even if they share a slot, by conditioning on that edge. Thus for $`s=O((\log V)^2)`$,

```math
T_s=p^s\left(1-\binom s2(P-P_0)+O(s^4/V^2)\right).
```

Insert this into inclusion-exclusion for $G$ with $s=jr$ and write $`z=p^r`$. The result is

```math
G=1-(1-z)^m-(P-P_0)\left[
\binom r2 mz(1-z)^{m-1}
-\frac{r^2}2m(m-1)z^2(1-z)^{m-2}\right]+O(r^4/V^2). \qquad (3)
```

Indeed truncate at $`j=\lceil\ln V\rceil`$. The next Bonferroni term is at most $`2(mz)^{j+1}/(j+1)!`$, superpolynomially small. The absolute errors sum to $`O(r^4/V^2)`$ by the bounded fourth moment series $`\sum_j j^4(mz)^j/j!`$. Extend the two main series to $m$ at negligible cost and differentiate the binomial identity using $`\binom{jr}2=j\binom r2+r^2\binom j2`$.

The bracket divided by $`r^2`$ tends to $`\lambda(1-\lambda)e^{-\lambda}/2\gt0`$. At middle weight a no data graph can be complete balanced bipartite minus a partial matching, with almost equal degrees. A yes graph can keep a $`v/2`$-clique and place all $w$ edges within $`\lceil3v/4\rceil`$ vertices. The difference in squared degree sums is $`\Theta(v^3)`$ by the isolates. It is unchanged by adding $v$ to every data degree and adjoining identical filler degrees. Thus at equal weight the raw load on yes is **lower** by $`\Theta(r^2/V)`$. Formula (3) gives the matching upper order for variation. This comparison only uses the guaranteed margin, with no claim of a law achieving equality in the margin test.

## An exact positive correction

This construction works for any identical monotone block on $r$ matching edges with product acceptance probability $`Q(p)`$ and $`r=o(\sqrt V)`$. Write $K$ for the number of true blocks and $`\rho=(V)_{2r}/(2N)^r`$ for the probability that $r$ independent complete-graph edges have disjoint endpoints. Then $`\rho=1-O(r^2/V)`$.

1. Add $`(K-1)_+`$ using the positive cuts $`[K\ge j]`$ for $`2\le j\le m`$. The original guard plus these cuts equals $K$.
2. Independently sample $r$ full edge positions with replacement. Pay $`m/\rho`$ times the positive block bit on these positions **only on a collision**. The collision is determined before the input. For large $V$ an external coin of probability $`1/(2\rho)`$ and $2m$ paid copies of the bit suffice.

The resulting expected load is exactly

```math
F(w)=\frac m\rho Q((B+w)/N). \qquad (4)
```

Indeed the disjoint contribution to $Q$ is $`\rho`$ times one original block mean. This proof needs no independence between distinct blocks of the original draw or between the guard and its continuation. For the AND block, $`Q(p)=p^r`$. Thus (4) has step size $`\Theta(r/N)`$ in the window, attaining (2) up to constants with **zero** equal-weight variation.

The block votes cost one charged copy of the original blocks, a counting table of $`O(m^2)`$ binary gates and one extra block. The two continuations cost at most twice the draw cost. Score range is at most $`3m+2`$. For a polynomial range $R$ and inverse-polynomial slack $`\varepsilon`$, sampling $`\lceil128(n+1)R^2/\varepsilon^2\rceil`$ draws, then counting positive bits, costs one polynomial degree for polynomial mean size by [the simultaneous argument](../sim-limit-guards/pairs.md#positive-score-and-simultaneous-accuracy). External randomness disappears on fixing one successful list. Hence the price in (2) is a property of this embedding and additive correction, and the much larger (1) would be an unnecessary charge.

## Checks

[tribes.py](tribes.py) checks (1)'s finite marked-slot inclusion-exclusion before taking limits against 498,990 labelled partitions at 27 parameter choices. It also compares direct OR counts and (4) on eight graphs and 45,360 ordered block pairs. [Tribes.lean](Tribes.lean) checks the count and collision identities, comparable-endpoint inequality and binomial weight identity. Use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` via `lake env lean --trust=0 -DwarningAsError=true`. Printed axioms are within propext, Classical.choice and Quot.sound. The asymptotic estimates and circuit applications are hand arguments.
