# Pay for the exterior at the same NOT allowance

CERT · circuit · candidate

Here is an implication for **actual physical minima**. It uses the [reviewed raw disagreement](../l3-review-residual/review.md) or the [smaller disagreement](interfaces.md#consequences-for-the-two-decisions). It will apply to a further [component test](components.md) as well. There is no assumption that a cheaper exterior computation keeps the old early producers, output on ignored words, or choice of certified rows.

## Claim

Let a positive network of $`B_0`$ binary gates compute thresholds of an integer $`R\in[0,m-1]`$ and two tests from raw inputs and flags for the exact value of $R$. Require that one test $`A_-`$ rejects every negative and the other $`A_+`$ accepts every positive. The price $`B_0`$ excludes the flag generator. Here $`m=O(P/\ell)`$ and $`B_0=O(P^7)`$, or $`O(P^{7/2})`$ for just the reviewed pair. The gate model and closures are [unchanged](repair.md). The exterior obligation is the **raw** decision only where $`(A_-,A_+)=(0,1)`$.

Take any exterior decision $G$ with $k$ NOTs in one topological order, $`N=2^k=O(P)`$, $u$ binary gates and ordered NOT-input word $p$. Padding by trailing constants if necessary is charged. Use $`k\ge1`$. Mark a word with its required signs attained on the exterior obligation. Sort negative before positive at ties. Write $F$ for one plus the number of positive-to-negative falls, using one also for the empty list. This ignores all signs outside that obligation.

Choose $`0\le b\le k`$. Split the ordered words into consecutive intervals at the falls, cutting just before each next negative word. Further split at every multiple of $`q=2^b`$. Use $`F'`$ for the resulting number of segments. Then $`F'\le F+N/q-1`$. Assume

```math
 g=N-F'\gt0,\qquad m-1\le 7g/16,\qquad
 d=\max\{b,\lceil\log_2(16kN/g)\rceil\}. \qquad (14)
```

With **exactly $k$** NOTs one can supply all flags of $R$ on the **whole raw cube** and the required decision of $G$ on the exterior. The single output $`A_-\lor(A_+\land G_{\rm supplied})`$ is correct on both full closures. Let $U$ count binary gates between two NOTs, and $`T_b`$ count binary gates having a NOT ancestor among the final $b$ NOTs. The total number of gates is at most

```math
 k+u+2dU+(q-1)T_b+B_0+O(N^2+k^2+1). \qquad (15)
```

Both sets of gates are counted physically, including overlap where the same gate needs both kinds of copies. In particular if $`F\le(1-\eta)N`$ for fixed $`\eta\gt0`$, take the least $b$ with $`q\ge 4/\eta`$ for sufficiently large $k$. Then $`g\ge3\eta N/4`$, $`d=O_\eta(\log k)`$ and $`q=O_\eta(1)`$. At the midpoint $`k=\ell-L/2+O(1)`$ the rank condition holds eventually. The same applies anywhere $`N/(P/\ell)`$ tends to infinity, including with unbounded saving from $`\ell`$. At the rival upper endpoint check (14) with its constants.

**With one additional NOT**, no sign hypothesis is needed if $`m-1\le7N/16`$. In (15) replace $k$ by $`k+1`$ in the NOT charge only, use $`q=1`$ and $`d=\lceil\log_2(16k)\rceil`$. These bounds adapt [the earlier interval score](../l3-cube-agreement/interval.md) and [the ordered segment score](../l3-cube-agreement/same.md) from `b57c6cb161fdc32106d56ea9fa0f0b3d7d9a8308`. The new requirement is **simultaneous decoder flags on every input** even with flat segments, including inputs where the old decision can err. The extra cuts in (14) permit that decoding with just a short suffix replay. The one-extra variant changes the constants of the [reviewed joint price](../l3-review-residual/review.md) for a smaller rank relative to $N$.

## Comparisons without a supplied history

For (14) put $`h=k`$, $`D=2^d`$, and let $`I(x)`$ be the segment index, starting at zero. For the one-extra version use $`h=k+1`$, $`I(x)=x`$, $`b=0`$, $`g=N`$. In either case set

```math
 \begin{aligned}
 C(x)&=I(x)+\sum_{i=1}^k\lfloor 2^{k-i}/D\rfloor\lfloor x/2^{k-i}\rfloor,\\[0pt]
 Y&=C(p)+R,\qquad W_0=2^h-\lceil g/2\rceil .
 \end{aligned}\qquad (16)
```

The extra terms total at most $`kN/D\le g/16`$. Thus $`0\le Y\le W_0`$ in both versions. The code $C$ is constant on each segment and strictly increases between them, since any nonzero floor multiplier has its jump grid a multiple of $q$. Truncating $x$ after $a$ high bits loses less than $`2^{k-a+1}`$ in $C$. Indeed $I$ increases by at most one per step. For the other terms, the high floors stay unchanged and the ignored integer divided by $D$ bounds each later loss.

Write $`x^{(a)}`$ for that truncation. Starting at $`l=0`$, for $`0\le j\lt h`$ take

```math
 a_j=\min(k,j+d),\quad
 e_j=\begin{cases}2^{k-a_j+1}-1&a_j\lt k,\\[0pt]0&a_j=k,\end{cases}
 \quad W_{j+1}=\lfloor W_j/2\rfloor+e_j .
```

The comparison asks if $`C(p^{(a_j)})+R\ge l+W_j-W_{j+1}`$. On yes increase $l$ by $`W_j-W_{j+1}`$. This keeps $`l\le Y\le l+W_{j+1}`$ by the truncation bound in the no case. The accumulated scaled errors are less than or equal to $`4kN/D\le g/4`$. Consequently $`2^j W_j\lt 2^h`$, $`W_h=0`$ and $`W_j\ge2^{h-j-1}`$ for $`j\lt h`$ by flooring from $`W_0\ge2^{h-1}`$. Each decrement is positive. Denote the first $j$ answers as an integer by $`H_j(x,r)`$ for a hypothetical word and rank. This is increasing in either argument in the weak sense, by the first unequal answer with identical past. The complete history determines $Y$ by its final $l$. No consecutive-history assumption is needed.

Before comparison $j$ permanently recover through digit $`\max(0,j-d-1)`$. At the final depth $h$ recover through digit $`k-b`$. The previous schedule never runs past that digit. At recovery of digit $i$ let $x$ be the largest word with the current true prefix followed by a zero. For the true history $z$ at that depth $j$, supply as its complemented bit

```math
 [H_j(x,R)\ge z]. \qquad (17)
```

If $`p\le x`$, monotonicity suffices. If $`p\gt x`$, equality of histories would require a width covering the jump from $`C(x)`$ to $`C(x+1)`$. For early recovery $`j=i+d+1\lt h`$, this jump is at least $`2^{k-i}/D=2N/2^j\gt W_j`$ by the nonzero integer multiplier at that boundary. In the last recovery $`W_h=0`$ and the boundary lies between segments by the cuts at multiples of $q$. This proves (17). The old producer using the settled complements gives the other rail. Conjoining these with parent flags gives the two child prefix flags. The outer history flags are produced from each comparison answer and its one paid complement.

For completeness a round with the true previous history $z$ uses the monotone function $`\Phi(x)=[H_{j+1}(x,R)\ge2z+1]`$. It needs only $`a_j`$ high digits. At every visited split with lower last word $x$, feed the old producer's bit $`r_i`$ and tentative complement $`s_i=\Phi(x)`$ into the prefix tree. Already permanent producers use their permanent inputs. Others read these tentative supplies beyond the permanent frontier. Use the terminal $`\Phi`$ on the padded tentative prefix and fold the pairs backwards by

```math
 Z\ \longleftarrow\ (r_i\land s_i)\lor((r_i\lor s_i)\land Z).
```

Up to the first equal pair the visited prefix and old producers are genuine. A pair of ones means $`p\gt x`$ and $`\Phi(x)=1`$. A pair of zeros means $`p\le x`$ and $`\Phi(x)=0`$. Either forces the correct answer. Opposites transmit the tail. Thus the fold supplies the comparison without any assumption on later errors. Every lookup at a fixed hypothetical word and fixed history bound uses just a threshold of $R$ or a constant. Conjoin with the appropriate history and prefix flags and OR. This construction has no input reporting the rank, history, or answers to gap cases.

## A common decoder with flat segments

After the last recovery the high prefix $w$ of $`k-b`$ bits is available exactly on every input. For each $`0\le y\lt q`$ replay the suffix of the old circuit with the last $b$ NOT outputs frozen to the complements of the digits of $y$. Write $`p_0`$ for the true low $b$ bits as an integer. Using the same backwards fold on this pass with those fixed supplies yields both

```math
 L_y=[p_0\gt y],\qquad D_y=[p_0\gt y]\lor([p_0=y]\land G).
```

Use respective tails zero and the frozen decision. Before the first mismatch the simulated producers agree with the real ones. A greater mismatch gives two ones, a smaller mismatch gives two zeros. At equality the decision tail is genuine. No new NOT is needed. This works also at $`b=0`$ with the unmodified decision.

For a segment occupying suffixes $`a,\ldots,c`$ in prefix $w$, use its prefix flag, the lower test $`L_{a-1}`$ (one at $`a=0`$) and the upper test

```math
 [H_h(qw+c,R)\ge z]
```

for the actual complete history $z$. The upper test is exact at that boundary, by (17) with final width zero. Thus exactly one segment is selected everywhere. With $`l(z)`$ the decoded total and $`C_s`$ the constant code of that segment, the flag pair for $z$ and the segment routes to the single bucket $`l(z)-C_s=R`$. Ignore out-of-range buckets. This proves recovery **even on omitted signs**.

Inside the chosen segment take the first positive as pivot or the last word if no positive occurs. Every required negative in the segment is at or below it and every required positive is at or above it. Select $`D_y`$ for the pivot suffix. It has the required sign even at a tie. On unrequired inputs there is no condition on this decoder's decision. This is sufficient because the outer tests use the **exact** flags and need the decision only where they disagree.

## Physical consequence

Build each old binary gate once after its last NOT ancestor is permanent, except those with an ancestor in the suffix, which cost at most $q$ copies in the suffix passes. A temporarily needed gate with last NOT ancestor $i$ and first NOT descendant $f$ can be copied in round $j$ only for $`f-d\le j\lt i+d+1`$, at most $`2d`$ times since $`i\lt f`$. Gates with no NOT ancestor are permanent initially. Gates with no NOT descendant need no temporary pass. All copies respect original order within a layer and include shared producers just once per pass. Folds and prefix trees cost $`O(k^2+N^2)`$ including $`O(qb)`$ for the suffix. The lookups for successive recovered digits sum to $`O(2^h N)`$ by geometric summation over prefix depths. For round $j$ the sum over all tentative depths is $`O(2^{j+a_j})`$, again summing to $`O(2^h N)`$. Segment flags and bucket routing cost $`O(2^h N)`$ in all. This proves (15). The hidden absolute constants include the two final gates. In particular $`s=u+k=o(P^8/L)`$ suffices with fixed relative slack at the midpoint, and $`s\le P^8`$ suffices at any fixed degree above eight. The literal saturated cap requires a separate check.

Let $`s_k`$ be the minimum full size at allowance $k$ before imposing the cap. For **each** eligible exterior redesign of size $`s=u+k`$ satisfying (14),

```math
 s_k-s\le 2dU+(q-1)T_b+B_0+O(N^2+k^2+1). \qquad (18)
```

The same holds replacing $`s_k`$ by the minimum on the original $Z$ if the exterior is the smaller disagreement. A proposed greater net saving on the exterior contradicts absolute minimality. With no sign condition and one extra NOT this bounds $`s_{k+1}-s`$ instead and therefore lower bounds the price $`s_k-s_{k+1}`$ of that extra NOT if the claimed saving at $k$ is larger. For an attempted $`k-1`$ exterior one can likewise return to $k$ by the one-extra rule with $`N=2^{k-1}`$ when its rank condition holds.

The first missing implication is quantitative. Rich patterns on faces force neither the ordered slack **of the cheaper exterior** nor a saving larger than the binary layers and guards in (18). This calculation permits completely new early gates at the exterior. It does not infer that an optimizer of the exterior stays optimal after the lift.

## Checks and distinction from the reviewed result

[Receiver.lean](Receiver.lean) passed Lean 4.19 at trust zero. It proves the final upper test at a segment jump given history monotonicity and the collision implication, exact bucket arithmetic on a flat segment, the pivot implication, the two-rank decoding identity, the active clipped rank equivalence, and single-defect parity cancellation. The six axiom reports use only subsets of propositional extensionality, classical choice and quotient soundness. Scheduling, history bounds, the physical implementation, component construction and geometry are hand arguments.

[receiver.py](receiver.py) tests 11,310 required and 6,300 omitted-sign cases at widths up to three, varying segments, possible ranks and pivot positions. Another 1,200 runs use four, eleven and fourteen old digits with shared dependencies, including permanent recovery and the one-extra version. [reservoir.py](reservoir.py) tests 128,576 active component and unit-marker cases against all possible contribution assignments on four vertices and a hub. It checks 279 domains with a giant and 876 extensions on a ten-vertex prism with one edge removed. A forced path on nine vertices gives exactly the 256 even contribution vectors and no nontrivial proper parity relation.

The [recoding verdict](../l3-review-recoding/review.md) at `7c471e9bb215ef3b527472987a2d50a081694d65` covers one additional NOT on positive chains with a fixed record-range constant. It does not cover the same-count version, the new rank decoder, the residual wrapper or the graph constructions here. No independent verdict on these claims is assumed.
