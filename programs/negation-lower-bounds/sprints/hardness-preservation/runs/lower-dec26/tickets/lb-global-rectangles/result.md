# Balanced Hall transfers force superlinear edge growth

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** Under the [pinned exponential matching bound](patterns.md#price-and-hardness-throughout-this-ticket), arbitrary jointly polynomial positive circuits for native edges **cannot** reduce the gain to $`O(h)`$ at the prescribed large-constant logarithmic scale. The obstruction allows a new shared DAG and new representatives for every forward link. It leaves open other sources of hard single-orbit lists. It gives no new numerical NOT exclusion.

## Statement

Use native HALF-CLIQUE with all $`N=\binom v2`$ edge inputs and threshold $`\lceil v/2\rceil`$. Use binary AND and OR, free wires, inputs, constants and fan-out, arbitrary depth and nonuniform redesign. Write $S$ for the number of gates in the **joint** edge map, counting each once. Put $`r=2h-1`$. Inputs to the map include every $h$-by-$h$ plant of ones on the square of side $r$, with zeros elsewhere, and every complement of a permutation matrix.

Let $Y,Z$ be the edge counts of one fixed native yes orbit and one fixed native no orbit respectively. Require that each plant image contain some representative of the yes orbit and each negative image be contained in some representative of the no orbit. Placements may depend arbitrarily on the entire input. Take the matching exponent $`\gamma`$ of [the price convention (1)](patterns.md) and $`\eta=\gamma/1000`$. For all sufficiently large $h$,

```math
S+N+1\le 2^{\eta h}
\quad\Longrightarrow\quad
Z-Y=\Omega\!\left(\frac{h(\log_2 h)^{1/48}}{\log_2\log_2 h}\right). \qquad (20)
```

In particular $`Z-Y=\Omega(h(\log_2 h)^{1/64})`$. In fact (20) holds for the difference of the two **mean** output weights under uniform negative and plant inputs whenever no plant image is contained in any negative image. The orbit assumption implies this noncontainment by monotonicity of HC. Every plant image has at least $Y$ edges and every negative image has at most $Z$. Thus $`Z-Y`$ dominates the difference of means even if a transfer happened to use different source distributions.

## Why the edge functions cannot collectively save the cost

For a coordinate let $a$ be its acceptance probability on a uniform plant and $b$ its **rejection** probability on a uniform permutation complement. Put $`m=\min(a,b)`$, $`u=1-\max(a,b)`$. Its contribution to the difference of means is $`1-b-a=u-m`$. The following facts have distinct roles.

1. [The two pattern tables (3)–(4)](patterns.md#a-two-sided-table) give $`\sum_i H(m_i)\gt\gamma h/16`$, using binary entropy in bits. Otherwise enumerate typical positive one-sets on coordinates with $`a\le b`$ and typical negative zero-sets on the other coordinates. Noncontainment gives a small **positive** separator of the two typical families. The map is paid once. Amplification under row and column relabelling violates matching hardness.
2. A single small positive test cannot have both densities large. For a qualitative argument see [the projection proof (9)](projection.md). For (20) use [the four-letter comparison (14)–(19)](channels.md) with the [same core selection](projection.md#returning-from-independent-letters-to-balanced-rectangles) and [wire padding](tails.md#free-padding). If both densities exceed $`\theta=(\log_2 h)^{-1/24}`$, one can retain a linear-size hard square for which most plants extend to accepted plants while many permutation complements still fail. A single fixed assignment outside that square gives the forbidden test.
3. Tiny probabilities need a separate estimate because $N$ can be exponential in $h$. Combine (14) with [two correlated plants and two correlated permutations (11)–(13)](tails.md) to obtain the following simultaneous bounds with absolute hidden constants. The second line follows directly from (12) and (13) by bounding their minima by the linear terms.

```math
\begin{aligned}
m&\le\theta,\\[0pt]
m&\le O(u^2+u/r)+2^{-4\eta h},\\[0pt]
m&\le O(u^{4/3}+u/r^{6/5})+2^{-4\eta h}.
\end{aligned} \qquad (21)
```

Here is the summation. Discard from the entropy calculation coordinates with $`u\lt 2^{-2\eta h}`$. Their total entropy is $o(1)$ by $`m\le u`$, (1) and $`H(z)\le z\log_2(\mathrm e/z)`$. Use the value zero at zero. For every other coordinate,

```math
H(m)\le w u,\qquad w=O\!\left(\sqrt\theta\log_2(\mathrm e/\theta)\right)=o(1). \qquad (22)
```

* At $`u\ge\sqrt\theta`$ use $`H(m)\le\theta\log_2(\mathrm e/\theta)`$.
* At $`1/r\le u\lt\sqrt\theta`$, (21) gives $`m=O(u^2)`$. Thus $`H(m)/u=O(u\log_2(\mathrm e/u))`$.
* At $`2^{-2\eta h}\le u\lt1/r`$, put $`q=m/u`$. Then $`q=O(u^{1/3}+r^{-6/5}+2^{-2\eta h})`$. Split the entropy bound divided by $u$ into $`q\log_2(\mathrm e/q)+q\log_2(1/u)`$. The first term is $`O(r^{-1/3}\log r)`$. In the second, $`u^{1/3}\log_2(1/u)=O(r^{-1/3}\log r)`$ by monotonicity in this range. The remaining terms cost $`O(h r^{-6/5}+h2^{-2\eta h})`$. All fit (22). This last step explains the need for an error smaller than $u/r$ in the rarest range.

Take a common positive $w$ in (22). Since $`m\le H(m)`$ for $`m\le1/2`$ and eventually every $`m\le\theta\lt1/2`$,

```math
w(Z-Y)\ \ge\ w\sum_i(u_i-m_i)
\ \ge\ (1-w)\sum_i H(m_i)-o(1)\ \ge\ \gamma h/32 .
```

This gives (20). In particular the argument tolerates coordinates of negative individual gain. It never subtracts an uncontrolled per-coordinate constant. [Counts.lean](Counts.lean) verifies the gain identity and this finite aggregation from the coordinate estimates, the entropy lower bound and the two mean comparisons.

## Pricing a hard forward link and the whole list

First fix polynomial bounds for $S$, the native positive test price $s$ and the inverse requested gap $`1/\delta`$, $`0\lt\delta\lt1`$. Choose a fixed $d$ large enough that eventually $`S+s+N+1\le N^d`$ and $`1/\delta\le N^d`$, allowing the edge-count tests $`s\ge2N^2`$ for the list comparison. Then take

```math
C\gt d/\eta,\qquad h=\lceil C\log_2 N\rceil . \qquad (23)
```

The same conclusions hold for larger $h$. In particular the exponent of the map must be covered **before** choosing $C$.

For each fixed relabelling of native vertices pull back a native test at joint price at most $`S+s`$. Equations (1)–(2) bound its uniform plant-to-negative drop by $`\epsilon_h=2^{-4\eta h}\le\delta`$ with strict inequality for the drop. Choose representatives below and above the respective images. For each fixed relabelling this can only decrease the directed drop. Averaging the relabelling now gives the **uniform laws on the two fixed native orbits**, regardless of the original representative choices. Thus the matching premise genuinely supplies source hardness here, including for arbitrary labelled positive tests. Equation (20) prices the gain forced even in that regime.

In a single-orbit alternating list with every directed drop below one at price $`2N^2`$ or higher, no link can decrease its fixed edge count. A unary prefix counter tests any edge threshold for that price. This applies to the intervening no-to-yes links as well, with the **same** orbit used in the two comparisons at each position. Total increase is at most $N$. The number of forward links satisfying (23) and these map hypotheses is therefore at most

```math
O\!\left(\frac{N}{\log_2 N\,(\log_2\log_2 N)^{1/64}}\right)
=o(N/\log N). \qquad (24)
```

The bound counts qualifying links even if each uses a different map and some other links use different sources. It rules out obtaining the entire fixed-price mixed length by these transfers. An isolated pair supplies no reverse coupling. No such cost estimate for arbitrary pairs after dropping the all-input Hall map requirement is proved here.

## Controls and scope

* The [balanced construction at 038ca8bd9](https://github.com/amcnamara/research-complexity/blob/038ca8bd99a02aeace2cfa2a1eee0880dc72d097/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md) with one changing board has actual gain $`r^2-r-h^2`$. Its disjoint blocks supply reverse inclusions and use fresh vertices. That proof gives pure paths at $`o(v/\log v)`$ and a different sparse construction gives mixed paths at $`o(N/\log N)`$, with sufficiently small constant multiples also possible at fixed exponents under their stated premises. The present bound leaves room above the pure construction.
* The [supervisor's cut at 8cc8a541c](https://github.com/amcnamara/research-complexity/blob/8cc8a541c0bb510a89a6cb15ddc61f6bbb54e16d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/rectangle-cuts.md) gives a stronger quadratic gain for bounded disjunctions of arbitrary conjunctions. The [direct clique comparison](https://github.com/amcnamara/research-complexity/blob/eded748128552b81729d9cd40dd9a013eee809f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-orbits/growth.md) concerns a different source. Equations (20)–(24) impose no description condition on a single output beyond the positive joint price.
* Without relating $C$ to the price, enumerate the $`\binom rh`$ choices of $h$ rows, testing for each whether at least $h$ columns are complete on them. This costs $`O(h^2\binom rh)`$ positive gates by prefix counting and separates the two classes. Use that one bit on all edges of a fixed threshold-size clique, with zero elsewhere. Then the no graph is empty. This is polynomial in $N$ at each fixed $C$ if the degree can be chosen afterwards. It defeats a cost claim with reversed quantifiers and provides no hard pair.
* The noncontainment version works for **any** increasing target. An increasing control with an inexpensive positive circuit cannot receive such a map at the joint price because composing its circuit already separates the source. Neither this fact nor (24) changes the [K3 and HC scoreboard](../../../../../../../negation-bounds.md). What remains for the unrestricted native game is to control hard pairs without a common map on every balanced source input, or construct such pairs with the required reverse links and shared marginals.

## Evidence, external inputs and priority

This is a hand argument with partial checks, pending independent review. The external matching dependency, source scope and cost conversion are in [patterns.md](patterns.md#price-and-hardness-throughout-this-ticket). The proof of (13) uses the published uniform Larsen–Shalev character bound with [the exact specialization and restatement](tails.md#character-estimate-for-13). The qualitative argument uses [Mossel's Gaussian bound](projection.md#retaining-a-random-part-of-a-product). The quantitative proof replaces that step with [the explicit comparison](channels.md). The matching lower bound itself is taken as an external input. No priority claim is made.

On 26 December 2026 I checked the shared program and historical indexes for Hall separators, monotone matching, entropy and orbit projections, including a semantic search with incomplete vector coverage. The [local academic index](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) includes the November 10 CS snapshot, July Crossref links and arXiv metadata through December 25. I checked reference and citation records including the [Cavalar et al. preprint](https://arxiv.org/abs/2507.16105) and [publication](https://doi.org/10.1145/3798129.3800824), the Gaussian comparison, invariance, reverse hypercontractivity and symmetric group character bounds. Coverage of the last topics outside CS is sparse. The local DOI lookups for Mossel and Larsen–Shalev did not resolve to CS records. The posted statements and later restatements are cited in the proofs. The matching literature alone does not give (20).

Five Python replays and fifteen Lean declarations are described alongside the arguments. See [patterns](patterns.md#checks), [slice averages](slices.md#reproduction), [projection](projection.md#checks-and-limits), [tails](tails.md#checks) and [observations](channels.md#checks). Run `Counts.lean` with the [mathlib command](channels.md#checks) substituting that file name. The pinned toolchain is Lean 4.19.0 with trust zero, warnings fatal and printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The probability and entropy estimates, representation theory, circuit prices and asymptotic transfers are not fully formalized.
