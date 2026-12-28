# A separator whose rank must fall on every hard step

**SPREAD · reuse · candidate.** One circuit on the [fixed ordered split family](../../../../SPRINT.md) defeats the [partial agreement test](../../../../CONTROL.md) at every prefix depth through roughly $`\log_2(P/\log_2 P)`$, for blocks hard at the eighth-power cap. Even scores chosen **after** inspecting the product and the selected words cannot give an unbounded improvement in that test. This concerns what one can assert for **every implementation**. It does not determine the optimal NOT count.

## Quantifiers and bound

At every sufficiently large order fix all host choices first, including the first-core-vertex singleton charge. Put $`P=16v`$, $`\ell=\log_2 P`$. On the binary edge-address ports accept every superset of a coherent assignment and reject every subset of the enabled tuples of common two-entry edge tables with the prescribed vertex parities. Gap answers are free. Use deterministic nonuniform circuits, counting each physical binary AND, OR and unary NOT once, including input complements. Inputs, constants, wires, fan-out and depth are free.

There is a zero-error separator with $`s=O(P^6)\le P^8`$ gates and $`k=\ell-O(1)\le\lceil\ell\rceil-16`$ NOTs with the following property. Choose **any** one substitution of positive wires and constants, allowing arbitrary repetitions. It maps all-positive combinations of independent blocks to positives and combinations with one negative and all others positive to negatives. In particular this includes the full conjunction promise. Each block has a designated set of positives including its all-ones point and a set of negatives. They need not be identical across blocks. Assume each such pair has no binary monotone separator of size at most $`P^8`$.

Start with every block at its top. Choose any fresh block, replace it by a designated positive minimizing the actual NOT-input word, and keep it there. Allow the order, stopping time and all tie choices to be adaptive. Write $`a_0,\ldots,a_m`$ for the resulting binary words interpreted most significant bit first, including the start. For **every** prefix $u$ of length $`j\le k`$,

```math
 \#\{i:u\text{ prefixes }a_i\}
 \le 1+\left\lfloor\frac{2^{k-j}-1}{\lfloor\ell\rfloor}\right\rfloor .
 \qquad (1)
```

For arbitrary nonnegative prefix weights supported through depth $J$, write $g$ for the sum along a word and $W$ for its uniform word mean, as in CONTROL. If $`W\gt0`$ and $`\alpha`$ is the selected average or any lower bound on it, then

```math
 \frac{(m+1)\alpha}{W}
 \le 2^J+\frac{2^k}{\lfloor\ell\rfloor}.
 \qquad (2)
```

Indeed multiply (1) by each prefix weight and sum, using $`1\le 2^J 2^{-j}`$. This pays all overlaps. For $`2^J=O(P/\ell)`$ the right side is $`O(P/\ell)`$ independently of $m$. For $`m=\Omega(P/\ell)`$ this also bounds the average by a constant times $W$. At smaller scales we bound the **effective count**, without claiming near-uniform mass. In particular the bound applies at $`J=\lceil H\log_2\ell\rceil`$ for any fixed positive $H$. Full-word scores can of course escape this depth restriction. Below we also give an actual-size version where the hardness budget is just $s$.

## Which circuit is observed

All repository sources here can be read at `c060812c806717c8acbca153a2de1d39121b3dfc`. Use the [reviewed 64-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) and the [rank construction](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md). Groups have bounded order and $D$, the sum of their crossing incidence counts, satisfies $`D+1\le v/1200`$. Also $`D=\Theta(P)`$ since there are linearly many groups and the quotient is connected. Each crossing edge contributes two incidences.

For group $b$ list the boundary strings admitting an internal edge assignment using present tuples. Write $`A_b(x)`$ for the binary affine hull of this list at host word $x$, preserving the empty set. Let $`r(x)=\sum_b\dim A_b(x)`$, scoring an empty list as zero, and let $`S(x)`$ be the common assignments to crossing edges satisfying all these hull constraints. Both lists and hulls increase by inclusion. Coherence implies $`S(x)\ne\varnothing`$. On a negative, summing the affine Bob conditions inside each group gives an equation on its list and hence on its hull. A common assignment would cancel all crossing terms in the sum of these equations, contradicting odd charge. Thus $`S(x)=\varnothing`$. Membership of a fixed string in a local hull costs a bounded number of monotone gates by enumeration, since the group size is fixed.

Use width four with
```math
 B=1+\lfloor (D-2)/4\rfloor,\qquad
 k=\lceil\log_2 B\rceil,\qquad
 q(x)=\min\{\lfloor r(x)/4\rfloor,B-1\}.
 \qquad (3)
```
This drops any bin devoted solely to full rank. As $D$ is even the only possible extra rank assigned to the last bin is $D$ itself. At full rank all hulls of live lists are full spaces, so accepting above the interval when all lists are live is correct. Empty lists always reject. The selected interval starts at $`4q`$. Since $`B\le\lceil(D+1)/4\rceil`$, the reviewed NOT cap holds.

The selector starts with one live root. At each depth OR the products of each parent flag with the rank threshold for its right child's first bin, taking false beyond the last bin. Negate that one OR once, and AND each parent with the negative sign for the left child and the positive sign for the right. Thus the unique live path spells $q$ in the **inputs** of the NOTs. No other NOT occurs. The binary selector costs $`O(2^k)`$ beyond the shared $`O(P^2)`$ unary rank table.

Use the same selected start in every call of the reviewed clipped interval recursion. Briefly, the positive tests say that a list has a point outside a given affine hyperplane. Their absent cases give the defining equations of the hull. Two-sign consistency uses $`O(P^3)`$ binary gates on test literals by echelon insertion. Substitute for each distinct negative literal one shared shorter call with that list intersected with the hyperplane. A true negative literal leaves the lists unchanged. A false one empties a list or lowers rank and preserves inconsistency on false instances. The live-list and lower-rank guards reject below the interval, the upper threshold accepts live lists above it, and width zero uses just the live and lower guards. These facts give the two induction directions on the interval. The $`O(P)`$ children per positive-width call and $`O(P^2)`$ gates at width zero give $`O(P^6)`$ at width four, including the threshold comparisons against the original selected start. No auxiliary counter is appended.

## A small rank loss gives a cheap monotone separator

Fix the saved exterior at one step, let $y$ be its host word with the new block still at top, and write $x$ for a positive replacement. Then $`x\le y`$ and $`S(x)\subseteq S(y)`$ are nonempty affine spaces. Inside $`A_b(y)`$ the smaller hull is specified by $`\dim A_b(y)-\dim A_b(x)`$ further affine equations. Pull these back to the common edge coordinates. Dependencies between groups can only **decrease** the number of independent equations. Therefore

```math
 \frac{|S(x)|}{|S(y)|}\ \ge\ 2^{-(r(y)-r(x))}.
 \qquad (4)
```

Suppose all such losses are at most the nonnegative integer $d$. If $n$ physical ports read the fresh block, there are at most $`2^n`$ different images. Draw $`(n+1)2^d`$ independent uniform assignments from $`S(y)`$. A fixed positive image is missed with probability at most $`\exp(-(n+1))`$, so some list hits them all. Fix it as nonuniform constants. A negative has no witness in any list. For each sampled assignment check membership in the local hulls by monotone gates and AND the results. Groups untouched by this block already pass because the sample lies in $`S(y)`$. OR the checks. This is an exact monotone separator on the fresh logical block costing at most

```math
 C(n+1)^2 2^d
 \qquad (5)
```

for a fixed family constant $C$. There is no random input, equality test on varying signed data, or charged search at runtime. One list for **one** fixed exterior is sufficient to contradict hardness. We never sum such circuits across exteriors.

With $`d=\lfloor5\ell\rfloor`$ this costs $`O(P^7)`$. Some positive must therefore lose at least $`d+1`$ ranks. The bin containing $y$ ends at most four ranks above its start, even after saturation in (3). Thus the bin drops by at least $`\lfloor\ell\rfloor`$ for all sufficiently large orders. Taking the minimum word can only increase this drop, regardless of the rank within a tied bin. Apply this at the next exterior without any assumption about the previous choice. This proves (1), since a prefix spans $`2^{k-j}`$ consecutive integers.

## Hard only against the actual gate count

The [port sensitivity proof](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#all-scales-on-that-host) gives $`s\ge P-1`$ for **any** correct separator. For $`n\le P^{1/3}`$ put $`d=\lfloor\ell/4\rfloor`$ in (5). Its cost is $`O(P^{11/12})\lt s`$, so these steps drop at least $`\lfloor\ell/20\rfloor`$ bins eventually. There are at most $`P^{2/3}`$ other steps, since one physical port reads at most one block. Every step is nonincreasing, so in any prefix all but at most that many transitions inside the prefix give the asserted drop. The right side of (2) becomes

```math
 (1+P^{2/3})2^J+\frac{2^k}{\lfloor\ell/20\rfloor}.
 \qquad (6)
```

This is still $`O(P/\ell)`$ through $`J=\lfloor\ell/4\rfloor`$, including every fixed multiple of $`\log_2\ell`$ eventually. It survives optimizing the binary size while keeping these transcript functions. A freely changed suffix may break ties differently even when a short observed prefix is unchanged. We have used the full selector when taking each minimum.

## Prior comparisons

[Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give clipped Hamming-weight intervals and the fixed-saving construction for monotone functions. The grouped rank recursion and the comparison at sixteen are from Lift2. [Its earlier counter](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md#the-polynomial-cap) left open a cheap whole-promise continuation at a growing saving. [The common-fiber experiment](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-spread/common.md) bounds list prediction under a different sampling law and further hardness hypotheses. Here the new use of (4) is to bound every chosen descending list on **one working circuit**. The argument neither realizes a growing saving nor rules one out. Priority remains open.
