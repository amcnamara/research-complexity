# A rank with negative loss and a bounded-error reader

Use precisely the [split witness](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md) at `685857b2dca21f2aaccef4bd97edf01340266f74`. The rank to be read is deterministic and increasing on all labelled graphs. For every designated old value there will be just **two** possible answers on its promise. They can be distinguished with error at most $`1/4`$ by sampling 625 vertex pairs. On every actual reset the terminal no scores one **less** than the following initial yes, even with arbitrary individual relabellings. All rank cuts and projected level tests have polynomial positive size. This construction uses $`O(N)`$ levels. See [the exact price refinement](price.md) and [the separate capacity comparison](capacity.md).

## Which graphs share an old value?

Write $`M=m^p`$, $`p\gt4`$ fixed, $`q=m^{p-4}`$, $`b=m^4`$, $`k=1024M`$, $`V=2k`$, $`N=\binom V2`$, $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$. Use sufficiently large $m$. View a graph as an edge vector $x$ and write $`W=|x|`$. Let $a$ be the fixed source yes weight and $C$ the high pin count outside the $`M^2`$ data positions. The [parent estimates](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md#how-much-room-the-array-leaves) give
```math
0.90 k^2\lt C\le C+M^2\lt1.15 k^2 .
```
Retain the original thresholds
```math
a_0=\lfloor0.70 k^2\rfloor,\quad b_0=\lfloor0.85 k^2\rfloor,\quad
\alpha=C+q(a+1),\quad \beta=C+M^2-q(m+1)+qa+1 .
```
Here $`H=\lfloor K/3\rfloor`$, $`h=\lfloor H/4\rfloor`$ is the parent's $`h_*`$, and $`B_0`$ is the number of old middle levels, with $`H\le B_0\le K`$. For $`0\le i\lt H`$ let
```math
j_i=i+(B_0-H)[i\ge\lfloor H/2\rfloor],\qquad v_i=L_-+j_i .
```
The old rank is $r$, with $`L_-`$ lower levels. Its promise $`\mathcal C_{v_i}`$ requires $`r(\sigma x)=v_i`$ for **every** permutation $`\sigma`$.

Use the following positive statistics of the parent.

* $Z$ means no isolates. Let $u$ count vertices marked by degree at least $`k-1`$. Use $`P=[u\gt n]`$, $`Q=[u\gt k+2f]`$ with $`n=k+l`$, $`l=\lceil\log_2 K\rceil+\lceil\log_2(M^2+1)\rceil+1`$, $`f=5t^2-4t`$, $`t=\lceil R^4\rceil`$. Thus $Q$ implies $P$.
* $D$ encodes in base $`N+1`$, most significant first, $u$, the number of edges with both ends marked and the number with at least one end marked. The target $`D_*`$ encodes $`n,\binom n2-3l,C`$. In particular $P$ implies $`D\gt D_*`$. At equality the marks and the two edge masks form a positive report of fixed weight. Use the [invariant code](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md#an-interval-with-a-single-polynomial-positive-answer-test) $`j(x)`$ with out-of-range codes sent to zero, so $`0\le j(x)\lt B_0`$. Any prescribed predicate of this code is positive at polynomial price on the equality set. Equality itself need not be tested positively.

Define the following three disjoint regions.
```math
\begin{aligned}
\mathcal A&=\{Q=1,\ Z=0\},\\[0pt]
\mathcal B&=\{Q=0,\ Z=P=1,\ W\lt b_0\},\\[0pt]
\mathcal D&=\{Z=1,\ W\ge b_0,\ D=D_*\}.
\end{aligned}
```
The old [middle cuts (8)](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/selection.md#constructing-the-starting-rank) with the [specified replacements](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md#spread-the-two-comparable-values-over-two-intervals) give this exhaustive table of necessary conditions for $`\mathcal C_{v_i}`$.

| Region | Consequence of the reported value |
|---|---|
| $`\mathcal A`$ | Either $`j_i\lt h`$ and $`W=\beta+j_i`$, or $`j_i\ge B_0-h`$ and $`W=\alpha+1+j_i-B_0`$. |
| $`\mathcal B`$ | $`W=a_0+i`$. |
| $`\mathcal D`$ | $`j(x)=j_i`$ and $`W\ge C`$. |

Indeed in $`\mathcal A`$ the old cuts reduce to the endpoint thresholds $`T'_j`$. In $`\mathcal B`$ the old offsets are strictly increasing in the indicated weight index. In $`\mathcal D`$ only the code is read. Elsewhere there is no transition from one to zero among the middle cuts. Necessity uses even just the identity permutation. In the last two rows the indicated conditions are also sufficient under every relabelling. We never assume that the old off-promise circuits have invariant outputs.

## Put the code at the corresponding endpoint weight

For all $`0\le j\lt B_0`$ put
```math
e_j=\begin{cases}
\beta+j & j\lt B_0-h,\\[0pt]
\alpha+1+j-B_0 & j\ge B_0-h .
\end{cases} \qquad (1)
```
These are distinct integers. The first part also supplies arbitrary distinct positions above $`\beta+h-1`$ to offsets having no counterpart in $`\mathcal A`$. Since $`K=o(k^2)`$, eventually
```math
a_0+H\lt b_0\lt \alpha-h+1\le\alpha\lt\beta,\qquad
\beta+B_0\lt N.
```
In particular no $`e_j`$ lies strictly between $`\alpha`$ and $`\beta`$.

Define positive outer cuts
```math
G=Q\lor\big(Z\land(P\lor([W\ge b_0]\land[D\ge D_*]))\big),\qquad
F=(Q\land Z)\lor(Z\land[W\ge b_0]\land[D\gt D_*]).
```
They satisfy $`F\le G`$. The region $`G=1,F=0`$ is exactly the union of the three rows. To check this, first take $`Q=1`$, forcing $`Z=0`$ there. Otherwise $`Z=1`$ is needed. Then $`P=1`$ requires $`W\lt b_0`$ since $`D\gt D_*`$, while $`P=0`$ requires $`W\ge b_0,D=D_*`$.

Set $`U=N+1`$. Use the integer rank
```math
t_0(x)=
\begin{cases}
W & G=0,\\[0pt]
U+W & x\in\mathcal A\cup\mathcal B,\\[0pt]
U+e_{j(x)} & x\in\mathcal D,\\[0pt]
2U+W & F=1 .
\end{cases} \qquad (2)
```
The reversal of order in (1) causes no monotonicity issue. For $`0\le w\le N`$ the cut at $`U+w`$ is
```math
F\lor(Q\land[W\ge w])\lor(Z\land P\land[W\ge w])
\lor\big(Z\land[W\ge b_0]\land[D\ge D_*]\land [e_{j(x)}\ge w]^+\big).
```
The final factor is a positive implementation on $`D=D_*`$. When it is needed, that equality holds. If $`D\gt D_*`$ and its other guards pass, $F$ is already one. Cuts at $w$ and $`2U+w`$ use $`G\lor[W\ge w]`$ and $`F\land[W\ge w]`$ respectively. This verifies all cuts on the full cube.

For every allowed projection $`\pi`$ and native weight $w$, let $`E_{\pi,w}`$ be the polynomial positive agreement test at weight $w$. It exists by the [fixed-weight proof](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/selection.md#constructing-the-starting-rank). Read the essential matching flags from representatives, and in an ordinary polynomial-size matching circuit supply both input rails by counting the other ones among **all** native bits. Use the [code-region answer test](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md#an-interval-with-a-single-polynomial-positive-answer-test) $`E_*`$ on $`D=D_*`$. At a middle level $`U+w`$ take
```math
\big((Q\lor(Z\land P))\land E_{\pi,w}\big)
\lor\big(Z\land[W\ge b_0]\land E_*\big).
```
Exactly the first guard holds on $`\mathcal A,\mathcal B`$ and exactly the second on $`\mathcal D`$. At either outer level use $`E_{\pi,w}`$. This proves correctness on each entire projected level, including inputs outside the designated sets. The tests have a single fixed polynomial bound, separately per projection and level.

## The graph is fixed before any coins are drawn

On $`\mathcal C_{v_i}`$ the two possible outputs of (2) are
```math
U+a_0+i,\qquad U+e_{j_i}.
```
The first has $`W/N\le 9/25`$ eventually. In the other case the **actual** weight is at least $`\min(C,\alpha-h+1)`$, giving $`W/N\ge11/25`$ eventually. These follow from $`N=2k^2-k`$, $`H=o(k^2)`$ and the pin bounds. In particular a code graph can have many different weights without changing the answer. It is unnecessary to distinguish a code graph from an endpoint graph.

Draw 625 unordered pairs of different names, independently and uniformly with replacement. Query the union of their endpoints and use only the sampled bits, counting repeated samples with their multiplicities. The number of distinct names is at most 1,250, within $`\lfloor V/16384000\rfloor`$ eventually. Output the second answer when the sample mean is at least $`2/5`$, the first otherwise.

For each fixed promised graph the observations are independent Bernoulli variables of mean $`W/N`$. The sample mean has variance at most $`1/(4\cdot625)`$. Each error requires deviation at least $`1/25`$, so its probability is at most $`25^2/(4\cdot625)=1/4`$. The distribution of trees can be identical for all indices apart from the two output labels. It is nonadaptive. No graph is chosen after inspecting the sample.

## Every actual reset lies in the open interval

At a boundary in the [original experiment (32)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes), each of the $M$ physical rows after $z$ visits has exactly
```math
qa+1+z\big(q(d+1)-1\big)
```
high bits. Here $`d\ge0`$ and the capacity condition is $`\lceil T/M\rceil(d+1)\le b-m-1`$. Thus the row count is between $`qa+1`$ and $`M-q(m+1-a)+1`$. All rows count, including the inactive ones. Put $`d_*=q(m+1-a)-1\gt0`$. The common physical weight on both sides satisfies
```math
\alpha=C+q(a+1)\lt C+M(qa+1)\le W
\le C+M(M-d_*)\lt C+M^2-d_*=\beta . \qquad (3)
```
The left strict inequality uses $`M\gt q`$. Every array graph lies in $`\mathcal A`$. Therefore $`t_0`$ already gives **zero** loss for every pair of labellings, throughout the original coupling. No change is made to the data, prescription laws, forward laws or relabelling.

For a strict reversal use the [parent positive cut](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/mask.md) $B$ accepting every terminal no and rejecting every initial yes on all labellings. Set
```math
s(x)=2t_0(x)+[U+\alpha\lt t_0(x)\lt U+\beta]\,(1-B(x)). \qquad (4)
```
At each affected $`t_0`$ level all inputs have the same physical weight, since no code is assigned there. In fact they are all in $`\mathcal A`$. Thus the added bit is constant along comparable pairs of equal $`t_0`$, and its positive implementation on that level follows by the same fixed-weight two-rail substitution. For the odd cut at $`2w+1`$, OR $`[t_0\ge w+1]`$ with $`[t_0\ge w]`$ AND this local bit at $w$, using zero when unaffected. Even cuts are old cuts. Every new level identifies one $`t_0`$ level and reuses its test with no extra gates. All designated sets are unaffected by the added bit. Simply double the two labels in the reader.

For every actual terminal no $X$, next initial yes $Y$ in the given coupling, and every pair of permutations $`\sigma,\tau`$, (3) and (4) give
```math
s(\sigma X)-s(\tau Y)=-1 . \qquad (5)
```
This disproves the proposed universal bounded-error implication for a fixed sufficiently large test degree, even with polynomial positive cuts and fewer than $`6(N+1)+1`$ available levels. It leaves the logarithmic saving in the number of levels to a separate question.
