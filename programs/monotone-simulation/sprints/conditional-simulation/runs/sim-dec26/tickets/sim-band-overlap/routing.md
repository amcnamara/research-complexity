# What a hidden placement must disclose

**BAND · sim-band-overlap · [reuse](../../../../../../OBLIGATIONS.md)**. Use the [same ordered test and assumptions](order.md#interface-and-independence). Suppose a pivot map may use any of the other draws, including future ones. Only the two prescribed marginals given the map and the successive ordered couplings matter here. No condition on the memory of (3) is used.

## Result

For raw substitutions on the [balanced K3 test](order.md#a-balanced-raw-law-in-the-actual-smaller-target), forget which smaller graph edge goes where. Keep just the **partition of the varying positions into bundles**, one bundle for all copies of one edge. Call this $`P_i`$. Fixed positions are outside all bundles. Their values are omitted.

Write $`u=\binom vb`$ and $`z=\binom Qs-u`$ for the counts of yes and no graphs. For finite random variables let $H$ be entropy in bits, $I$ mutual information. Define

```math
E=n+(d-1)\log_2 k+n\log_2 e .
```

Here $e$ is the base of natural logarithms. Then

```math
k\log_2(z/u)\le E+
  \sum_{i=1}^k \big[H(P_i\mid B_i)-H(P_i\mid A_i)\big]. \qquad (5)
```

In particular $`\log_2(z/u)=\Theta(m)`$. Indeed $`u\le2^v`$ and $`\binom Qs\ge (Q/s)^s`$ with $`s/Q\to1/4`$. A placement that leaves the same uncertainty on either image pays zero in the sum, however many random choices were made.

At $`k=\Theta(n/\log n)`$ with $`m\ge n^\alpha`$ for fixed $`\alpha\gt0`$, the average **excess** uncertainty about the partition on a no image over that on a yes image must be $`\Omega(m)`$. This excludes the following rules even if physical positions are reused across arbitrarily distant pivots.

* An arbitrary permutation of edge names on any fixed partition per stage. When the data bits occur once each, just knowing the set of positions suffices.
* An arbitrary choice from $`2^{o(m)}`$ possible partitions on average in log size, with arbitrary values for all the fixed inputs. A polynomial menu is covered.
* An unrestricted menu with at most $`2^{o(m)}`$ possibilities remaining given the stage and losing image. More generally the bound uses conditional entropies, so a small average description suffices.

This counts possible placements. Even exponentially many placements could be indexed by polynomially many bits. The result by itself gives no lower bound on the size of the circuit realizing any one map.

## Proof for general maps

We give the argument with parameters $h$ and $l$ for later use. Assume the pivot laws balance **every physical bit** for each fixed map. Suppose the following conditions hold.

1. For each map the entropy of the no image on the prescribed law is at least $h$.
2. A description $`P_i`$ determined by the map has the property that for a fixed value of this description and a given no image, there are at most $`2^l`$ possible yes images over all compatible maps. The constants outside the varying positions need not be part of this description.

Then (5) holds with $`h-l`$ in place of $`\log_2(z/u)`$. All variables can be taken finite, using the truth tables on the support. The only entropy facts needed are the chain rule, the alphabet bound and reduction under conditioning. These follow by expanding the joint mass as a product of conditional masses and using nonnegativity of relative entropy, itself immediate from $`\ln x\le x-1`$.

First price the ordered transitions. On a coupling let $`D_i=A_{i+1}-B_i`$ for $`i\lt k`$. These are binary masks by order. The exact total **expected** number of increases satisfies

```math
\sum_{i\lt k}\mathbb E |D_i|
=\mathbb E|B_k|-\mathbb E|A_1|\le d-1 . \qquad (6)
```

The equality uses equal expected weights at each pivot. Every enable and ignored bit is included. The bound need not hold for each path. Encode each mask against independent reference bits with probability $`1/k`$ of one. Its entropy is at most the mean negative log reference mass. For $`k\ge2`$ this gives

```math
\sum_{i\lt k} H(D_i)
\le (d-1)\log_2 k+n(k-1)\log_2\frac{k}{k-1}
\le E-n . \qquad (7)
```

For $`k=1`$ the sum is empty. Since $`B_i`$ is determined by $`A_{i+1},D_i`$, telescoping gives $`\sum_i[H(B_i)-H(A_i)]\le E`$. This comparison uses only successive couplings and the two end entropies.

For the within-stage calculation we may draw the two labels independently conditional on the map $`M_i`$. This preserves all marginal distributions appearing in (5) and (7). Conditional on the map, the no word is then fresh even given the yes image. Hence

```math
\begin{aligned}
H(B_i\mid P_i)-H(A_i\mid P_i)
 &= H(B_i\mid A_i,P_i)-H(A_i\mid B_i,P_i)\\[0pt]
 &\ge H(B_i\mid A_i,P_i,M_i)-l\ \ge h-l .
\end{aligned}\qquad (8)
```

The left side is $`H(B_i)-H(A_i)+I(A_i;P_i)-I(B_i;P_i)`$. The latter information difference equals $`H(P_i\mid B_i)-H(P_i\mid A_i)`$. Sum to obtain the claim.

For the raw law there are $Q$ or $`Q-1`$ nonempty bundles by [the swap test](order.md#a-balanced-raw-law-in-the-actual-smaller-target). Every placement is injective on the layer, since at most one edge is omitted and the total is known. This gives $`h=\log_2 z`$. For a fixed losing image, the values outside the bundles are fixed. On the bundles the **entire image of the layer** is determined. With $Q$ bundles choose exactly $s$ bundles to set high. With $`Q-1`$ bundles choose $s$ or $`s-1`$. Every choice so specified occurs. All maps yielding this description and losing image therefore use precisely the same set of physical words on the layer. On that common set the single host function must give the correct label for all maps. Exactly $u$ of those words are yes, regardless of the edge names. This proves $`l=\log_2 u`$. It is essential here that the two supports together exhaust the layer and that there is only one output function.

## A bound for a whole schedule

Separate stage menus can overcount the number of compatible sequences. Choose a chain as follows. Start with the prescribed map and yes draw. Generate a fresh no draw given the map, then use a bridge coupling to generate the next yes image from that no image. Sample the next map and yes draw conditional on that yes image, using their original stage law. Repeat. At each step the no draw is independent of the entire past given the current map. Induction gives the specified marginals, including the map and either one of its labels. This construction only concerns distributions in a proof.

In this coupling write $`C_i=(P_1,\ldots,P_{i-1})`$. Then

```math
k(h-l)\ \le\ E+\sum_i I(A_i;P_i\mid C_i)
\ \le\ E+H(P_1,\ldots,P_k). \qquad (9)
```

Indeed (8) holds with $`C_i`$ added to the conditioning. The fresh draw and list bound remain valid. Thus

```math
h-l\le H(B_i\mid C_{i+1})-H(A_i\mid C_i)+I(A_i;P_i\mid C_i).
```

Now $`H(B_i\mid C_{i+1})\le H(A_{i+1}\mid C_{i+1})+H(D_i)`$ at each nonfinal stage. Sum, use (7), then bound the information sum by the chain rule. If all sequences compatible with the stage supports and bridges form a list of size $J$, (9) gives $`\log_2 J\ge k(h-l)-E`$. The bound is on this list or on the entropy under the fresh-draw construction. An arbitrary original coupling may have extra long-range constraints destroyed by that construction.

There is also a direct counting check of the exponential conclusion for raw maps. Pre-sample all map and yes choices in the fresh-draw construction as a tree indexed by earlier no graphs. At each node the next no graph is still uniform on $z$ possibilities. The average over trees and those choices of the number of bridge increases is at most $`d-1`$. Fix a tree achieving this mean bound. At least half the $`z^k`$ paths have at most $`2(d-1)`$ increases, also true when $`d=1`$. Record the final no word, a compatible schedule of partitions, the index of each yes image among its $u$ possibilities for the current no word and partition, and a sorted list of all increases as stage-position pairs padded with zeros. There are at most

```math
2^n J u^k \big(1+n(k-1)\big)^{2(d-1)}
```

records. Reading backwards, the current no word and the schedule fix the list of possible yes words in lexicographic order. The index selects its actual yes word. Removing the indicated increases recovers the preceding no word. Finally two paths on this fixed tree with equal no images must have the same no graphs. At the first difference they would use the same injective map. Thus the record count is at least $`z^k/2`$. No independence between a path and its recorded schedule was assumed.

## Scope and replay

The law is the one-layer control from [the first test](order.md). It is easy to separate in the assumed model. The calculation applies when the scheme must supply the placements for that law. A direct positive test, a different argument using only the rank order on a particular circuit, or a map with large enough ambiguity is outside the conclusion. The [disjoint product bound at the parent](https://github.com/amcnamara/research-complexity/blob/52f15469434ce129568fd1548938dc86a1e7d198/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#what-grows-and-what-stays-open) assumed simultaneous faithful storage. Here the no graphs can be recovered from a record of the path even when there is no simultaneous encoding in a single word. The cost of the record explicitly includes schedule choices and increases.

[Routing.lean](Routing.lean) checks the inverse bridge, backwards equality of no images given the common list lookup and masks, and equality of paths under the fixed-tree injectivity hypothesis. Lean 4.19.0 at trust zero uses subsets of `propext` and `Quot.sound`. [routing.py](routing.py) checks the layer of 455 three-edge graphs on six vertices, including 720 vertex permutations with one copied edge duplicated and another omitted. It also tests a two-stage host that takes the OR of the first triangle ballot and one of two enabled second ballots. It shares the first position exactly when raising that bit in the first no graph is harmless and the bit starts low. This occurs on 300 of 435 losing first graphs. The script checks the labels, bridge masks and 189,225 distinct path records. The single-stage entropy difference in the second ballot is approximately 4.443 bits, matching $`\log_2(435/20)`$ because both images reveal the placement and the fixed data. The finite host tests the interface. It does not instantiate a signed K3 circuit. The entropy, counting and asymptotic arguments are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-overlap
python3 -B "$dir/routing.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Routing.lean")
node graph/github_math.cjs "$dir/routing.md"
```
