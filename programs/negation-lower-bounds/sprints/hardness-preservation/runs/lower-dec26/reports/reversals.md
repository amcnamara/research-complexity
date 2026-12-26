# How many equal-weight pairs can a transcript reverse?

**Structural test for GLOBAL.** Allow arbitrary redesign, depth and fan-out in the [opening model](2026-12-26-095217-startup.md#exact-comparison). An exact circuit for the fixed K3 or native HALF-CLIQUE (HC) on $N$ bits has $B$ binary AND/OR gates and $q$ unary NOT gates including input negations. Constants and wires are free. Use triangular lengths for HC. Logs are binary. Set

```math
K=2^q,\qquad I_N=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]\cap\mathbb Z,
\qquad b=\lfloor N/64\rfloor .
```

Read the inputs to the NOT gates in topological order as a $q$-bit rank $R$, most significant first. For each weight $t$ let $`m_t`$ be the largest number of pairwise disjoint pairs of words $`(y,z)`$ of weight $t$ such that the target $F$ has $`F(y)=1`$, $`F(z)=0`$ and $`R(y)\lt R(z)`$. No word can occur twice. Equal ranks do not count.

**Claim.** Suppose $`G\gt 0`$ weights in $`I_N`$ have $`m_t\le 2^{\lfloor N/128\rfloor}`$. Set $v$ to the graph order for HC and $`\lfloor\sqrt{N/8}\rfloor`$ for K3. For sufficiently large $N$, take any increasing Boolean output on $r$ bits with an ordinary circuit of $s$ gates satisfying $`64(4s+2r+4)\le v`$. On **any** consecutive $d$ layers of its input, for $`1\le d\le\min(r+1,\lceil G/K\rceil)`$, one positive circuit computes this output exactly with at most

```math
B+4q+1+2r^2
```

gates. Its answers outside those layers are unrestricted. The circuit and the address used below may depend on the desired interval. Neither uniform construction nor any assumption about the ordinary size of HC or K3 is needed.

## A comparison with few errors

[GLOBAL's comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) gives each odd cut

```math
P_a=[2R+F\ge 2a+1],\qquad 0\le a\lt K,
```

at positive cost at most $`B+4q+1`$. Fix the complemented address bits and the even-cut flag to its odd setting. A yes is missed just when its rank is below $a$, a no wrongly included just when its rank is above $a$.

**Exactly $`m_t`$ errors are necessary and sufficient on layer $t$.** Every cut errs on at least one endpoint of each reversed pair. For equality, order the words by increasing rank, placing no before yes at ties. When a no is seen, pair it to any unmatched earlier yes if possible. If all no words are paired, cut at zero. Otherwise cut at the rank $a$ of the last unpaired no. At that point all earlier yes words have partners. They have strictly lower rank. No further no of the same rank can occur since it too would have been unpaired. Each subsequent no is paired with a yes seen since the last unpaired no. Thus the errors count exactly one word per constructed pair. This also covers constant layers and missing addresses.

Choose a minimizing address separately for each of the $G$ weights. At least $`\lceil G/K\rceil`$ share one address. Keep any $d$ of these, denoted $`a_0\lt\cdots\lt a_{d-1}`$ in order of **weight**. The one positive circuit at that address makes at most $`(N+1)2^{\lfloor N/128\rfloor}\lt 2^b`$ errors in their union for large $N$.

## Many disjoint images of the same band

Use the [fixed-family construction of LIMIT](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md). The small output is represented by a multipartite compatibility graph for an accepting assignment below the input. Each input labels exactly one anchor edge. For HC the extra vertices form an independent set missing two required singleton parts. For K3 set the two children to opposite endpoints and use the ignored bits. Thus there are $C$ fixed ones, $r$ data coordinates, and $J$ independently adjustable coordinates which cannot affect the output. All other coordinates are zero. The relevant strengthening of the capacity bounds is

```math
C+r+b\le N/3,\qquad C+J-b\ge 2N/3. \qquad (1)
```

For HC let $`k=\lceil v/2\rceil`$. The numbers $p$ of genuine parts before padding and $e$ of excess vertices satisfy $`p,e,r\le v/64`$. The construction gives

```math
\binom{k-p}{2}\le C\le\binom{k+e}{2},\qquad J=(v-k-e)(k-2).
```

For $`v\ge256`$, $`k+e\le 13v/25`$ and $`k-p-1,v-k-e,k-2\ge12v/25`$. Thus $`C+r\le(13v/25)^2/2+v/64`$ and $`C+J\ge 3(12v/25)^2/2`$, giving (1) with $`N=\binom v2`$. For K3 the root takes at most $`N/16`$ bits, and so does each child. Hence $`C+r\le N/8`$ and $`J\ge13N/16`$.

Reserve $2b$ adjustable coordinates in pairs. Set exactly one high per pair by **constants**, with the same choice across every input and weight. The $`2^b`$ choices give disjoint images. For a source interval beginning at $`\ell`$ use the other $`J-2b`$ coordinates to supply

```math
u_i=a_i-C-b-(\ell+i),\qquad 0\le u_0\le\cdots\le u_{d-1}\le J-2b.
```

These inequalities follow from (1), integrality of the weight gaps and $`\ell+d-1\le r`$. Set $`u_0`$ high, tie $`u_i-u_{i-1}`$ fresh coordinates to $`[|x|\ge\ell+i]`$ for each $`i\ge1`$, and set the rest low. The weight on the requested layer is now $`a_i`$. All thresholds share a positive prefix table using at most $`2r^2`$ gates, by updating each count cut with the OR of its old value with the conjunction of the last bit and the preceding cut. No term in the cost depends on the number of images.

Each erroneous word spoils at most one choice of the pairs. Some choice therefore works on **all** words of the requested band. Substitute only that choice into the positive cut. This proves the claim. More generally any one positive answer with **fewer** than $`2^b`$ errors in total on selected whole layers suffices. One word in each image can destroy this counting guarantee at equality.

## Two consequences and a control

* **Fixed target to universal bands.** If at every large allowed length $`G\ge\eta N`$ for fixed $`\eta\gt0`$ in some polynomial design with $`K=O(N/\log N)`$, then [the universal middle-band assertion (M)](https://github.com/amcnamara/research-complexity/blob/8e48723c868a4b07c5624e113a88686a3a46414c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md) holds. For each sufficiently large multiple of four $M$, use $`r=M`$, $`s\le M`$, $`v=640M`$ and $`N=\binom v2`$ or $`8v^2`$ respectively. This supplies a common polynomial for all increasing outputs of that size on $`\Omega(\log M)`$ consecutive layers starting at $`M/2`$. With $`K=o(N)`$ one gets a common diverging width. A subsequence of favorable lengths alone does not justify either schedule. The earlier interval test marks even a single reversal and also uses pairs across weights. This deduction only needs small disjoint packings within individual layers of the fixed target.
* **Finite obstruction under the [native seed premise](../tickets/lb-native/panels.md#seed-premise).** Suppose $`B+4q+1\le N^A`$ for a fixed integer $`A\ge1`$. Take $`m=c(\lceil A\log N\rceil+2)`$ with $c$ from that premise. Then $`G\le Km`$ for large $N$. Otherwise use $`m+1`$ weights to cover the entire $m$-bit seed cube. This step uses no ordinary-size assumption on the seed. In the same graph use $m$ two-choice flag parts, one part per left row with at most three valid choices, and an anchor. Distinct rows must choose distinct partners. Each row choice requires its selected flag to be high in the corresponding flag part. The anchor tests each high flag by its single data edge. Allow all other edges between distinct parts and disallow all edges within parts. A transversal exists exactly for a passing seed. There are at most $`3m+1`$ vertices before padding, within the bounds for (1) eventually. The resulting positive cost $`N^A+2m^2`$ is less than $`2^{\lfloor m/c\rfloor}`$, a contradiction. This controls errors per address even when the separately derived NOT bound is stronger.
* **Redesign.** For $`F=x_1`$ use $`x_1\land(x_2\lor\neg x_2)`$. With rank $`x_2`$, swapping the first two bits gives $`\binom{N-2}{t-1}`$ disjoint reversals on weight $t$. The same output has a zero-NOT design. Large reversal counts for a chosen circuit alone imply no hardness. The missing step is to constrain all small designs of the specified target. There is no change to the unconditional lower budget from this test.

**Checks.** Run `python3 -B reversals.py` in this directory. [Finite replay](reversals.py) compared direct pair packing, the greedy count and every address on 6,561 four-rank histograms. It checked the margins for 9,745 graph orders and both ends of each K3 range, then disjointness and exact weights for 109,200 embedded words with three pairs. These are hand deductions with finite controls. Independent review and priority are open.
