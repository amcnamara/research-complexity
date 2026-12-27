# Exact tests on a path of three sites

Use one report bit and a maximum of $T$ reads. This is a finite control at a larger report rate than the [small-slack theorem](proof.md). For example, the floor permits exactly one bit when $`m=3`$ and $`\eta=1/3`$. The noise and timing conventions are unchanged.

## The pointwise optimum

| Measurement graph besides singletons | $T$ | Minimum worst error over words and positions |
|---|---|---|
| Line | $6$ | $`1025/3072`$ |
| Line | $7$ | $`661/2048`$ |
| Line | $8$ | $`1849227/5832704`$ |
| All pairs | $8$ | $`31165/98304`$ |

Thus seven reads are necessary and sufficient to reach $1/3$ on this line. With eight reads, **uniform average error** can be as low as $`31165/98304`$ on either graph. The pointwise requirement increases the optimum on the line by $`311/17498112`$. The line has two position classes. Averaging over reflections alone cannot exchange the center with an endpoint.

### Lower certificate

Choose the input uniformly and put weights $`(d,n,d)`$ on left, middle and right, normalized by $`2d+n`$. The optimal weighted average lower bounds the pointwise optimum. Fix all tapes and evaluate both possible reports at all three indices. By XOR translation assume the first reconstruction is zero. Translation commutes with the experiment after correcting each noisy reply by the known translation of its noiseless value. Let $C$ be the support of the other reconstruction. Up to reflection, nonempty supports have binary masks $`1,2,3,5,7`$, with the left position least significant. Empty support gives error $1/2$. Short paths can be padded with ignored reads.

Write $`a_i`$ for the position weights, $`g_C(x)=\sum_{i\in C}a_i(-1)^{x_i}`$ and start with integer likelihoods $`w_x=1`$ for each of the eight words. For a fixed $C$ compute the largest unnormalized gain over guessing. At the leaves choose which answer word to send. At an internal node choose one legal query $u$ and include both possible replies. The recursion is

```math
G_C(w,0)=\left|\sum_x w_x g_C(x)\right|,\qquad G_C(w,t)=\max_u\left(G_C(w^{u,0},t-1)+G_C(w^{u,1},t-1)\right).
```

Here $`w_x^{u,j}`$ is $`3w_x`$ if the noiseless answer at $x$ is $j$ and $`w_x`$ otherwise. Coordinates outside $C$ always output zero. Their signed contribution summed over the whole tree vanishes on a uniform word. With $`G=\max_C G_C({\bf1},T)`$ at the root, the optimal weighted error is

```math
\frac12-\frac{G}{2(2d+n)\,8\,4^T}.
```

Only the root may choose $C$, so the reader never needs the query path. Every adaptive choice is included. The optimization charges the same report for all indices.

### Matching pointwise protocols

Track the minimum and maximum middle signed gains $`B_-,B_+`$ among the optimizers of $G$. These omit the middle weight $n$. At a leaf, keep the middle contribution with the sign of the chosen word, allowing either sign at zero total gain. At a sum add the extrema of the two subtrees separately. At a maximum retain only optimizers and take the extreme values among them. The gain in each row below is an integer with denominator $`8\cdot4^T`$ suppressed.

| Graph | $T$ | $`n/d`$ in lowest terms | $G$ | $`B_-`$ | $`B_+`$ | Probability of upper extreme |
|---|---|---|---|---|---|---|
| Line | $6$ | $1$ | $32704$ | $7488$ | $11136$ | $`160/171`$ |
| Line | $7$ | $1$ | $139392$ | $46464$ | $46464$ | $0$ |
| Line | $8$ | $1$ | $575584$ | $151104$ | $188544$ | Impossible to equalize |
| Line | $8$ | $`60/59`$ | $34148000$ | $188544$ | $211200$ | $`311/2136`$ |
| All pairs | $8$ | $1$ | $575584$ | $151104$ | $235936$ | $`3821/7953`$ |

For each achievable row mix the two extreme trees by public coins so the middle gain is $`G/(2d+n)`$. A public fair reflection equalizes the two endpoints, which must then have this same gain. A public uniform XOR mask equalizes inputs, using only the original legal query types. Thus every fixed word and position attains the lower certificate. Public coins choose the decision tree before play. Its queries still adapt to earlier replies. Only one bit is sent. Arbitrary public distributions are allowed here. If coins are restricted to bounded fair tapes, the values hold as infima by dyadic approximation. The strict comparison to $1/3$ survives.

The uniform eight-read line row misses equalization because $`188544\lt575584/3`$. The next row weights the middle slightly more to obtain a strict lower bound and the matching pointwise protocol. The [exact program](control.py) optimizes over all five support masks. Separately it constructs trees for each achievable row with both centers fixed to $`000,111`$, using signed reply counts to determine likelihoods. It enumerates every true input and reply string for these trees, applies the masks and reflections and checks the mixture at each position with rational arithmetic. The second calculation verifies achievability without assuming the first recursion found the correct risks.

## A check on the stopping construction

Use the four votes in [the short path](proof.md#first-test-on-three-positions) at threshold two. Retry on a failed parity check. On acceptance use a fresh uniform public XOR mask on the estimate and report the majority of the three masked bits, reversing the appropriate mask bit at the reader. This cover has error $1/4$ relative to each fixed estimated bit after masking. On timeout send zero. The unused public mask makes timeout error $1/2$.

At threshold two, successive pairs of identical-query replies either cancel or finish the vote. The completion probability is $5/8$, and conditional on completion the vote error is $`1/10`$, independent of the wait. One may generate all pair outcomes even beyond a stop. Each next pair uses the same query twice, so the completion indicators are independent even across vote boundaries. For $i$ votes the odd error probability is $`o_i=(1-(4/5)^i)/2`$. A complete attempt passes with probability $`A=1-o_4=881/1250`$. Conditional on passing, position $i$ is wrong precisely when the prefix and its complement both have odd error. Thus

```math
r_i=\frac{o_i o_{4-i}}A,\qquad (r_1,r_2,r_3)=\frac1{1762}(61,81,61).
```

Under a cap of $`2u`$ reads, draw $`J\sim\mathrm{Binomial}(u,5/8)`$. The probability of obtaining a passed attempt by the cap is $`P=1-\mathbb E(1-A)^{\lfloor J/4\rfloor}`$. Conditional on a timely pass the first accepted estimate still has the displayed risks. The resulting error is $`(1-P)/2+P(1/4+r_i/2)`$.

| Maximum reads | Either endpoint | Middle |
|---|---|---|
| $20$ | $`356570337/1073741824`$ | $`45120989/134217728`$ |
| $22$ | $`1382195073/4294967296`$ | $`175107581/536870912`$ |

At twenty reads both endpoints are below $1/3$ and the middle is above. At twenty-two all positions pass. This evaluates a particular construction. Its extra cost relative to the optimum at three sites is visible.

## Formal coverage and replay

Run from the repository root.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbor-reads
python3 -B "$ticket/control.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Lean](NeighborReads.lean) treats an arbitrary list of physical bits. `edgeCount` proves the number of measurements, `syndrome` proves their cancellation, and `inverse` proves reconstruction by prefix XOR, including the final known zero. `evenGap` proves a distance bound for equal-length lists with the same parity. `twoErrors` proves that a passed vote list decoding incorrectly must differ from the noiseless list in at least two positions. The argument allows arbitrary dependence. The equal-length premise is explicit because the recursion for distance counts only simultaneous entries.

The [driver](formal.py) follows the [pair replay](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/formal.py). It checks Lean 4.19.0 and the manifest of the sibling `math` checkout with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With warnings as errors, `#print axioms` lists none for `syndrome`, only `propext` for `edgeCount` and `inverse`, and `propext`, `Classical.choice` and `Quot.sound` for `evenGap` and `twoErrors`. The statistical model, divergence, stopping, coding and limit arguments are by hand. The Python calculations are finite controls. This is an author check.
