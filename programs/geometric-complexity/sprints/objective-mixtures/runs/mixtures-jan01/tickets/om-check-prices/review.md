# Fixed frequencies and one common maximizing vertex

[Historical proof, lines 21–88](https://github.com/amcnamara/research-complexity/blob/5cb26f97436ee5a16be9c8e44627db583e8f5ff2/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md#L21-L88) · [Independent Lean checks](Vertex.lean) · [Exact tests](endpoints.py)

| Question for the specified fixed layout | Verdict |
|---|---|
| Valid probabilities and unchanged single-label frequencies | **Confirmed**, including the upper endpoints for both parameters. |
| $`Q=Z_0`$ | **Confirmed.** The nonnegative rank is at least $`(3/2)^{r-1}`$. The same parabola indices win in every row. |
| $`Q=Z`$ | **Confirmed.** The same lower bound holds for every fixed translation $`L\gt0`$, including an exact tie. A common maximizing vertex suffices even when the maximizing faces differ. |

This is the historical review linked through `om-switch`. I previously saw the sprint prediction, comparison discussion, references to these examples and the rectangle argument while checking `om-check`. I recorded that exposure before opening the price-mixture proof. After freezing I also recorded the predicted section difference before inspecting the pinned bytes. I tested the endpoints, varying ties, the passage from generators to actual vertices and the effect of removing the common step size. The reviewed file at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` has SHA-256 `ed0529aa52cff0bb58186f7bbd38cca3dc622cb1a0657c1a569d3b2fb6dfebd3`.

## Mixtures

Take $`r\ge2`$, $`k=3r`$, an $r$-set $A$, distinct pins $`p,p'\in A`$, spare $`z\notin A`$, and $`U=[k]\setminus(A\cup\{z\})`$. Write $`D_a=A-a+z`$ and $`L_i=A-p+i`$ for single replacements. Put $`\beta=\alpha/(3r)`$, with $`0\lt t\le\beta`$, $`0\lt\alpha\le(K-H)/(2K)`$ and $`K\gt H\gt0`$. For each $r$-set $`B\subseteq U`$ the signed perturbation gives the following complete mass list.

| Mask | Mass per mask |
|---|---|
| $A$ | $`1-\alpha+\beta+(r-1)t`$ |
| $`D_p`$ | $`\beta+(r-1)t`$ |
| $`D_a`$ for $`a\ne p`$ | $`\beta-t`$ |
| $`L_i`$ for $`i\in B`$ | $`\beta-t`$ |
| $`L_i`$ for $`i\in U\setminus B`$ | $`\beta`$ |
| $B$ | $t$ |

The replacements are distinct by the inserted and removed labels. Each retains at least one anchor label, whereas $B$ has none. There are $`3r`$ baseline masks and the change in total weight is $`t(1+r-1+r-r-r)=0`$. Every mass is nonnegative. Summing the weights containing a given label yields

```math
 \Pr(i\in C)=
 \begin{cases}
  1-2r\beta & i=p,\\[0pt]
  1-\beta & i\in A\setminus\{p\},\\[0pt]
  r\beta & i=z,\\[0pt]
  \beta & i\in U .
 \end{cases}
```

For example $p$ is missing on $`D_p`$, all $`L_i`$ and $B$, with total missing mass $`2r\beta`$. In $U$ the reduction on $`L_i`$ is exactly restored at $B$. The frequencies are independent even of $t$. In contrast, the joint frequency of a pair inside $U$ is $t$ if both labels belong to $B$ and zero otherwise.

## Comparing the two lists

Scores are linear prices on points, extended linearly in the mixture. This is the [original two-section construction](https://github.com/amcnamara/research-complexity/blob/df2bda53d9fc1ff293352cff7913c42c863e0332/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-payment.md#two-sections-of-a-common-addition) with its $`M=2K`$ and offset coefficient $H$. I use the stated scores directly. The proof needs only the two-value single and pair slots, arbitrary constant integer slots in range, and the prescribed translation and zero scores. No comparison with a different layout or external upper bound is needed.

In a slot with range $`[a,b]`$ set $`h=b-c(A)`$ and $`d=c(A)-\mathbb E c(C)`$. The integer $h$ is an allowed index since $`0\le h\le b-a\lt 2^{\lceil\log_2(b-a+2)\rceil}`$. Constant slots have $`d=0`$. Every varying slot has $`\lvert d\rvert\le1-\lambda_B(A)\lt\alpha`$, strictly even when both parameter bounds are equalities. Its sign is weakly positive at an upper anchor coefficient and weakly negative at a lower one.

For tilt $`u\in\{0,H\}`$, the score at index $`h+m`$ is $`2K(h+m)(h+d)-K(h+m)^2+u(d-m)`$. Subtract the score at $h$ **in the same list**. The difference is

```math
 m(2Kd-Km-u).
```

For integer $`m\ge1`$ the parenthesis is strictly negative. For $`m\le-1`$ it is strictly positive since $`2Kd\gt H-K`$. Thus each list has exactly one winning index. In $`Z_0`$ choose the sum of its $P$ points at these indices. This proves a common maximizer for the first body.

In each slot of the second section the tilted score at $h$ exceeds the untilted score by $`Hd`$, possibly negative. Choose the tilted point at upper anchor coefficients and the untilted point otherwise, choosing either for constant slots. At zero drop both work. This gives a single sum independent of $B$. Use one fixed point in the optional zero-scoring simplex and include the translation.

## Which section wins?

The support advantage of $`Z_1`$ over $`Z_0`$ is $`H\sum_i\max(d_i,0)-L`$. One independent way to see its constancy is to permute $U$ while fixing the anchor and spare. This transports the distributions between any two rows and permutes the varying slots with their anchor values. It need not act on the polytopes themselves.

For an explicit threshold, the fixed weak signs let us average positive drops mask by mask. A mask meeting $A$ in $j$ labels loses $`r-j`$ positive singles and the same number of negative singles, plus $`\binom r2-\binom j2`$ pairs. The replacements therefore each contribute $`r+1`$ and $B$ contributes $`2r+\binom r2`$. The total mass of replacements is $`(3r-1)\beta-rt`$. Hence

```math
 h_{Z_1}(\lambda_B)-h_{Z_0}(\lambda_B)
 = H\left((3r-1)(r+1)\beta-t\binom r2\right)-L
 = L_*(t)-L .
```

This number is the same on every row for fixed parameters. For $`L\gt L_*(t)`$ use the first section's sum. For $`L\lt L_*(t)`$ use the second. At equality either works. This proves a common maximizer in the hull $Z$.

**Vertex issue.** The sum just chosen might be a nonvertex of the final body. Express it once as a convex combination of that body's vertices. On every row the corresponding combination of nonnegative support deficits equals zero. Every vertex with positive weight therefore wins on every row. Fix one such vertex $`q_*`$. This argument permits coincident scores, ties, a simplex with invisible directions and arbitrary dependencies among the generating points. It applies separately to each body.

## From all columns to a rectangle bound

Use the columns $`(V_Y,q_*)`$ with $`V_Y=\{p,p'\}\cup Y`$, $`Y\subseteq U`$. Every baseline mask hits one or two positions there. In particular $`L_i`$ keeps the second pin even when $`i\notin Y`$. Only the added mask contributes, giving exactly

```math
 t\,g(\lvert B\cap Y\rvert),\qquad g(j)=(j-1)(j-2)/2.
```

Restrict $Y$ to a fixed $`(r-1)`$-set $S$ of free labels in $U$. Every trace $`X\subseteq S`$ extends to an $r$-set $B$ by adding $`r-\lvert X\rvert`$ of the $r$ remaining labels. Keep one such row per trace. Any factorization of the full table restricts to this submatrix with the same factor indices. Thus retaining losing vertices and every tie poses no extra assumption.

Each factor's positive support is a rectangle missing every single hit, and the rectangles cover all $`3^{r-1}`$ disjoint pairs since $`t\gt0`$. For completeness, split a rectangle's disjoint pairs by the last two membership bits and project off that coordinate. The projections of types $10$ and $01$ cannot overlap since crossing their original lifts would make a singleton hit. The union of type $00$ with either one is the disjoint portion of a smaller rectangle avoiding singleton hits, by fixing the opposite last bit to zero. The sizes of these two unions sum to at least the original count. Induction from the empty set gives at most $`2^{r-1}`$ per factor. This proves both claimed bounds.

## Adverse checks and coverage

* In a slot for a pair inside $U$ the two lists tie at their winning index exactly when $B$ omits at least one member. Thus tied generators can vary even when a common point survives.
* The fixed step matters to this argument for $Z$. Take $`r=2,K=2,H=1,\alpha=1/4,L=19/32`$. At $`t=1/48`$ and $`1/24`$ the thresholds are respectively $`29/48`$ and $`7/12`$, strictly on opposite sides of $L$. Using these steps on different rows preserves singles but forces disjoint winning sections. A common maximizer would have to belong to both sections, impossible at a strict comparison. This challenges the common-point inference with variable steps only. It gives no upper bound on rank.
* [Exact arithmetic](endpoints.py) checked 1,476 parameter cases, 6,372 mixtures, 36,672 word entries and 390,528 slot instances for $`2\le r\le5`$, including all anchor, ordered pin and spare choices for $`r=2`$. It maximizes each list independently, checks three translation regimes, and includes singleton, interior and endpoint constant slots. These are finite checks of the score argument.
* [Vertex.lean](Vertex.lean) checks strict integral displacement, a common vertex from one simultaneous convex decomposition, and the rank inequality given the support bounds, combination, trace and table equations. [Replay](replay.py) builds the pinned `Mixtures`, `ExitRows` and `PortBuckets` sources. All three new declarations used only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. The original `mixtures.py --lean` also passed. The mass calculation, construction of the winning sums, geometric hypotheses and trace choice are hand arguments.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-prices
python3 -B "$d/endpoints.py"
python3 -B "$d/replay.py"
```

## Comparison and limits

The rectangle step is [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), used here in the [earlier trace form](https://github.com/amcnamara/research-complexity/blob/00eb0698031175440f45d71683aa99e186926eb5/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/exits.md#a-quantitative-bound-on-actual-indices). The [old complete-column comparison](https://github.com/amcnamara/research-complexity/blob/4da9a12d2695bc44a1b1b56aa968f02750b50a3a/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) concerned pure prices under its own scales. The checked change is one common vertex on the specified mixtures for each of the two bodies. I searched the program records for common winners and fixed frequencies and the semantic and academic indexes for unique disjointness and rectangle covering. I checked references and citing records for arXiv 1307.3543 and [the journal DOI](https://doi.org/10.1007/s00454-014-9655-9) using arXiv 316 updated through 29 December 2026, S2AG CS v2 of 10 November, July Crossref matches and selected OpenAlex data of 30 December. The citation graph is partial and I used the preprint version of the proof. Priority is open.

The verdict excludes later SWITCH work, the general projected vertex count, arbitrary redesign and a transfer of either specific body to different ambient prices. To apply this test after redesign one would still have to find enough rows sharing a maximizing point or charge the cost of preventing such a choice. No unrestricted conclusion follows here.
