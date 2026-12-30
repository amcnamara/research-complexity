# One actual translate through many role changes

Fix the price families before specifying the list of splits. The [binary strings](roles.md) can be replaced by strings on a larger alphabet. This allows **one point** of the negative term to optimize every price along any short sequence of selector changes. It also covers all assignments of a moderately sized set of labels, with the other roles held fixed. No changes to the columns are needed.

## 1. A simultaneous guarantee

Write $`l=\lceil\log_2(N+1)\rceil`$. For sufficiently large $N$ set

```math
  h=\left\lfloor N^{1/3}/l\right\rfloor,\qquad q=2^{\lceil\log_2(h^2)\rceil},\qquad r=6hl,\qquad d=\log_2 q-1,\qquad S=qr .                              \qquad (61)
```

Here $h$ counts splits, independently of the counter in (38). There is a **single** pair $H,P$ as in [the support control](control.md) with one price family per nontrivial split, including every profile and all three tests whenever defined. It has $n=(2+o(1))N$ physical labels and

```math
   \mathrm{xc}(H)=O(SN),\qquad |J|=O(SD\log D)=o(n^3),\qquad e=O(D),\qquad S=O(N/\log^2 N).
```

All the conclusions about support values on tested prices, fixed columns, one exceptional support, and ranks in [sections 4 and 5](roles.md#4-one-exceptional-support-even-across-test-types) hold. Each of the following collections has one common actual optimizer in $H$ for **all** its prices, as well as the primary comparisons.

* Every walk of at most $h$ splits, changing at most two labels per step. One may interchange a selector and a payload at every step.
* For any set of at most $d$ labels and any fixed roles on the rest, all nontrivial splits obtained by changing roles arbitrarily on this set. This can include $`2^d=\Theta(N^{2/3}/\log^2 N)`$ splits.
* All but a fraction $`2^{-r/2}`$ of lists of $h$ independent uniform nontrivial splits. The same bound holds both for uniform splits with $`\lfloor N/2\rfloor`$ selectors and for the fixed-weight law of [equation (57)](cost.md) with $`a=\lfloor(N+1)/4\rfloor`$.

The point may depend on the collection. It works on every binary word as a common translation. For example, put one selected bit in a permanent selector and leave the variable labels unselected. Put the selected payload bits first at that selector, with the same correct counter word throughout. This gives one actual common winning sum on mixed tests throughout the second collection. With one variable bit selected as well, the same physical word can switch between the two bare tests, with every active order putting the current selected payload first. In the mixed test the counter must still encode the actual payload size.

## 2. Switch criterion

Use $r$ weights and $q$ symbols per weight in [the simplex construction (59)](roles.md#2-where-the-two-optimizers-meet). Give each split $A$ symbols $`\gamma_j(A)`$ and use exactly the indicated symbol in the price at each index $j$. All $S$ symbol positions have their own spare groups. The deficit formula (59) is unchanged. A collection shares a maximizer **if and only if** at some single index $j$ the symbols distinguish its distinct splits. Indeed any positive weight must have this property, by the simultaneous zero deficits. Conversely put unit weight on that index and set the different switch vectors there equal to the requested selector indicators. Use zero guard shift. All unrequested vectors can be set to zero.

For each $j$ the $q$ copies of (51)–(52) in one selector block share the same private fraction of the raw inputs, bounded by $`\alpha_j`$. Each of the $q$ sets of reports on a true word lifts with these shares by averaging integral switches separately. Only **one** copy per index contributes a payment at a child, so their sum is again affine in the original inputs and reports. Each row lift costs $`O(SN\log N)`$. The ordinary constraints, including all the reports, need $O(D+SN)$ slots. The extra good orbits to equalize the supports use $O(nS)$ slots. This proves the budgets and keeps the proof of (60) unchanged.

## 3. Existence of the labels

Identify splits with indicator vectors, using addition modulo two. Take $r$ independent uniformly chosen linear maps from $N$ bits to $`\log_2 q`$ bits. The maps supply the symbols. For a fixed nonzero difference, its image is uniform since the image of any one participating basis vector is uniform conditionally on the others. Consequently a specified list of at most $h$ distinct splits fails to be distinguished at a given index with probability at most $`\binom h2/q\le1/2`$. Failure at every index has probability at most $`2^{-r}`$.

The useful point about linear maps is that translating an entire list preserves all collisions. Thus for walks it suffices to start at the zero vector, allowing arbitrary vectors during this count. Pad with repeated entries if needed. There are at most $`(1+N+\binom N2)^{h-1}\le 2^{2hl}`$ increment patterns. The probability of missing any walk is at most $`2^{2hl-r}`$.

For each coordinate set of size at most $d$, injectivity on its full coordinate subspace fails at a given index with probability at most $`(2^d-1)/q\lt1/2`$, by testing every nonzero difference there. Every translate of this subspace is covered at the same index. There are at most $`(N+1)^d`$ sets and $`d\le h`$ for large $N$. The probability of missing any such subspace is at most $`2^{hl-r}`$.

Finally for each of the three sampling laws on lists the expected failure fraction is at most $`2^{-r}`$. By Markov's inequality the probability of exceeding the stated fraction is at most $`2^{-r/2}`$ for each law. The sum of all these failure bounds is less than one. Fix a choice meeting every guarantee before using the display. There is no shared randomness, approximation or average-case restriction on the payment identity.

The elementary separation step is related to [Alon, Yuster and Zwick, page 2](https://www.tau.ac.il/~nogaa/PDFS/col5.pdf#page=2), who use families with one injective coloring per requested set. Here the universe is the set of role assignments. We need only specified collections, can use more symbols than the walk length, and must charge all symbols in the lifts. [Small checks](paths.py) compare common and pairwise optimizers and count collisions directly.

## 4. Why this implementation stops short of all pairs

Even with different alphabet sizes $`q_j`$, covering **every** pair of fixed splits by this switch criterion requires all strings to be distinct. Hence

```math
       \sum_j q_j\ \ge\ \sum_j\log_2 q_j\ \ge\ \log_2(2^N-2).
```

In the explicit block implementation each symbol incurs at least one inequality for each of the $N(N-1)$ ordered masked data inputs. At $`N=\Theta(n)`$ the implementation would spend at least cubic good cost. This only limits that implementation. There is no corresponding lower bound here for every encoding of pairwise compatibility. A **single optimizer for all splits** is separately excluded at polynomial positive width by [the marked-row bound (57)](cost.md). For example, using the same price families in all $`p=h`$ positions of (57) shows that almost universal sharing on the fixed-weight lists requires $`\Omega(hN)`$ negative inequalities at polynomial positive width. This is below the $O(SN)$ budget here. The dependence on $h$ for fixed families is unresolved.
