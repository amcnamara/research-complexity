# Changing a small part of a positive witness

**PRIOR · compare · candidate.** The [interval placement](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/intervals.md) freezes the exterior to include the zero-label tuple at every exterior socket. On the original alphabet, **one monotone circuit** of size $`P^{1+o(1)}`$ suffices for the union of all such tests at $`W=o(\log P)`$, even when the locations and the extra exterior permissions change arbitrarily between tests. It rejects the entire physical negative closure. The restriction on its positive duty is essential. The final example separates the cost of listing reference assignments from the cost of deciding a family.

## The promise and the charge

Use the [ordered split comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) with its graph, split trees, request order, labelled matching, constants and singleton charge at the first core vertex fixed before choosing the circuit. On $P=16v$ physical ports let $U$ consist of all words above coherent global binary edge-address rows. Let $V$ consist of all words below columns given by common two-entry edge tables obeying the prescribed local parities. The closures are disjoint by summing the parities on a row. Use nonuniform zero-error circuits. Count every physical binary AND, binary OR and unary NOT once, including input complements. Inputs, constants, wires, depth and fan-out are free. The cap is $P^8$.

Use the [direct installation](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) on all owners, with the same reserved socket throughout. Write

```math
 q=2^{32784},\quad L=\Delta+1,\quad n=\left\lfloor\frac{v}{10(4L+2)q^3}\right\rfloor,\quad
 N=Ln,\quad m_u=q^{d_u},\quad M=\sum_u m_u .
```

Here $N$ counts sockets of degrees $`d_u\in\{2,3\}`$ and $`m_u`$ counts the actual permission bits at socket $u$, before any crossing restrictions. Each permission enables one physical port. Call the installed cube $Q$, the number of pinned ones $D$ and the residual test $`Z=\{F_-=0,F_+=1\}`$. By the [full direct test](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#direct-words-and-the-two-local-tests), every positive of $Q$ is in $Z$ for the indicated logarithmic regional tests, eventually. None of these labels or tests are auxiliary inputs.

Here are two possible local models. Each edge must have the same symbol at both ends.

* For a coherent logical row take the alphabet of size $A=q$. The gate for a possible incident string at a socket is its own permission wire.
* For the full direct test take the alphabet of odd $q$-bit vectors, $`A=2^{q-1}`$. One may select any odd subset of the permitted tuples at a socket. The vector on an incident edge counts the selected tuples of each label modulo two. The [direct characterization](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#direct-words-and-the-two-local-tests) gives a physical positive from matching such vectors. The marked unit imposes odd total there and matching propagates it everywhere. This auxiliary alphabet describes the proof. Every physical permission still uses the original $q$.

Fix **one** reference symbol per edge in advance. In the placement use label zero, or its unit vector. A socket changes if any incident symbol differs from this reference. Several local selections with identical marginals cost the same. For a symbol assignment $z$ define

```math
 c(z)=\sum_{u\text{ changed}} w_u,\qquad w_u=m_u-1,\qquad
 h=\min\{N,\lfloor W/(q^2-1)\rfloor\}.
 \qquad (1)
```

For an integer $`W\ge0`$ the circuit computes exactly the following predicate on arbitrary raw words. Every pinned one is present, and the permission ports support a compatible choice of cost at most $W$. A positive output puts the word above a successful direct image even if some pinned zeros have been enabled. This rejects all of $V$.

## General positive gate construction

It suffices to have a positive gate for each possible local symbol string, at total cost $H$. This part is reusable across all choices of the reference and all budgets. In the first model $H=0$. In the second,

```math
 H\le 2M\,2^{3q}.
 \qquad (2)
```

Indeed a tuple has an incidence vector $b$ of length $`d_u q`$, one unit in each block. Process permissions $p$ in a fixed order. Initialize just the zero vector as reachable. For every vector $z$ update its bit to $`R_z\lor(p\land R_{z+b})`$ from the previous layer, with vector indices added modulo two at design time. Induction gives all subset sums. Odd blocks force odd subset size. These are two positive gates per state and step. There is no input XOR gate. This price deliberately keeps the large constant visible.

**Separate a possible set of changes.** Put

```math
 J=\left\lceil 2^{4h}\big(1+h\ln(N+1)\big)\right\rceil .
```

Fix $J$ red and green partitions so that every set of at most $h$ vertices is green with its outside neighborhood red in some partition. Independent fair colors succeed with probability at least $`2^{-4h}`$ for each such set. There are at most $`(N+1)^h`$ sets by padded lists. The union bound gives a family, with no random input or error. This is the [random separation and knapsack method of Cai, Chan and Chan, Section 2](https://www.cse.cuhk.edu.hk/~lcai/papers/rndspr.pdf#page=4). We apply it to changed vertices of a compatible assignment, with both alternatives implemented on raw positive inputs.

For a partition take the green connected components and the individual red vertices as blocks. A block may stay at the reference at cost zero, by AND of the corresponding local bits. A green component $C$ of weight $`w(C)=\sum_{u\in C}w_u\le W`$ may instead pay $w(C)$ and choose any compatible symbols within it, holding every crossing edge at the reference on its end. Other blocks have only the first option. Any two paying blocks are nonadjacent. Each crossing therefore matches and the actual cost of the assembled choice is at most the paid weight. Conversely, for a global solution of price at most $W$, isolate its set of changed vertices. It is a union of entire green components. Boundary edges have their reference value since their outside endpoint is unchanged. Paying for exactly these components recovers the solution, with equality in the charge.

**Price the active option.** In a connected component take a spanning tree. Guess the symbols on every other internal edge by parallel OR. For $b$ vertices of original degree three in the component, the number of guesses is at most

```math
 A^{|E(C)|-|C|+1}\le A^{1+b/2}\le A^{1+W/(2(q^3-1))}.
```

Indeed $`2|E(C)|\le 2|C|+b`$ and each of the $b$ vertices costs $`q^3-1`$. For one guess process the tree from leaves to root. For every possible incident string respecting the pins, AND its local bit and the corresponding child answers, then OR by the parent symbol. At the root use one OR. Induction gives exactly the compatible choices for each parent symbol. There are at most $A^3$ strings per vertex and at most three children. Including the OR across guesses, at most $`5|C|A^3 A^{1+W/(2(q^3-1))}`$ binary gates suffice. Empty ORs use the free zero.

**Pay for combination.** Let $`B_i,T_i`$ be the two options, setting $`T_i=0`$ when unavailable. For each integer budget $`0\le t\le W`$, initialize $`K_0(t)=1`$, use zero at negative budgets and form

```math
 K_i(t)=\big(K_{i-1}(t)\land B_i\big)
       \lor\big(K_{i-1}(t-w(C_i))\land T_i\big).
```

Induction gives all choices on the first $i$ blocks of cost at most $t$. OR the final answers at $W$ and AND the common pinned ones. There are at most $N$ blocks per partition. With (2) paid just once the whole price is at most

```math
 D+H+J\left(1+N\left[1+3(W+1)+5A^{4+W/(2(q^3-1))}\right]\right).
 \qquad (3)
```

The construction uses zero NOTs. There is no charge per possible location set, permission padding, witness, or weight. The circuit needs no selector to operate on the union.

## Apply it to the original placement

In the [placement at the assigned pin](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/intervals.md#place-a-test-at-an-arbitrary-starting-weight), the reserved sockets $R$ have $`M_R=\sum_{u\in R}m_u`$ original permissions and $`m_R=|R|`$. It requires $`M_R-m_R\le W`$ to fit $`W+1`$ consecutive weights. Every successful row there extends by zero labels across all cuts and through the exterior. Any successful internal odd selections with the same boundary extend by the exterior singleton choices too. Thus (1) is at most $W$. This argument allows every location and every starting weight at once, all permitted exterior additions, arbitrary supersets and the saved positive completions. It even allows nonexpanding regions. It does not assert that the packing used for the lower bound exists at these smaller sizes.

For both alphabets $`\log_2 A\le q-1`$. At fixed $q$, (3) is bounded by

```math
 O_q\left(P(W+1)^2\log(P+1)\,2^{\gamma W}\right),
 \qquad
 \gamma=\frac{4}{q^2-1}+\frac{1}{2(q^2+q+1)} .
 \qquad (4)
```

In particular $`W=o(\log P)`$ yields $`P^{1+o(1)}`$. Even $`W\le c\log_2 P`$ fits the literal eighth power eventually if $`\gamma c\lt 7`$. Constants in (2) and (3) are enormous and the claim is asymptotic. No sampler reduction, expansion or lifting premise is used for the upper bound.

## A list of references can be exponentially wasteful

Fix a physical weight $`a\in[D+N,D+M]`$ and let $`g=D+M-a`$. Use a matching of

```math
 r=\min\left\{\lfloor N/5\rfloor,\lfloor g/(q^3-1)\rfloor\right\}
```

logical edges. Greedy selection suffices since there are at least $N$ edges and each choice removes at most five. On each such edge switch independently between labels zero and one, keeping all other labels zero. At one designated endpoint of each switch keep **only** the row tuple. Pad elsewhere to weight $a$. This works because the forbidden positions at the designated endpoints number at most $`r(q^3-1)\le g`$. All $2^r$ words are in $`U\cap Q\cap Z`$.

For any reference, even an arbitrary odd marginal per edge, each designated endpoint forces the switch's unit vector. Choose a preferred switch bit matching the reference if possible and choose zero otherwise. Every disagreement with this string changes at least that designated socket. A list whose predicates at budget $W$ cover these positives therefore needs at least

```math
 \frac{2^r}{\displaystyle\sum_{i=0}^{\min(h,r)}\binom ri}
 \qquad (5)
```

entries. If $`g/\log P\to\infty`$ and $`W=O(\log P)`$, then $`r=\Theta_q(g)`$, $h=o(r)$ and the denominator is $`2^{o(r)}`$ by the binomial bound. This includes every fixed interior density in the positive range.

Yet one positive circuit accepts all these rows and their supersets while rejecting **all** of $V$. Require the pinned ones, the zero tuple at every unmatched socket, and for each matching edge the OR of the two ANDs of its endpoint tuples for a common bit. Acceptance supplies a coherent row. This takes at most $`D+N+2r`$ binary gates. Discarding the agreement of the two endpoints would lose that implication. Equation (5) bounds a representation of the positives, even when the list is chosen for this one task. It gives no lower bound on arbitrary monotone circuits.

**Boundary.** A lower bound above (3) must use positives beyond the indicated placement or change its weight accounting. A polynomial list of reference assignments at sublogarithmic budget fails on actual residual positives. The cheap switch circuit also shows why that failure alone cannot settle the cost of the entire interval. Coverage by multiple compatible choices encoded jointly at small cost is the remaining issue.

## Verification of the construction

Run from the repository root, with the pinned Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` on the import path.

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-width-transfer
python3 -B "$ticket/controls.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Blocks.lean")
```

[Blocks.lean](Blocks.lean) proves `glue` and `exactUnion` for arbitrary local predicates given partitions isolating the changed sets. Both print only `propext`, `Classical.choice` and `Quot.sound`. Separately, `exactPrice` identifies the budget recurrence with a derivation choosing one of the two options per block at a total below or equal to the budget. It prints only `propext` and `Quot.sound`. The connection of local options to the physical gates, the existence of partitions, the size calculation and (5) are hand proofs.

[controls.py](controls.py) counts binary gates on bit-parallel truth columns. For both local models it checks all permission words and all budgets on the triangle and square over two labels, then samples 4,096 words each on a square with a diagonal over two labels and a triangle over three. The latter tests four budgets. The 1,990,656 word, budget and model comparisons against global edge enumeration agreed. The code separately enumerates odd subsets at each socket and checks the local tables. Relaxing the boundary pins produced 414,476 false positives over the same comparisons. For seven switches, enumerating 2,187 possible preference patterns including impossible symbols gave maxima of 1, 8 and 29 covered words out of 128 for radii zero, one and two. These small instances test the composition and counting arguments. The original alphabet, the physical pins and the asymptotic bounds are handled in the proof.
