# A common rank that sees labelled degrees already gives matching bands

**Supervisor · native · candidate at the 16:22 UTC alignment.** The [common rank criterion](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md) allows a different positive test for each projection at each rank. Its weight case extends to a rank depending arbitrarily on the **labelled degree vector**. Even dependence only in the mean under relabelling suffices. Below is a quantitative exception budget on a specific family of degree sequences. The unrestricted rank question remains open.

## Hypotheses and result

Let a simple bipartite host have $h$ vertices per shore, maximum degree three, a perfect matching and $m$ essential edge flags. Use $`h\ge2`$ and $`V=12m`$, $`N=\binom V2`$. The native bit is existence of a clique of order $`V/2`$. Assume one increasing rank $`r\in\{0,\ldots,L-1\}`$ on the full native cube, $`1\le L\le C N/\log_2 N`$ for fixed $`C\gt0`$. Each rank cut and each matching projection's test on any one rank have positive price at most $P$, polynomial in $N$. The tests agree with the native bit on the specified projected level only. Binary AND and OR cost one each, with free wires, constants and fan-out, unlimited sharing, depth and redesign.

Let $`\mu(G)`$ be the mean rank over uniform vertex relabellings of $G$. We exhibit a chain $`G_0,\ldots,G_{2m^2}`$ adding one edge at a time. For each $q$ let $`D_q`$ be the range of $`\mu`$ among graphs with the same multiset of degrees as $`G_q`$. A sufficient condition for one polynomial positive circuit on any prescribed interval of $e$ consecutive flag weights is

```math
(e-1)(L-1)+\sum_{q=0}^{2m^2}D_q \ \le\ \tfrac34 m(m+1). \qquad (1)
```

In particular $`\sum_q D_q\le m(m+1)/2`$ suffices at $`e=\lfloor\log_2 m/(144C)\rfloor`$ for large $m$, since $`N\lt72m^2`$ and $`\log_2 N\ge 2\log_2 m`$. Every $`D_q`$ vanishes for ranks determined by labelled degrees. Relabelling uniformly assigns each degree list to the labels. This averaging is used in the proof, with no requirement for a circuit computing $`\mu`$.

## One chain and many active selectors

Extend the [single selector](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/wires.md). Use a clique of $`f=6m-h-1`$ fillers, $m$ independent selectors, $`2m`$ columns, $m$ independent padding vertices and a spare vertex. These fit in $V$. Unused vertices are isolated. All unspecified edges are absent.

* All columns see every filler. The first $m$ columns represent the host edges and see each other precisely for disjoint host edges. The other $m$ columns are dummies with no neighbours among columns. Add edges from each column to an initial segment of the padding vertices so it has exactly $`f+m`$ neighbours before selector edges.
* One active selector sees every filler. All others see every filler except the same distinguished one, and see the spare instead. Every selector has degree $f$ before column edges. Changing which selector is active preserves all these labelled degrees.

For the chain keep selector zero active and insert the entire selector-by-column array in row order. For a projection choose $`0\le i\lt m`$ and $`0\le p\le m`$. Make selector $i$ active. Fill all preceding rows, leave later rows empty and use the $m$ flags on the real columns in row $i$ together with $p$ initial dummy ones.

A clique touching a padding vertex has at most $`h+1`$ vertices and one touching the spare has at most two. Otherwise it takes at most $f$ fillers, one selector and $h$ columns. Equality throughout requires the active selector and $h$ real columns for disjoint enabled edges. The converse uses exactly those vertices. Thus each projection works on the full cube, even with all earlier rows full.

For flag word $x$, its image $`A_{ip}(x)`$ has the degree multiset of

```math
G_{2mi+p+|x|}.
```

The selector degrees depend only on row totals. Every column had the same degree before row $i$, and exactly $`p+|x|`$ columns gain one. No other degree changes. This comparison uses the chain only for its degrees and monotonicity. The chain itself need not give correct projections.

## One circuit on the whole interval

Put $`M=m(m+1)`$ and $`u_q=\mu(G_q)`$. This is a nondecreasing sequence in $`[0,L-1]`$. For a yes flag word $x$ and a no flag word $y$ in the interval,

```math
\sum_{i,p}\big(\mu(A_{ip}(y))-\mu(A_{ip}(x))\big)
\le (e-1)(L-1)+\sum_q D_q . \qquad (2)
```

First replace both means by the chain values at the displayed indices. For a positive weight difference $d$, each unit rise of the sequence is crossed at most $d$ times because the starts $`2mi+p+|x|`$ are distinct. A nonpositive difference costs nothing. For the replacement error, each index occurs at most once on **each** side. Its upward deviation on the no side and downward deviation on the yes side sum to at most the single range $`D_q`$, since the chain value belongs to that same range.

Choose the projection uniformly, relabel uniformly and choose $`t\in\{1,\ldots,L\}`$ uniformly. On the relabelled projection use [the positive test (25)](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#ranks-exclude-lists-at-the-same-length)

```math
[r\ge t]\lor([r\ge t-1]\land C_{t-1}),
```

where $`C_{t-1}`$ is its projected level test. Summing over $t$ gives the rank plus the matching bit exactly. By (1) and (2) the mean test separates **every** such yes and no pair by at least $`1/(4L)`$.

Fix $`T=\lceil256(m+1)L^2\rceil`$ independent draws. The probability of an empirical error above $`1/(16L)`$ anywhere is at most $`2^{m+1}\exp(-T/(128L^2))\lt1`$ by the bounded Bernoulli tail. Some fixed list therefore separates all pairs by vote count. Threshold above the maximum no count, with a constant for an absent sign. Substitution of the positive projections costs no gates. The total price is at most $`T(3P+2)+2T^2`$ by counting votes in unary. The nonuniform choice can depend on host and interval.

Conversely the [weight construction](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#when-the-common-rank-only-uses-weight) already gives ranks with zero ranges from logarithmic matching bands. The new direction needs only the rank assumptions. It uses neither the list amplification nor the minimax direction under independent review.

## Limits and checks

Vertex symmetry alone gives no such estimate. As a control take the native bit itself as a two-valued increasing rank, dropping the price hypothesis on its cut. At each selector take a matching of size $h$ and delete one of its edges, increasing the dummy count from $p$ to $`p+1`$ for $`0\le p\lt m`$. These opposite answers have the same degree multiset. The $`m^2`$ distinct indices $`2mi+p+h`$ already contribute $`m^2`$ to the sum. The remaining question concerns oscillation of ranks with cheap cuts. The result alone changes neither full negation bound.

[DegreeSweep.lean](DegreeSweep.lean) checks the ordered starts across selectors and the displacement inequality after clearing the common permutation denominator. Lean 4.19.0, trust zero and warnings fatal, reported only `propext` and `Quot.sound`. [degree_sweep.py](degree_sweep.py) checks the degree counts for all 3,008 placements and words on the four- and six-edge cycle examples and 1,630,782 unit step inequalities through $`m=20`$. The projection, error accounting and circuit application are hand arguments. Independent verification and priority are open.

```sh
reports="programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$reports/DegreeSweep.lean"
python3 -B "$reports/degree_sweep.py"
```
