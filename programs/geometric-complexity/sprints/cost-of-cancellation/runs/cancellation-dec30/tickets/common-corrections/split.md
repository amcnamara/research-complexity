# Counting the comparisons that must be shared

**Signed · author theorem.** Keep one primary matching price and all the secondary exposures of [the joint count](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices) at `74b00d2e09151ff17d210fca5b82b5fa0239bcb2`. At counting cost, for every fixed $`0\lt\epsilon\lt1`$, order $`D\log D`$ **independent** active readings must come from gates serving more than $`b^{1-\epsilon}`$ selector groups. The conclusion survives discarding any block with small *net* signed contribution in the sense below. Conversely if every gate serves at most $L$ groups the necessary joint rank plus $`O(D)`$ is at least of order $`b^3/(L\log b)`$. We never add ranks from different secondary prices as if they were different gates.

## 1. Fixed data

Use [the two-sided nested test](../incident-pairs/nested.md) at `f31a422817bb69cd07500c71efc079ea02c1b908`. One signed affine and binary maximum graph computes an exact support on all real directions. At the primary price retain the actual winning vertices and impose selector overlap on all incident gradients. The ambient data include every pair, also the pairs with zero price. Allow any shared affine preprocessing, depth, signs, skips and ties. The price rows are deterministic. No random graph or approximation is used. If starting with global bounded absolute error, first take the recession graph and apply the exact hypotheses there.

There are $b$ selectors, $b$ labels on each side, $`D=3b(3b+1)/2`$ coordinates, $`p=\lfloor b/\log b\rfloor`$ prefix labels and $q=b-p$ targets per side. Use natural logarithms. There are $h=2pq$ prefix-to-target weights $X$, $`N=(2-o(1))b^2`$ variable cells and $`z=2\binom q2`$ pure target-pair coordinates. A group $i$ means a selector and side, with at most one variable cell per target. Write $a$ for a cell. Fix the prefix orders before varying the $`p^N`$ arrays $\lambda$. Write $`P_a(l)\in\mathbb R^h`$ for the vector marking the first $l$ prefix labels paired with the target at $a$, in the fixed order for that group. The row of $`M_\lambda`$ at $a$ is $`P_a(\lambda_a)^\top`$.

Retain any family $\mathcal A$ of fraction $\eta$. Choose any realizing open weight patch per array and actual open continuations through that exposure. These choices may be coordinated across the entire family, with any compatible resolutions of persistent ties. Work in the directional graph at the primary price. Its physical labels are the original tied gates $T$, and its raw gradient map is $\Lambda$. Let $`u_a^\lambda`$ be the backward coefficient difference on these labels for the through-minus-before pair. Include the $z$ dummy four-word columns in the total list. Let $U$ be the span of the list. Let $r$ bound the joint correction rank on $T$ for **any one** section of the full graph. Use the [parent embedding and dummy calculation](../incident-pairs/nested.md#active-span). In its notation,

```math
\Lambda u_a^\lambda=F(P_a(\lambda_a),e_a,Z_a^\lambda),\qquad
\Lambda u_l^{\mathrm{dummy},\lambda}=F(0,0,e_l).
```

In particular $`\dim U\le h+N+z+r`$. Indeed subtracting the projection of the section on the gradient images fixes $`U\cap\ker\Lambda`$, so this kernel has dimension at most $r$. For each group $i$ let $`E_i`$ be the span of **same-cell changes** $`u_a^\lambda-u_a^\nu`$ for $a$ in that group and arrays in the family. Put $`E=\sum_i E_i`$. The cell coordinates cancel, so

```math
\dim E\le h+z+r .                                                         \qquad (1)
```

The pure pair term $z$ is retained here. The choice of continuations need not agree when two columns mention the same vertex.

## 2. Split the signed price readings

Write $`W_\lambda X`$ for the secondary price. On $U$ the linear map $`Q_\lambda`$ taking a backward column to its $h$ price readings can be signed so that

```math
\langle Q_\lambda u,X\rangle=\langle\Lambda u,W_\lambda X\rangle,\qquad Q_\lambda u_a^\nu=P_a(\nu_a)-P_a(\lambda_a).                 \qquad (2)
```

This uses the full ambient embedding. It is independent of earlier targets because those target-pair prices are zero.

By the [two-slot identity](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`, each $`Q_\lambda`$ is a sum of vector multiples of fixed scalar slot forms on $U$. To see this directly, write the derivative graph as $`v=[s]_+`$ with $`s=Lw+Hv`$. Pair the slots $`H^\top-I,I`$ with $`[s]_+,[-s]_+`$, respectively. Their sum on a column is $`-\langle L^\top u,w\rangle`$. Negate and vary $w$ over the chosen open patch. Only the slot at a strict gap can contribute, at most one per label. Its scalar form vanishes on all chosen columns of **that** array, since all its continuations use that same strict branch. Persistent gaps on the patch have zero variation, even if further perturbations resolve them differently.

Fix a list of $m$ physical labels as the common part. For each $\lambda$ split

```math
Q_\lambda=C_\lambda+B_\lambda .
```

Use any subset of the active common slots for $`C_\lambda`$ and put the remaining contributions in $`B_\lambda`$. The subset can vary. Even arbitrary vector multipliers on the chosen active slots are permitted if the residual is charged exactly. Let $k$ bound the dimension of the span on $U$ of these chosen scalar forms on each array. One can always take $`k\le\min(m,h+r)`$, because they vanish on $N+z$ independent columns, by the display in Section 1. Define

```math
S=\max_{\lambda\in\mathcal A}\sum_i \dim B_\lambda(E_i).
```

The signed terms are added **before** taking the dimensions. For example an aggregate payment zero on all $`E_i`$ can be put in the residual at no cost, even if its separate terms have both signs and dense support. Then

```math
\boxed{\displaystyle \eta p^N\ \le\ \left(\sum_{l=0}^k 2^l\binom m l\right)\left(1+\frac SN\right)^N .}                   \qquad (3)
```

### Proof

Group the arrays by a labeled basis of their chosen common slots on $U$. There are at most the indicated number of bases, since a gate contributes at most one of two slots. In a single class all basis rows vanish on all chosen columns of **every** member. Fix one reference array $\omega$ of this class. In particular $`C_\omega`$ kills those columns. Hence (2) gives for all members $\lambda,\nu$ of this class

```math
P_a(\lambda_a)-P_a(\nu_a)=B_\omega(u_a^\lambda-u_a^\nu).
```

For each cell $a$ let $`l_a`$ be the number of different lengths occurring in the class. Subtraction from its shortest prefix gives $`l_a-1`$ independent changes. Read the last occupied coordinate of the longest participating prefix and proceed downwards. For distinct cells of a group the coordinates are disjoint because the targets differ. Thus $`\sum_{a\text{ in }i}(l_a-1)\le\dim B_\omega(E_i)`$. The class has at most $`\prod_a l_a\le(1+S/N)^N`$ arrays by arithmetic-geometric means. This proves (3). It used only one reference map per class and did not sum dimensions over $\lambda$.

### Multiplicity after any kernel split

Suppose the residual on $E$ factors through a fixed collection of scalar readings. Each is nonzero on at most $L$ of the subspaces $`E_i`$. Choose a basis among these readings on $E$. Its restrictions span the restricted readings on every $`E_i`$. Counting the nonzero restrictions of basis elements gives

```math
S\le L\dim E\le L(h+z+r).                                                \qquad (4)
```

It even suffices to have a different such collection for each reference. One may take the two physical slot forms from every residual label if each meets the cap. This tests **both** signs, including the incoming term in the complementary slot. It also permits a linear change of basis, redundant gates, or a part whose entire signed contribution vanishes on $E$. The full physical cost still includes those gates. Formula (4) does not require independent selector blocks and in particular avoids assuming that their kernels are disjoint.

## 3. Consequences

Assume constant positive coverage. All statements allow the graph, section, family, patches, split and continuations to be optimized in that order or jointly.

* If $m=0$, (3) and (4) imply $`L(h+z+r)\ge N(p\eta^{1/N}-1)`$. Hence $`r+O(D)=\Omega(b^3/(L\log b))`$. In particular for bounded multiplicity this gives the stretch cost on distinct physical gates.
* For any fixed $`0\lt\epsilon\lt1`$, if $`m=O(D\log D)`$ and $`S/N\le b^{1-\epsilon+o(1)}`$, then $`k=\Omega_\epsilon(D\log D)`$. Indeed the log of the basis count must be at least $`(\epsilon-o(1))N\log b`$. For $`k=o(N\log b)`$ that log is $`o(N\log b)`$ by the binomial sum through $k$ out of $2m$ positions. This works on any subsequence. The constant also depends on the size bound. The same estimate shows that the fraction of all possible arrays with active common dimension below a sufficiently small constant times $`N\log b`$ is $`\exp(-\Omega_\epsilon(N\log b))`$, keeping the split, budget and residual bound. One may group just that subfamily using the original $U$.
* In particular, in a **counting-size graph** take as common the gates with either slot nonzero on more than $`b^{1-\epsilon}`$ groups. On each array include only active slots that themselves satisfy this strict threshold. Since $`r\le |T|\le G=O(D\log D)`$, (4) supplies the preceding hypothesis. For a typical retained array, $`\Omega_\epsilon(D\log D)`$ linearly independent readings on $U$ are active among these gates. This counts individual labels. The changes witnessing the support of a given slot can involve different arrays. More generally, use any common list of this size after moving an arbitrary signed-zero aggregate or low-rank residual out of it.
* Even with **unlimited** additional gates of multiplicity $`L\le b^{1-\epsilon}`$, the common budget $`m=O(D\log D)`$ forces $`r=\Omega_\epsilon(D\log D)`$. Otherwise along a subsequence (4) implies the second bullet, contrary to $`k\le h+r`$.
* With bounded $L$ and a joint cap $`r\le N`$, (4) gives $`S=O(N)`$. Bounding the first factor in (3) by the binomial sum through $N+h$ out of $2m$ requires $`m=\Omega(b^3/\log b)`$, **in the common labels alone**. Indeed eventually $`2m\gt N+h`$ by comparison with $`2^{2m}`$. Rearrange $`(2em/(N+h))^{N+h}\ge\eta(p/O(1))^N`$ and use $`h/N=O(1/\log b)`$.

With all labels common and zero residual, (3) recovers the count of [the parent](../all-continuations/joint.md). The early [pivot refinement](../permutation-masks/trim.md) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` prices a different table rank. Here the unpriced part of the basis enumeration is controlled by **net residual images of the same-cell changes**. No bound forces that part to be cheap on all graphs. A graph with counting size would have to exhibit widespread sharing, and (3) alone allows it.

## Verification

[Split.lean](Split.lean) checks reference subtraction, the image rank inequality, the multiplicity count from supported pivots and joint independence of the disjoint prefix changes. All four report `propext`, `Classical.choice` and `Quot.sound`. [split.py](split.py) tests all 729 arrays of six cells with three lengths under three splits, yielding 729, 64 and 1 classes. It verifies the fixed-reference identity, cancellations, ranks by group and the class sizes, and tests all nonsingleton subsets of up to nine prefix lengths. The example is a linear row test. Graph normalization, the basis argument and asymptotics are hand proofs.
