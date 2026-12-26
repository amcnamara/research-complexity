# How many K3 blocks survive two adaptive negations?

**Decision for the residual obligation.** A polynomial prefix of two NOTs limits universal positive correction on unchanged data to **exactly the independent-branch guarantee** in whole blocks. The limit even counts Harnik–Raz blocks with many coordinates pinned. On a full surviving child, any polynomial correction against the wrapped response below must change $`\Omega(n)`$ original bits in some call. Neither claim bounds unrestricted circuit redesign or raises the K3 lower budget.

Use the [fixed comparison](../../../../../../../negation-bounds.md) and the [two-signal interface](cuts.md). In particular the final output is exact on every assignment to the residual. The decoder may inspect the implementation before choosing a face and a positive DAG. It gets the raw data, constants and replies to adaptive calls on proposed data and proposed complements. Each proposal is shared by all consumers of that NOT output. Any other positive computation, including exposed prefix gates, counts in its $s$ gates. With $p$ calls, charge $`s+p`$ for the obstruction. This grants the continuation for a unit cost per call. Count every physical gate, including later NOTs, when claiming an actual elimination.

## Independent restriction with both mismatch signs

Take large $n$, $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $m$ the least prime at least $`(\log n)^2(\log\log n)^3`$ and $`j=\lfloor\log(Q/m)\rfloor\ge2`$. Put $`D=2^{j-1}`$. The two subtrees $`X,Y`$ each contain $`2D-1`$ disjoint $m$-bit seeds. With the single $Q$-bit HALF-CLIQUE input $Z$ this gives $`4D-1`$ blocks. Set all $`n-Q-(4D-2)m`$ ignored inputs to zero before testing the prefix.

At a node with left and right subtrees and fresh block $V$, let $f$ be its fresh test, HC at the root and the fixed seed $h$ below it. Compare the current signal $g$ with $f$ on the probe $`g(\mathbf1,\mathbf0,V)`$. The two subtrees preserve endpoints. If the restricted signal has polynomial positive size in $n$, it disagrees somewhere for all large $n$ by the two monotone lower bounds in [Kardeş, equations (3) and (5)](https://arxiv.org/pdf/2612.00464v1#page=6). Choose one such assignment to **all** of $V$.

| $g$ on the probe | $`f(V)`$ | Pins in the subtrees | Free subtree | Replacement NOT output |
|---|---|---|---|---|
| 0 | 1 | Right all zero | Left | 1 |
| 1 | 0 | Left all one | Right | 0 |

Decreasing the left input in the first row, or increasing the right in the second, preserves $g$. Majority on the remaining subtree and two opposite bits returns that subtree. Apply this first to $`a(x)`$ and then to $`b(x,1-a)`$ **after** the first row choice and its pins. The second input is now monotone on all surviving coordinates. Each row of the second step works after either first row. Replace the two outputs at every fan-out. Exactly $`m(D-1)`$ independent coordinates of $`T_{j-2}`$ remain. The $Q$ edge bits, $`(3D-1)m`$ seed bits and all ignored bits have one fixed value apiece. No copies of gates or new binary gates are needed. This is the baseline of [Kardeş v1, Lemmas 2.1 and 3.1](https://arxiv.org/pdf/2612.00464v1#page=4).

## The adverse pair

Let $k$ be the fixed seed sample length. Give each block a score

```math
\lambda=\lceil m/4\rceil-2k=\Theta(m),\qquad
\sigma(x)=\min\{\lambda,\max(0,|x|-2k)\}.
```

On a seed count all $m$ bits. For HC designate a fixed set of $`\lfloor w/5\rfloor`$ vertices and count **only** edges with both ends there. It has at least $`\lceil m/4\rceil`$ edges for large $n$. All other HC edges still enter the target. Sum the scores to get $S$. One original bit edit changes $S$ by at most one. Even changes to pins and unused inputs satisfy this estimate. Let $`P=D\lambda`$. Use

```math
a=[S\ge2P],\qquad
b(x,z)=[S\ge3P]\lor(z\land[S\ge P]),\qquad
v=2a+b(x,1-a)=\lfloor S/P\rfloor.
\qquad (4)
```

Thus $`0\le S\le(4D-1)\lambda\lt4P`$. All block scores can be represented by the $`\lambda`$ consecutive threshold bits starting at $`2k+1`$. For a list of length $l$, threshold $i$ on a prefix is the previous threshold $i$ OR the new bit AND the previous threshold $`i-1`$. This costs at most $`l(l+1)`$ binary gates for all thresholds. The counted lists are disjoint, and there are at most $n$ unary score bits to sum by the same recurrence, so (4) costs at most $`2n(n+1)+2`$ binary gates and two NOTs including the second output. The second threshold genuinely changes with $z$.

**Attaining the baseline for this pair.** On the first probe the other blocks score $`(2D-1)\lambda`$. Realize the first row by a clique of size $`\lceil w/2\rceil`$ outside the designated vertices, with all other edges zero. Realize the second row by the complete graph only on the designated set, with all other edges zero. The HC scores are zero and $`\lambda`$ respectively. After the first row the second threshold is $P$ on the live subtree. After the second row the fixed score is $`2P`$ and the second threshold is $`3P`$, also requiring $P$ on that subtree. On its probe the two children contribute $`(D-1)\lambda`$. A sparse positive seed gives score zero, a dense negative gives $`\lambda`$, so each sign again occurs. Existence follows from the [seed estimate](seed.md). The four resulting transcripts are $`00,01,10,11`$, with the same residual shape in every case.

## Which blocks count?

Fix any face, chosen even after inspecting the wrapped circuit. Count a seed if it satisfies the zero and one pin budgets of [the seed lemma](seed.md). Count HC if all its edges are free. Denote the count by $r$. Assume at least one counted block is **active**, meaning some coordinate of this block is essential to the restricted target. In particular the conclusion applies to the number of active qualifying blocks alone. Other pins may be arbitrary. The total number of independent coordinates of this face is

```math
p_{\rm free}+Q-z_H-a_H+
\sum_{i=1}^{4D-2}(m-z_i-a_i),
```

where $`p_{\rm free}`$ counts ignored free bits and $`z,a`$ denote numbers pinned to zero and one on the indicated block. The bound below is on blocks meeting the hypothesis, not this entire sum. No two blocks share an input coordinate.

Each counted block can have its score varied from zero to $`\lambda`$ on a comparable pair while keeping **either** output fixed.

* For a seed of output one take a sparse positive of weight at most $`k+|A|\le2k`$ in the face and increase it to the face maximum. For output zero take the face minimum and a dense negative of weight at least $`m/4`$. Here $A$ is its set of pinned ones. The [seed proof](seed.md#applying-the-separator) also proves hardness if the positive test is limited to weight at most $`2k`$, since all its successful positive samples meet that bound.
* For HC, isolate the designated vertices from the rest and toggle all their internal edges from empty to complete. Their clique is too small to qualify. In the complement use $`v_0=\lfloor w/2\rfloor`$ free vertices and a clique of $`\lceil w/2\rceil-\lceil v_0/2\rceil`$ anchors joined completely to them. These fit for large $w$. Set every unspecified edge to zero. Precisely $`\binom{v_0}{2}`$ independent edges remain in this probe. Its output is HC on $`v_0`$ vertices for **every** setting of those edges. Endpoint settings give either required output. Its monotone size is superpolynomial in $n$ by [Kardeş, equation (5)](https://arxiv.org/pdf/2612.00464v1#page=7), since $`v_0=\Theta(\sqrt n)`$.

## A bound on actual changes to the data

Take the legal wrapped response $R$ from [the adaptive comparison](cuts.md#a-converse-for-adaptive-calls). Each call may present any $n$-bit input within Hamming distance $t$ of the original point in the face, including changing fixed bits, using previous replies. On every actual execution require the bound per call, with no condition on what the decoder would do given other replies. If

```math
r\lambda\ \ge\ D\lambda+2t,
\qquad (5)
```

then $`s+p`$ is superpolynomial in $n$. Specifically it is at least the smaller of $`2^{u/4}`$ from the seed lemma and the monotone size of HC on $`v_0`$ vertices.

**Proof.** Make a counted active block pivotal. There is a choice of all other block outputs making the restricted function of this block the identity on its answer bit, by essentiality and monotonicity. Fix each uncounted block at that witness and keep it identical in both probes. In all other counted blocks use the comparable pairs just constructed with those same required output values. Hold ignored bits fixed in the face. Let $`A_0`$ be the common score of the uncounted blocks.

For a pivotal seed let $y$ run over all unpinned positions in it. Form $`L(y)`$ and $`U(y)`$ by inserting the **same** $y$ and taking the low and high settings respectively elsewhere. For pivotal HC instead use the same smaller graph in the two HC installations with empty and complete designated subgraphs. In either case $`L(y)\le U(y)`$ pointwise. Low positives on the first installation have total score $`A_0`$. High negatives on the second have total score $`A_0+r\lambda`$. For HC use all positives and all negatives of the smaller graph. For a seed use only the two weight promises above. These two classes of $y$ need not be comparable.

Choose $`i=\lfloor(A_0+t)/P\rfloor+1`$. From (5),

```math
A_0+t\lt iP\le A_0+r\lambda-t\lt4P.
```

Thus $`1\le i\le3`$. Every actual query on a low positive stays below the cut $i$ of (4). Every actual query on a high negative stays at or above that cut. Replace all calls by the corresponding AND, wire or OR of the two proposed bits. By (3) in [the comparison](cuts.md), the positive replacement accepts the low positives and rejects the high negatives on their respective installations. Evaluating it **only at** $`L(y)`$ preserves rejection by monotonicity from $`L(y)`$ to $`U(y)`$ for that same negative $y$. The result is a monotone separator with at most $`s+p`$ gates, giving the stated bound. This uses one shared assignment per physical bit at every evaluation.

For polynomial $`s+p`$, (5) excludes $`r\ge D`$ when $`t=0`$. The baseline has $`D-1`$ active intact blocks, so the guarantee is sharp. Retaining a full child means $`r\ge2D-1`$, hence $`t\gt(D-1)\lambda/2=\Omega(n)`$ because $`Q=\Theta(n)`$ and $`Q/(2m)\lt 2^j\le Q/m`$. This measures changes in the original $n$ coordinates.

## Longer prefixes

The same obstruction prices simultaneous correction at any $`1\le q\le j`$. Put $`K=2^q`$, $`D_q=2^{j+1-q}`$ and $`P_q=D_q\lambda`$. Use the $q$ bits of $`\lfloor S/P_q\rfloor`$ in order as NOT inputs. This is a positive threshold tree with one shared NOT per depth. At each depth OR the active-node flags ANDed with the respective midpoint tests. Pass each flag to its two children by AND with the shared bit and its complement respectively. The threshold tables and $`O(K)`$ flag gates still have polynomial cost.

Wrap any legal tail by applying the majorities in reverse order, one for each NOT input and proposed output. This costs $`4q`$ binary gates. At the first disagreement the majority returns the proposed bit there, and earlier majorities pass it unchanged. For an integer proposal $z$ the legal integer is $`K-1-v`$. Consequently the proxy for cut $i$ is $`[z\ge K-i]`$, a positive function of the proposed bits costing at most $`q-1`$ gates. Compare most significant bit first, AND with the suffix comparison at a required one and OR at a required zero, stopping at the last required one. This is the same majority sweep as the [shared address comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md), here applied to a prefix with a possibly nonmonotone tail.

The crossing proof gives the same separator lower bound on $`s+(q-1)p`$ whenever $`r\lambda\ge D_q\lambda+2t`$, since the highest total score is $`(KD_q-1)\lambda`$. With unchanged data this matches $`D_q-1`$ from iterating independent branch restriction. The obstruction concerns one positive decoder of the entire prefix. A sequence of rewrites using intermediate negative wires outside the calls need not have that form.

## Scope and controls

The [earlier dimension barrier](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md) fixes every prefix wire. The [supervisor's chain test](https://github.com/amcnamara/research-complexity/blob/c38d91549e678574373b0ba6d9a93d47dd9224eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/prefix.md) allows joint recomputation. Here only the **final answer** must be correct. The pair (4) and wrapper are explicit. Any completion at this prefix can be wrapped with eight extra gates and no extra NOTs. This does not establish an unconditional small completion at a prescribed total NOT budget. A method using the global cost of feasible completions, general projections identifying data across blocks, heavily restricted seeds or internal access to the continuation can escape the hypotheses.

**A conditional completion at the upper comparison.** Suppose K3 itself has polynomial ordinary circuits. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) with fixed saving three supplies a tail of polynomial size at $`\lceil\log n\rceil-3`$ NOTs for large $n$. It can ignore both proposals. Prepending (4) and wrapping that tail therefore realizes the obstruction in an exact polynomial circuit at the comparison budget $`U=\lceil\log n\rceil-1`$. This time both supplied bits reach the output gates. Access to the unwrapped answer would trivially bypass the example. This explains why even this conditional observation gives no separation against arbitrary redesign. The [parallel lower-budget transfer](https://github.com/amcnamara/research-complexity/blob/533d860dced24293b086eba38cea5f084440c972/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md) uses the HC root directly. Its improvement does not depend on this correction problem.

Replace every block answer by one input literal in that block. The resulting majority tree is increasing and costs at most four gates per internal node, even with every block intact. All three tests can share this positive target itself. The same scores, four histories and decoder comparison no longer force high cost. The distinguishing hypothesis is the price of the sparse-positive versus dense-negative separator at a pivotal block.
