# Fixed extra TV permits bounded support for paired recommendations

**VALUE · j20-value · 20 December 2026 · seat 3.** Start `e27decdfb`, second window. The tag graph used in [the relative wire counterexample](../information-dec20/i20-value-relative.md) at `4148b2148` cannot force a fixed TV margin against redesign at its displayed achievable price. The bound here applies to arbitrary state and observation alphabets, including channels whose report rows have unbounded support. It does not require Bob to know when his answer is correct.

## Model and conclusion

Use [announced pairs (1)](../information-dec20/i20-value-subsets.md) at `028c60768`, [checked](../information-dec20/i20-check-subsets.md) at `445f7a961`. Alice sends a fixed-length advance message about the state word. Bob alone observes independent rows of $A$. When given two distinct positions he returns the alternatives there and a constant baseline elsewhere. The target is the product of the prescribed rows of $C$. TV is scored after averaging, worst over words and ordered pairs. Private coins and independent shared bits are unlimited.

Fix any prior in the one-site criterion. The old lottery chooses an input-independent branch $b$. Every branch uses a channel $`U_b`$ from the state, independent of the observation $Y$ given the state, with $`I(X;U_b\mid Y)\le R`$. Two sites sample records independently in that branch.

Suppose each branch makes two recommendations $`i,j`$, with a mode $`h\in[m]`$. At the two sites it can produce, from their respective records, independent answers with laws

```math
P_{hi,x}\otimes S_{hj,y}
```

at states $x,y$. The first answer law depends only on the first recommendation and mode, and likewise on the right. The record itself can depend on the whole branch. Several branches may have identical recommendations. Write $`Q^h_{ij}`$ for their total weight. These are subprobability matrices of combined mass one. The original answer law is $`D_{xy}=\sum_{hij}Q^h_{ij}P_{hi,x}\otimes S_{hj,y}`$.

**Theorem.** For any $`\epsilon\in(0,1)`$, a new lottery of support bounded solely by $`m,\epsilon,B`$ preserves the same cap at this prior and loses at most $`\epsilon+\eta`$ overlap in every state pair, provided the following tail condition holds. Write $`r_i^h,s_j^h`$ for the two marginals of $`Q^h`$. Drop cells with $`Q^h_{ij}\gt B r_i^h s_j^h`$, obtaining matrices $`L^h`$ and output sublaws $`D^L`$. Assume

```math
\mathrm{ov}(D_{xy},C_x\otimes C_y)-
\mathrm{ov}(D^L_{xy},C_x\otimes C_y)\le\eta
\qquad\text{for all }x,y, \qquad (1)
```

where $`\mathrm{ov}`$ sums the entrywise minima. Hidden tags are allowed if the dropped total mass is small. More generally (1) only charges useful mass. A uniform bound at each prior and arbitrarily small rate slack gives the corresponding support bound in the operational criterion. This concerns shared branches, with no restriction on the local alphabet or total random bits.

**List condition.** Suppose for every mode and every fixed state, each possible report is compatible with at most $l$ different left recommendations and likewise at most $l$ right recommendations. The lists can depend on the true state and need never be observed. Then we may take $`\eta=\epsilon`$ and $`B=(3ml^2/\epsilon)^3`$. In particular this covers recommendations disclosed in the answers.

To see this, fix $`x,y,h`$. Give each left index the mass $`a_i`$ under $`C_x`$ of all answers compatible with it. Use $`b_j`$ similarly on the right. Both sums are at most $l$. The loss from dropping cells is at most the sum over them of $`\min(Q^h_{ij},a_i b_j)`$, by subadditivity of the overlap increment and product target mass. Suppress $h$ and put $`H=B^{1/3}`$. Rows with $`a_i\gt H r_i`$ have combined supply at most $`l/H`$, and likewise columns. Elsewhere on dropped cells $`a_i b_j\le H^2 r_i s_j\lt Q_{ij}/H`$. Sum over cells and modes to obtain (1). This argument concerns an arbitrary fixed state pair, so no prior mass lower bound is needed.

## Two approximations and their order

We prove the theorem for $`B\ge1`$. For signed tables use the absolute sum norm $`\|\cdot\|_1`$ and cut norm $`\|\cdot\|_\square`$, the largest absolute sum on any rectangle. Passing a matrix through two independent channels contracts both norms. For a rectangle, its pullback is the product of two functions in $`[0,1]`$, an average of rectangles by separate thresholding.

### Testing a sum of products

Suppose a sublaw $F$ on answers is a nonnegative sum of $K$ products of probability laws with total weight at most one. Let $T$ be any product probability target. For any $`t\in(0,1)`$ one can find an event $E$, a disjoint union of at most $`J(K,t)`$ rectangles, such that

```math
1-\mathrm{ov}(F,T)=\sum (T-F)_+\le T(E)-F(E)+t . \qquad (2)
```

Take reference measures on either side given by the sum of the target marginal and the $K$ respective component probabilities. Each has mass $`K+1`$. Round all the corresponding densities down on mesh $`u=t/(4(K+1)^2)`$. Under the product reference the density of either $F$ or $T$ changes by at most $`2u`$. Take $E$ where the rounded target density exceeds the rounded supply density. A wrong sign loses at most $`4u`$ pointwise. The two density vectors define at most $`J(K,t)=(2+1/u)^{2(K+1)}`$ rectangle pairs. This proves (2), with zero-density reference cells irrelevant.

### Weighted regularity

For each mode use a rectangular partition with at most $k$ row groups and $k$ column groups. Let $F^h$ be $L^h$ averaged within rectangles relative to $`r^h\otimes s^h`$, preserving each rectangle's mass. Null rows and columns are ignored. For any desired positive nonincreasing function $`a(k)`$, there are such partitions and finer ones with averages $G^h$ satisfying

```math
\sum_h\|G^h-F^h\|_1\le t,\qquad
\sum_h\|L^h-G^h\|_\square\le a(k), \qquad (3)
```

where $k$ is bounded in terms of $`B,m,t,a`$ alone. The order is important since (2) will be used on the coarse averages.

Here is the weighted matrix proof. It uses the two-level energy argument of [Tao v2, Lemma 2.6, (18)–(19)](https://arxiv.org/pdf/math/0503572v2#page=11) and the cut approximation principle in [Jain, Koehler and Mossel, Theorem 16](https://proceedings.mlr.press/v75/jain18b/jain18b.pdf#page=9). The latter bounds a cut error without the required feedback from the coarse size. Neither statement directly constructs a legal new channel.

Start from one group per side. The sum of squared norms of conditional mean densities in the respective product references is at most $B$, since full densities are bounded by $B$ and their integrals sum to at most one. For fixed current coarse size $k$, refine by a violating rectangle when a mode has cut residual above $`a(k)/m`$. Split both axes by its sides, at most doubling each size. The squared norm increment exceeds $`(a(k)/m)^2`$ by orthogonality and Cauchy, since the reference mass is at most one. Thus a bounded number of splits gives the fine cut inequality. If the first inequality fails, the energy increases by more than $`t^2`$, since the sum of product reference masses is at most one. Make the fine partitions the next coarse ones and repeat. There are at most $`1+B/t^2`$ rounds, proving (3).

## Implementing the coarse law

Use $`t=\epsilon/5`$ and $`a(k)=t/(J(mk^2,t)+4k^2+1)`$. For any fixed input pair let $F,G$ denote the output sublaws induced by the corresponding matrices. The law $F$ is a sum of at most $`mk^2`$ products, since each rectangle of each mode has product mass. Take (2) at that size, padding with zeros. By contraction and (3),

```math
1-\mathrm{ov}(F,T)
\le 1-\mathrm{ov}(D^L,T)+2t+J(mk^2,t)a(k) .
```

Indeed on the chosen event one pays at most $t$ from $F$ to $G$ in absolute sum and the number of rectangles times the cut error from $G$ to $`D^L`$.

The product references inside the coarse rectangles need **not** be available with the original cost bound. Instead, in each positive rectangle draw a branch from its actual conditional lottery **separately at each site** and include its index in the local auxiliary. The only shared choice is the mode and rectangle, with its retained mass. At either site the local index is independent of state and observation, so the new branch cost is the conditional average of old costs. Use the specified local recommendation on each side. This gives the product of the actual two conditional marginals within that rectangle. Use one extra branch with a constant record for discarded mass.

The absolute sum error from this replacement of $F^h$ on a rectangle is at most the sum of absolute marginal errors there, by expanding the product difference with the common rectangle mass. From $F^h$ to $G^h$ these add to at most twice the rectangular absolute sum error. From $G^h$ to $L^h$ each restricted marginal absolute sum is at most twice that mode's cut error, by taking the rows or columns of positive and negative signs separately. Thus the total absolute error before the harmless extra branch is at most $`2t+4k^2a(k)`$. This costs at most that much overlap. Adding (1), the full loss is at most $`\eta+5t`$. Support is at most $`1+mk^2`$.

## Consequences and boundary

- In [`4148b2148`](../information-dec20/i20-value-relative.md#an-unrestricted-lottery-at-every-prior), take modes given by the number of distinct tags drawn. Each candidate law depends only on its own tag and this number. The report includes its tag, so $`m=2,l=1`$ suffice for the theorem at the displayed achievable price. Moreover, along the vanishing-price sequence even a state-independent rule eventually handles any fixed extra TV by the ordinary-to-independent-record comparison applied at a uniform worst-case row divergence bound from that code. This argument uses the code's maximum divergence bound. The theorem also covers nonvanishing prices.
- [`5a91e0659`](../information-dec20/i20-value-slack-lists.md) used bounded target support and a way to reveal positions in a list. Here support in each state can be arbitrarily large and no decoder recognizes correct reports. The observation channel is fixed and auxiliary generation may vary by branch.
- An unrestricted shared index can be copied to both recommendations without being disclosed. This creates a diagonal tag matrix whose useful mass can lie entirely in the discarded tail. Also an unrestricted joint decoder may have no factorization into local recommendation laws. Extending the result requires control of those two features or a lower bound using one of them.


## Verification

[Python](j20-value-recommendations.py) via `python3.13 -B metrics/information-dec20b/j20-value-recommendations.py` checks 100 weighted tables, energy identities, cut contraction, the rectangle comparison and the conditional redraw. The actual redraw differs from the product-reference average in all 100 trials. A uniform diagonal on 100 tags with an unrelated constant target and output puts all useful mass above cutoff 99. That game itself needs one branch.

[Lean](j20-value-recommendations.lean) with project Mathlib and `--trust=0 -DwarningAsError=true` checks `cell`, `product` and `tail`. Each prints only `propext`, `Classical.choice` and `Quot.sound`. The regularity and operational arguments are by hand. Author checks only, with no priority claim.
