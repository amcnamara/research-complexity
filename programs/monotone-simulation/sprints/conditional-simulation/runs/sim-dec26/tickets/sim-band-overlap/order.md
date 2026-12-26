# Ordered reuse of a K3 window

**BAND · sim-band-overlap · [reuse](../../../../../../OBLIGATIONS.md)**. This is a barrier to an extraction argument. It changes no circuit budget for the target.

## Decision

In the [local argument at the assigned revision](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction), replace the disjoint data by a fresh map at each pivot. Allow arbitrary overlaps, repeated wires, changes of placement in response to previous draws, and fixed coordinates chosen using other draws, even future ones. On an explicit balanced K3 law, **raw placements selected from the past** must still obey $`km=O(n)`$, even with no size charge. The theorem below needs only one bit of past information per output position to stay balanced. It also quantifies how badly that condition must fail to beat the bound.

[A separate information bound](routing.md) handles hidden placements with no such conditioning requirement. It charges their ambiguity given the no image. [Both tests extend](local.md) to positive operations combining growing numbers of bits. A scheme able to hide sufficiently many choices from both tests, or to bypass these laws with other positive tests, is outside this obstruction.

## Interface and independence

Keep the [shared model](../../../../../../../negation-bounds.md) and the same K3 at lengths $m$ and $n$. In the intended implication, ordinary size is at most $`n^A`$ eventually, and **one additional** circuit of size $`S\le n^B`$ uses $q$ NOTs and agrees on every word of a consecutive central window $`[L,L+d-1]`$ at length $n$. Both degrees are fixed. Let $`k=2^q`$. The sought smaller positive circuit must have one fixed polynomial size bound in $m$. Our necessity tests do not assume either circuit exists.

At each of $k$ stages let $`M_i`$ be a positive map from the smaller words to the $n$ physical inputs. It may be random advice for the argument. It sends the yes and no words being tested to the correct labels of the **same** larger K3 within the promised window. Requiring this on the entire smaller window only strengthens the hypothesis. Write

```math
A_i=M_i(Y_i),\qquad B_i=M_i(Z_i),\qquad B_i\le A_{i+1} \quad(i\lt k). \qquad (1)
```

Here $Y$ means yes and $Z$ means no. Order is coordinatewise. We include every graph, recursive, enable and ignored bit. A comparison of weights alone would lose the rank inequality. A single increasing input wire can distinguish a reversed position.

Each map must leave the prescribed pivot marginals unchanged when it is fixed. For the joint rise tests below use independent yes and no draws conditional on each map. Independence **across stages** is unnecessary. In particular this permits independent pairs with the map an arbitrary function of all other pairs. For the original averaging alone only the two marginal laws given each map matter. One may even match successive image distributions separately. In the finite case first specify the joint law at each stage. Starting at the first stage, couple its no image to the next yes image and fill in the rest of that next stage by conditioning on its yes image. Repetition gives (1) with the same stage laws, including an independent fresh yes and no given each map if those laws were specified. Any further condition concerning the past has to be checked in the resulting coupling.

To see which cost is at issue, let $R$ be the ordered binary transcript of NOT inputs and $C$ the signed answer. Each odd test $`[2R+C\ge2j+1]`$, $`0\le j\lt k`$, has positive size at most $S$ by freezing the address. Their sum is $`R+C`$. The sum of the yes-minus-no scores in (1) is at least one by the [telescoping identity (6)](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction). Averaging then selects one fixed stage, test and map with gap at least $`1/k^2`$ on the prescribed law. Thus for **every** law such a scheme with map size at most $P$ would give exact positive size at most

```math
V(S+P)+V(V-1),\qquad V=8(m+1)k^4, \qquad (2)
```

by the same pair reweighting. Marginals suffice for the expected gap even if the law being reweighted has correlated labels. Count every binary gate in each map once, with free wires, constants and fan-out. No advice from the tested word is available when fixing the circuit. Actual positive map costs matter for (2). Giving them for free in the impossibility results below only enlarges the tested class.

## One remembered bit

For each physical position follow (1) separately. Write $`a_i,b_i`$ for its two values. Count a rise $`H_i=[a_i=0,b_i=1]`$ **inside** a pivot. Begin with $`T_1=0`$. Set $`T_{i+1}=1`$ on a rise, clear it on a fall and leave it alone on ties. The bridge changes no memory. Then $`T_i\le a_i`$ and $`T_{i+1}\le b_i`$ by induction. Directly,

```math
T_i+H_i+T_i b_i=T_{i+1}+T_i a_i.
```

Restore the position index $t$. Summing gives the exact accounting

```math
\begin{aligned}
\sum_{i,t}\Pr[H_{it}=1]
 &=\sum_t \mathbb E T_{k+1,t}+\Delta\ \le\ L+d-1+\Delta,\\[0pt]
\Delta&=\sum_{i,t}\mathbb E[T_{it}(a_{it}-b_{it})].
\end{aligned}\qquad (3)
```

Each debit is nonnegative. It counts a fall clearing a remembered rise. It vanishes whenever the current two bits have equal means conditional on $`T_{it}=1`$, vacuously if this event is null. Only this one event per bit and stage is used. In particular it suffices for the conditional pivot marginals **given the map and this event** to still balance the chosen output. For a balanced law, the absolute changes in the two marginals in total variation after this conditioning, averaged over the map and weighted by the event probability, upper bound this debit. This follows by applying each change to that fixed Boolean output.

An important instance allows the nonconstant output functions on the test support to be selected by arbitrary independent initial advice and earlier pairs. At any remaining position the constant value for the pivot may use arbitrary other pairs. With independent pairs, each memory is determined by the advice and earlier draws, since an unknown tie changes nothing. If the map is chosen without the current pair, conditional balance follows. In particular the locations of later data are free to change in response to every earlier pivot. Another instance runs the stages backwards and complements both images, taking $`1-B_i`$ as the first image and $`1-A_i`$ as the second. This keeps (1) and the rise count, with endpoint bound $`n-L`$. The reverse memory gives a separate necessary test for choices made from future pairs. These complements appear only in the accounting.

## A balanced raw law in the actual smaller target

Take $`v=\lfloor\sqrt{m/8}\rfloor`$, $`b=\lceil v/2\rceil`$, $`Q=\binom v2`$ and $`s=\binom b2`$. Use any one weight of the requested middle-third window. Set the two recursive children to opposite endpoints, leaving HALF-CLIQUE on the graph, exactly as in [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7). They occupy at most $`2Q`$ positions. Use graphs with exactly $s$ edges and one fixed ignored filling to reach the requested weight. This fits since $`3Q\le3m/16`$ and at least $`13m/16`$ bits are ignored. The yes graphs are exactly the edge sets of single $b$-cliques. Take $Y$ uniformly from those, $Z$ uniformly from all other $s$-edge graphs. Edge transitivity gives the same marginal $`p=s/Q`$ for every edge in both laws. All other bits are fixed.

Let each physical position be a raw projection or constant on this support. Even allowing repeated copies, every realized map preserving the two labels must carry at least $`Q-1`$ distinct edges. Indeed, if two edges $e,f$ are missing, take a $b$-clique containing $e$ and omitting $f$. There is room to omit a vertex of $f$ outside $e$. Exchange $e$ for $f$. The result is a no graph since two distinct $b$-cliques differ by at least $`b-1\gt1`$ deletions. The observed positions are identical. This argument needs only $`3\le b\lt v`$.

Each carried copy gives a rise with probability $`p(1-p)`$ under the independent pivot law. Even maps chosen differently for each law therefore satisfy

```math
k(Q-1)p(1-p)\le L+d-1+\Delta. \qquad (4)
```

As $`p\to1/4`$ and $`Q=\Theta(m)`$, past-selected placements have $`km=O(n)`$. The same follows for any coupling with $`\Delta=o(km)`$. For $`k=2^{\lfloor\log_2(n/\log_2 n)\rfloor}`$ and $`m\ge n^\alpha`$ with any fixed $`\alpha\gt0`$, a successful design needs $`\Delta=\Omega(km)`$. This remains true at $`d=\lfloor n/4\rfloor`$, where the width ratio diverges. Replacing storage by occasional conditional dependence cannot save this method if its **total** debit is too small. Existence of the proposed signed circuits is a separate question.

## Controls for the hypotheses

**Real overlap.** On eight bits let $g$ be the OR of the two disjoint four-way ANDs. The yes law is uniform on the two words with just one group full. The no law is uniform on the two alternating words. All marginals are half. Consider the increasing host

```math
g(s,x')\lor(h\land g(s,y'))\lor(h'\land g(t,y')) .
```

Here the tails have seven bits. In stage one use $`(s,x')`$ for the first word and set everything else low. In stage two keep the earlier no tail. If its first bit was zero, enable $h$ only and use $s$ for the new first bit. Otherwise keep $s$ high, enable $`h'`$ only and use $t$ for the new first bit. Use the new tail in $`y'`$. Changing one bit of an alternating word leaves $g$ zero. Every map preserves the label on all eight-bit arguments and the bridge is ordered. Half the paths reuse $s$ for the two different pivots. Thus (3) applies beyond disjoint storage. This is a control on the interface, without any K3 implementation claim.

**Loss of order.** Copy the same fair data bit in two fixed successive stages. With independent draws the first no bit exceeds the next yes bit with probability $`1/4`$. Increasing ignored padding cannot repair a reversed coordinate.

**Loss of pivot independence.** Let the yes words be `1100` and `0011` and the no words `1010` and `0101`, uniformly. These are separated by the OR of the two adjacent two-bit ANDs on disjoint pairs. Every fixed raw bit has gap zero. After seeing the pair one can always choose a coordinate high on yes and low on no. This gives apparent gap one and ordered bridges. Fixing that selection loses the asserted advantage.

**Loss of conditional balance only.** On both eight-bit control laws positions one and eight are opposite. Write $`u_i,v_i`$ for independent first bits of the two labels at stage $i$. At one physical position choose the first or eighth wire according to the parity of the earlier $v$ bits and later $u$ bits. Each choice is independent of its own pair. At that position $`b_i=a_{i+1}`$ since both equal the parity of the same list. The expected number of rises is $`k/4`$. Thus conditioning on the map alone cannot justify dropping $`\Delta`$ in (3). This position can be appended as an ignored bit to a disjoint, label-preserving sequence, allowing a spare unit of width. Its position is known throughout, but the choice of wire depends on future data. This example explains why knowing only which positions are used does not suffice for this particular proof.

## Verification and scope

[Order.lean](Order.lean) proves the two memory bounds and the path identity before summing over positions and taking expectations. It also checks the integer inequality used to charge sensitive edges in the local-functions extension. Lean 4.19.0 at trust zero uses only `propext` and `Quot.sound`. [order.py](order.py) checks 4,372 single-position paths through seven stages, all edge swaps at six and seven vertices, both maps of the reuse example on all arguments, and all 4,096 six-stage choices of the hidden bits. Across the latter paths the 6,144 rises equal 2,016 final marks plus 4,128 debits. These are finite controls. The probability arguments, label embeddings and asymptotics are hand proofs.

The motivating comparisons are [Sheshadri v2, Theorem 17 and Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=30), [Fathi v1, Lemma 12 and Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) and [COPY's incidence capacity](https://github.com/amcnamara/research-complexity/blob/8f0fca45466c5466577b0726366cbe46143717f8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md#capacity-before-testing-the-signals). The first two use disjoint blocks and order comparisons in distribution. COPY allows high multiplicity in an incidence table. The test here additionally demands ordered no-to-yes bridges and charges the dependence on the remembered rise. Priority and independent review remain open.

One layer can be handled directly in the assumed ordinary-size model by computing negative literals with thresholds on the other inputs on that layer. Consequently the displayed law tests a proposed universal **placement rule**. A proof allowed to skip it using an easy positive comparison need not incur (4). No general lower bound on positive windows, signed circuits or monotone simulation follows.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap
python3 -B "$dir/order.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Order.lean")
node graph/github_math.cjs "$dir/order.md"
```
