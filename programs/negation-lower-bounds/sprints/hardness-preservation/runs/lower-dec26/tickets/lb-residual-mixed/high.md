# Leaves already above threshold

We extend [the capacity theorem (9)](capacity.md) and show a limitation of this extension. An already high threshold score does not imply that a leaf answer is computationally easy.

## Positive information sufficient on isolated inputs

Allow any number of leaves of base score one, regardless of their base answer. In place of (6) for these leaves suppose there is a common vector of $`o(Q)`$ Boolean signals $`V(x)`$ from a jointly polynomial positive circuit, with the following property for each such leaf $l$. There is an increasing function $`J_l`$ of this vector with

```math
J_l(V(x))\le h(\pi_l(x))\quad\text{on every input, with equality on every isolation}. \qquad (13)
```

Constant leaves can use constants. The functions $`J_l`$ are for the proof and have no size bound. The physical implementation is the original one with all its costs. Keep the remaining leaves as in [the tree charge](charge.md), including the allowance for $`o(D)`$ arbitrary exceptions. Then **(9) still holds**.

In particular, if each of the high leaf answers has a polynomial positive implementation on each isolated cube, take one signal per leaf, the OR over the $r$ isolated computations applied to their respective words. This is below the answer by monotonicity and equals it on every isolation. There are $`O(D)=o(Q)`$ such signals. This covers the [maximal losing guard](guard.md) despite $`E=r`$. It also permits, for example, high leaves depending on only $`O(\log n)`$ distinct bits per isolation, by writing the positive truth tables on those bits. Condition (13) can also use a few positive signals and a readout of unbounded complexity.

## Charging proofs that use a designated leaf

Keep the clean and dirty subtrees and all upper leaves as in [the decomposition](charge.md#separating-exceptional-leaves). For an isolated source $i$ use the following polynomial positive tests at clean nodes. At each node compute both an upper bit and a marked bit. A marked bit means that **some** proof of the upper bit uses at least one designated low leaf.

* A leaf of base score one has upper bit one and mark zero. A leaf of base score zero designating $i$ uses its actual isolated threshold as both bits. Other low leaves have both bits zero.
* A majority node takes majority of the upper bits. Its mark is the OR over ordered pairs of distinct children of the first child's mark AND the second child's upper bit.

Take $`L_i`$ to be the OR of the clean root marks, now including every clean root. Choose $`I_0`$ and losing words as before by $`L_i=1`$. On the joint losing installation each node's score increase dominates the count of sources marking it in the separate tests. At leaves this follows from uniqueness of the designation. When the base child scores have positive sum, increments add and each parent mark requires a child mark. When all three base child scores are zero, **every upper proof of a child uses a designated leaf**. Indeed an unmarked proof, meaning a proof using only base-high leaves, would already force positive base score there by induction from two positive children. Thus each source marking the parent contributes at least two child marks. The same subtraction bound proves [(7)](charge.md#a-lower-bound-on-the-score-on-losing-installations). The isolated low upper bound on the score is unchanged since base-high scores cannot rise. The cut proof therefore still gives (8).

After pinning $`I_0`$, each $`L_i`$ is cheap and below $h$. It vanishes on the compared positive apart from an $`o(1)`$ event as before. On the successful row caps every actual positive proof at a clean root gives an upper proof there. If it used a designated low leaf it would give a mark. Other low leaves cannot be true. Hence the actual proof uses only high leaves. Count all signals $V$ beside the extra tree input positions in [the simultaneous preservation proof](capacity.md#accounting-for-the-extra-positions), at additional cost $`o(Q)`$. Every true signal on the positive persists on the negative. By (13) all high leaves of the proof persist too, even when the negative has many nonempty words. This is the required direction at the clean roots. The rest of the argument for (9) is unchanged.

## A high projected leaf can require linear information

Here is an obstruction on the **same seed**, including arbitrary sharing across many copies. There are fixed sets $C$ of $`s=\lceil k/2\rceil`$ positions with $`h(C)=0`$ such that the map

```math
x\longmapsto \bigl(h(C\cup x_i)\bigr)_{i=1}^{b},\qquad 1\le b\le 2D,
```

requires $`\Omega(bm)`$ signals in (13) for every fixed polynomial gate budget, even though every leaf is just a projection with constant score one. It suffices to require an increasing readout that accepts whenever any isolated leaf passes, and rejects whenever **all** leaves fail on a joint input. Taking the OR of the $`J_l`$ would give such a readout. Thus even compressing the collection only to this extent is expensive in the number of supplied bits.

Choose $`z\gt0`$ fixed so small that $`m^c2^k(2z)^{k/4}\le 2^{-2k}`$ eventually. Choose $C$ uniformly of size $s$ and independently take the density-$`z`$ product mask $`R_z`$. For a fixed $`d`$-set, the probability of containment in $`C\cup R_z`$ is at most $`(s/m+z)^d`$, by assigning positions to the two sets and sampling without replacement. Sum over the at most $`m^c`$ qualifying images and at most $`2^k`$ subsets of each. There is a fixed $C$ such that

```math
\Pr\left[\exists S\in\mathcal H:\ |S\cap(C\cup R_z)|\ge k/4\right]\le 2^{-2k}. \qquad (14)
```

Here $`\mathcal H`$ is the family of qualifying supports. This implies $`h(C)=0`$. Simultaneously on all $b$ independent masks the event in (14) is absent with probability $`1-o(1)`$. On those masks adding fewer than $`k/4`$ further positions to any word cannot make a leaf pass.

Suppose a vector of $`t=o(bm)`$ polynomial positive signals suffices along a subsequence. For each signal $e$ and word $i$ use the isolated function $`g_{ei}`$ and put $`q_{ei}=\Pr[g_{ei}(R_z)=1]`$, $`s_e=\sum_i q_{ei}`$. Choose a fixed $p$ with $`2p\le z^{200}`$. Use the **original** image $Y$ of a uniform polynomial of degree below $c$ on all $k$ evaluation arguments, so it qualifies with probability $`1-o(1)`$. Compare a positive isolated on a word $i$ at $Y$ with a negative candidate at density $p$ on $i$, density $z$ on the other words, allowing a set of additions from $Y$ in word $i$. All masks and $Y$ are independent.

Use [the two cutoffs](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#two-successive-cutoffs) with the $t$ signals as outputs and no graph count. The number of excluded **positions** is $`O(t((\ln n)/m+(\ln m)/m^{1/10}))=o(bm)`$. Choose $i$ uniformly among the remaining indices. Except with probability $`o(1)`$ all passing signals outside a list of size at most $`m^{6/5}`$ already pass on the negative candidate. This uses the isolated input $`Y\subseteq R_p\cup Y`$ and only outside masks for restoration.

On each listed output use [the two successive label reductions](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/preserve.md#reduction-to-singleton-activations) with empty starting mask and fresh density $p$. This use needs no initial reserve. The lower interval is all subsets of $Y$ and the upper interval is all supersets of $`R_p`$. The construction of the labels depends only on the function. With probability $`1-o(1)`$ the interval conclusions hold simultaneously on the list. Include in the additions all positions of all nonsingleton minimal terms hit on $Y$. Their expected total is $`O(m^{1/5}(\log m)^4)=o(k)`$ as in (14) of that proof. An empty term needs no addition.

If a label has $`d\ge1`$ singleton terms, add one of the hit singletons only when at least one is in $Y$, none is in $`R_p`$, and all other isolated restrictions of the same signal fail on the outside masks. Its expected cost at this pair $`e,i`$ is at most

```math
\frac{k}{m}d(1-p)^d\exp(1-s_e).
```

Indeed the three tests concern independent samples. Further, $`q_{ei}\ge p-o(1)\ge p/2`$ since a single singleton already makes the label pass with probability at least $p$ on $`R_p`$, and the upper-interval error per signal is $`o(1)`$. Thus the expected cost is at most $`C_p(k/m)q_{ei}\exp(1-s_e)`$ for a fixed constant $`C_p`$, using the bounded supremum of $`d(1-p)^d`$. Summing first over $i$ uses $`s_e\exp(1-s_e)\le1`$. Averaging over the eligible words gives total expected singleton cost $`O_p(tk/(bm))=o(k)`$.

With probability $`1-o(1)`$ fewer than $`k/4`$ additions therefore preserve all positive signals simultaneously. The upper interval restores the actual isolated functions and positivity allows all the other words as well. By (14) and domination of the lighter mask by the denser one, the later input loses in every leaf. The isolated input wins, contradicting the increasing readout. This proves the linear requirement.

Taking $b$ proportional to $D$ makes this cost $`\Omega(Q)`$. The example shows why fixed threshold scores cannot simply be discarded or replaced by a sublinear vector of positive signals. It does **not** compute the requested seed OR. If $`a\in C`$, take a minimum support containing $a$ by translating the quadratic image. Deleting $a$ makes the source lose by size, yet the projected leaf still accepts. Coordinating such extra acceptances with the exact target is a separate requirement.
