# What one tested cut leaves free

SYNTH · `rep-dec25/cr-boundary` · [robust](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Decision for RANK.** Any fixed positive whole-word TV tolerance $`\delta`$ permits a constant list passing **one prescribed cut per term**, with the rank budgets of the original local purification. The cuts may differ arbitrarily. This is a relaxation. Enforcing all edge ranks of the chronological tree instead gives the following genuine approximation for every finite instrument of memory dimension $D$ on $N$ binary outputs, $`D\ge2`$. For every integer $`h\ge1`$ there is a list of scalar complex amplitudes with

```math
 W\le D h,\qquad
 M\le\left\lceil\frac{2(1+1/h)^{N-1}-1}{4\delta^2}\right\rceil .
 \qquad (1)
```

A single global normalization suffices. Each term has one bit per leaf on a subcubic tree, with no internal discarded index. All entries are fixed before seeing the word. This is an existence bound allowing unrestricted precision. The label costs at most $`\lceil\log_2 M\rceil`$ bits. Explicit lists of width $W$ on this tree use $`O(M N W^2)`$ scalar entries. No claim about learning, finding the promised draw efficiently, or the sampling time of the original instrument.

The [RANK comparison](../cr-homogeneous/result.md) at `21ec6bd023420592dbf21ae519b3b44ae49ae479` uses a single stationary dimension-15,120 binary instrument. The bound applies to that same instrument after **any** independent uniform replacement rates, including zero and a different rate at each horizon. For $`0\lt\eta\lt1`$, fixed $`0\lt\delta\lt1`$ and large $N$, take $`h=\lceil2N^\eta\rceil`$. This gives

```math
 M\le\exp(N^{1-\eta}),\qquad W=O(D N^\eta).
```

Indeed $`(N-1)/h\le N^{1-\eta}/2`$, absorbing the constant in (1) and the ceiling. For growing allowed $W$ the upper bound on $`\log M`$ is $`O(1+ D N/W+\log(1/\delta))`$. The [earlier block construction, (12)](../cr-homogeneous/windows.md#exact-upper-bound-for-any-bounded-purification) gives $`O_D(1+N/\log(2W))`$ at **zero error**. Here we spend positive TV error. Neither estimate decides the polylogarithmic-width threshold at the receiving list budget.

## The general projection

For each word $x$, let $`\Psi_x`$ be the joint vector of all unobserved local indices, called flags. The observed law is $`P(x)=\|\Psi_x\|_2^2`$, of total mass one. For an instrument, take matrix products of the Kraus operators with an initial eigenvector and its square-root weight on the left boundary and a final basis index on the right. The local Kraus choices and both boundary indices are flags. Reading a noisy symbol is another local instrument, with the true symbol and channel randomness retained in the flags. Thus the memory bonds stay at most $D$. We require no positivity of the individual amplitude entries and no independence of flags.

Partition the flags into $g$ groups at the vertices of any finite nonempty tree $T$. Give each edge $e$ an auxiliary index of size $`h_e\ge1`$. At vertex $v$ place a tensor with one joint flag index and all incident auxiliary indices. Draw all its entries independently, also independently between vertices. An entry $Z$ equals zero with probability $`1/2`$ and each of $`\sqrt2\{1,-1,i,-i\}`$ with probability $`1/8`$. Contract over auxiliary indices and multiply by $`\prod_e h_e^{-1/2}`$ to obtain a random vector $G$ on the flags. Use the **same** $G$ at every word. Set $`f(x)=\langle G,\Psi_x\rangle`$.

For $`P(x)\gt0`$ write $`\rho_S(x)`$ for the reduced density on vertex set $S$ of the unit vector $`\Psi_x/\sqrt{P(x)}`$. If $`\partial S`$ denotes the edges with one endpoint in $S$, then

```math
 \mathbb E |f(x)|^2=P(x),\qquad
 \frac{\mathbb E |f(x)|^4}{P(x)^2}
 =\sum_{S\subseteq V(T)}\mathrm{tr}(\rho_S(x)^2)
                 \prod_{e\in\partial S}h_e^{-1}
 \le 2\prod_{e\in T}(1+1/h_e)=:B(T).
 \qquad (2)
```

All approximants vanish identically at zero-mass words. Here and below products indexed by edges of $T$ include each edge once.

### The moment calculation and its antecedents

The single-entry law has mean zero, $`\mathbb E Z^2=0`$, $`\mathbb E |Z|^2=1`$ and $`\mathbb E |Z|^4=2`$. Thus at a vertex, for complete local indices $a,b,c,d$, the second moment pairs identical indices and

```math
 \mathbb E [Z_a Z_b\overline{Z_c Z_d}]
 = [a=c][b=d]+[a=d][b=c].
```

Indeed singleton indices give zero, unmatched repeated indices have zero second moment without conjugation, and all four equal contribute twice. In the second-moment contraction each edge contributes $`h_e`$ choices, cancelled by normalization. For the fourth moment choose the swapped pairing precisely at vertices in $S$. On an edge with equal endpoint pairings the two original auxiliary indices are free, giving $`h_e^2`$ choices. Otherwise they must agree, giving $`h_e`$. Normalization divides by $`h_e^2`$. The remaining two copies of the flag vector are paired with their conjugates after swapping the $S$ indices. Writing the unit vector as a matrix $A$ along this split gives $`\mathrm{tr}((AA^*)^2)\le1`$ by the nonnegative eigenvalues summing to one. Equality holds at every split for product vectors. On a tree, each set of crossing edges comes from exactly two vertex colorings, fixed by choosing the root color and propagating flips. This proves (2). On a general graph the sum remains valid and the tree product need not.

The swap calculation is the two-copy calculation of [Hayden et al., §2.2, (2.11)–(2.13)](https://arxiv.org/pdf/1601.01694v3#page=9) with the finite-entry moments above. [Rakhshan and Rabusseau, AISTATS 2020, Theorem 1](https://proceedings.mlr.press/v108/rakhshan20a/rakhshan20a.pdf#page=4) give the real tensor train variance bound with factor $`3(1+2/h)^{N-1}`$ in the fourth moment. See also [Bujanović, Kressner and Olić, Theorem 5](https://arxiv.org/pdf/2606.15679v1#page=7). Already the former gives the same order for the real source once combined with the following normalization and rank arguments. The projection method and its moment estimates have prior art.

**Closest path estimate.** [Camaño, Epperly, Meyer and Tropp v1, Theorem 1.2, (1.5b)](https://arxiv.org/pdf/2606.15350v1#page=7) give the same complex variance factor for a Gaussian random matrix product state on a path. Put $`A=\Psi_x\Psi_x^*`$ in their bound, padding local flag dimensions to equality. Both the Frobenius and nuclear norms equal $`P(x)`$. Their variance bound is exactly $`(2(1+1/h)^{N-1}-1)P(x)^2`$. See also their [fourth moment, Theorem 4.7](https://arxiv.org/pdf/2606.15350v1#page=33). The comparison here uses that estimate for a different output requirement, a normalized law with constrained scalar amplitudes.

### From the separate projections to a normalized list

Choose the grouping, tree and auxiliary sizes **separately for each term** $j$ before the draws. Let $`B_j`$ be its bound from (2). Take the draws independent, form the raw weights $`q_x=M^{-1}\sum_j |f_j(x)|^2`$ and put $`z=\sum_x q_x`$. For $`a=M^{-2}\sum_j(B_j-1)`$, independence between draws at each word gives

```math
 \mathbb E z=1,\qquad
 \mathbb E\sum_{x:P(x)>0}\frac{q_x^2}{P(x)}\le 1+a .
```

This averages over words with weight $`P(x)`$. No simultaneous relative accuracy or union bound over the alphabet is needed. Since $`\mathbb E z^2\ge1`$, there is a draw with $`z\gt0`$ for which the sum is at most $`(1+a)z^2`$. Otherwise its expectation would be strictly larger. Thus one common list, normalized by $z$, satisfies

```math
 4\,\mathrm{TV}(P,Q)^2\le
 \sum_{x:P(x)>0}\frac{(Q(x)-P(x))^2}{P(x)}
 =\sum_{x:P(x)>0}\frac{q_x^2}{z^2 P(x)}-1\le a,\qquad Q(x)=q_x/z .
 \qquad (3)
```

The inequality is Cauchy–Schwarz. The mean-one step matters because individual draws can vanish or have very different masses. Absorb $`1/\sqrt{M z}`$ into each scalar term. Draws are a proof of existence, so no fresh random seed or flags are given to the represented distribution.

## Two ways to spend the projection

**All edges on the same tree.** For the instrument, take a path with one vertex per time and all that site's flags grouped there. Contract each random tensor with the local flag leg, leaving exactly the physical symbol and paired virtual indices. Their dimension across a path edge is at most $`D h`$. A physical bit can be moved onto its own leaf using dimension two, and endpoints of degree two can be absorbed. The resulting scalar tree has no internal sums of squares or discards. Equations (2)–(3) now give (1). More generally a tree purification with local flags on its vertices has, at the same cost (3), scalar terms on that tree with bond at edge $e$ multiplied by $`h_e`$.

**Only nominated cuts.** Put the source on the chronological tree above with bit leaves. For term $j$, nominate any bipartitions of the word. For each, choose a separating set of edges and color all tree vertices by the side of the leaves in their component after removal. Assign leafless components arbitrarily. Promise only that the scalar flattening at each nominated split will have rank at most the product of the original bond sizes over its separating edges. One can use minimum products independently.

Give each flag the string of colors of its vertex over the nominated splits. Group by identical strings and take auxiliary bonds one. Each random projection is a product over the groups and therefore a product across **each** nominated split. Fixing indices on the chosen separator factors the projected contraction into the two sides. Summing over those indices proves all promised rank bounds for this same scalar, even for crossing splits. A joint projection within a group may cost enormous rank on untested splits.

With at most $g$ nonempty groups per term, (2) gives $`B_j\le2^g`$ by using an arbitrary tree on its groups with bonds one. Use a single trivial group if necessary. Thus

```math
 M\ge \frac{2^g-1}{4\delta^2}
 \quad\Longrightarrow\quad
 \text{all nominated rank constraints and whole-word TV at most }\delta
 \text{ are feasible}. \qquad (4)
```

One prescribed cut per term needs at most two groups. Arbitrary families of $s$ cuts per term need at most $`2^s`$ groups. If all cuts are made by deleting individual edges of the source tree, $s$ of them leave at most $`s+1`$ groups. In particular, at list size $`\lfloor\exp(N^{1-\eta})\rfloor`$ and fixed positive tolerance, even $`\lfloor N^{1-\eta}\rfloor`$ such edge tests per term are insufficient. The source tree and each term's tests may be fixed with hindsight about the source but must precede the choice of entries. A test choosing its cut from the actual projected entries, or imposing the other edge ranks too, requires an additional argument. At width $D$ equation (4) proves no full-tree guarantee.

This is a limitation on using the low-rank premise of [Zhang, Theorem 7.2](https://zenodo.org/records/25632540) in isolation. It is compatible with the lower bounds reported in [cr-homogeneous](../cr-homogeneous/result.md), which use the tree constraints together. No verification of those bounds is assumed. The power of two in (4) is a second-moment cost of this construction. One word with product flags saturates (2), but this alone gives no lower bound on optimal list size. Compare the Kronecker projection bounds of [Meyer and Avron, Theorems 9–10](https://arxiv.org/pdf/2309.04952v2#page=7).

## Checks

[Projection.lean](Projection.lean) verifies the finite selection and normalization steps from a mean and expected second-moment bound, including zero draws and restriction to positive support. Both lemmas passed with `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The random contraction, geometry, and asymptotics are hand arguments.

[projections.py](projections.py) enumerates the 390,625 pairs of distinct two-site cores over the five-point law with exact weights. The entangled example has second and fourth moments 3 and 25, below the product fourth-moment bound 27. It checks 24 tree partition sums and the failure of the tree product on a triangle. A seeded construction on the [two-state source](../cr-homogeneous/binary.md#the-instrument-and-a-uniform-pair-test) uses $`N=5,h=2,M=256`$ and original dimension two. Its actual TV is about 0.036 clean and 0.051 at half replacement. The code checks the chi-square budget using rational weights. Common normalization factors cancel and all small complex entries have integral real and imaginary parts. These examples do not test the asymptotic rates.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-boundary
python3 -B "$ticket/projections.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Projection.lean")
```
