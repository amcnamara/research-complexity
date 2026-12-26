# A local packing test on the exact seed images

Use the [fixed K3 hypotheses and notation](shift.md#conventions-and-precise-statement), in particular the extra single positive supplier with all the local tests. Fix $`P\ge1`$ and take $D$ large enough that $`DL\ge4r`$ eventually. One can make the following additional demand on the hard classes there, without changing the fixed polynomial test convention.

First fix **one** of the joint contexts in (5)–(6), including the two weights and all its common literal losses. Write $`\mathcal A_+,\mathcal A_-`$ for the respective sets of possible $V$ in the two row domains of that context, before choosing the laws. These sets use the actual local tests, original and new traces, class labels and fixed patterns. In particular $`\mathcal A_+`$ consists of distinct inclusion-minimal images of a common size $`\ell`$. One counts sets, even when several polynomials have the same image.

Within these domains the laws can be chosen to satisfy the following property on **each** side. Let $z$ be any support value of $V$ on that side. For every Hamming distance $`t\gt\lfloor DL\rfloor`$ attained from $z$ by another support value on the same side, the corresponding set

```math
 \{y\in\mathcal A_\pm:\mathrm{dist}(z,y)=t\}
 \qquad (11)
```

contains **more than** $`2^{Pt}`$ points at pairwise distance greater than $t/4$. These alternatives belong to the fixed context. They need not all have positive mass under the final law.

In particular there are such distances on the true side by [the ball test](near.md). There $`t\le 2\eta\ell`$ since both words have at most $`\eta\ell`$ ones in the changing region. By taking successively larger fixed constants and smaller fixed $`\eta`$, failure forces a sequence with $`t/L\to\infty`$, $`t/\ell\to0`$ and the logarithm of the packing size divided by $t$ tending to infinity. This last assertion uses a diagonal choice of lengths. No circuit build with an unbounded exponent is inferred.

**Sufficient geometric condition.** Suppose for some fixed $P,D$ every sufficiently large seed has the following property. Around every minimal image, among the same-size minimal images at any distance $`t\gt DL`$, the maximum packing at separation greater than $t/4$ has at most $`2^{Pt}`$ members. Then the ordinary premise and supplier give a single positive rank of width $`O(m/L)`$ at one polynomial degree. It suffices to have the bound up to $`2\eta\ell`$ for any fixed positive $`\eta\lt1/2`$. This is the contrapositive, increasing $D$ as needed. The geometric condition remains unproved for the actual seed.

## Avoiding infrequent changes

Work on one side in a fixed context. Put $`\mathcal A=\mathcal A_\pm`$. For any $`z\in\mathcal A`$ and integer $`1\le t\le m`$, say a partition admits a change if some $`y\in\mathcal A`$ at distance $t$ differs from $z$ only inside a union of at most $r$ blocks. Draw independent uniform block labels on the $m$ coordinates, with $`B'=2^q r`$ blocks and $`q=\lceil 2P+8\rceil`$. Round $P$ up first.

Suppose the sphere (11) at $`t\gt DL`$ has packing number at most $`2^{Pt}`$. Take a maximal packing, so every point in the sphere is within $t/4$ of some centre in the packing. If the partition admits a change, the corresponding centre, itself at distance $t$ from $z$, has at least $`3t/4`$ of its changed coordinates in that union. Indeed each discrepancy of the centre from $z$ outside the union is also a discrepancy from $y$. Enlarge the union to exactly $r$ blocks. A union bound on centres, block choices and subsets of the centre's $t$ discrepancies gives

```math
 2^{Pt}\binom{B'}r 2^t (r/B')^{3t/4}
 \le 2^{Pt+r(2+q)+t-3tq/4}
 \le 2^{-t}.
 \qquad (12)
```

Here $`4r\le t`$ and $`q\ge2P+8`$. The packing is used solely in the probability estimate.

Take a list of $`M=m^3`$ independent partitions. For each $z,t$ with this small packing, the probability that more than $`M/(2m)`$ entries admit a change is at most

```math
 \binom{M}{j} 2^{-tj}
 \le (2\mathrm e m\,2^{-t})^j,\qquad j=\lceil M/(2m)\rceil .
```

This is $`o(2^{-m}/m)`$ uniformly since $`m=\Theta(L^2(\log L)^3)`$ and $`t\gt DL`$. Fix a list working simultaneously for all such $z,t$ by union bound. The list can depend on the fixed context.

For a given $z$, mark every distance at which at most $`M/(2m)`$ entries admit a change. Assign the row the first partition that admits **none** of those marked changes. At most half the list is excluded, by summing over $m$ distances. Thus any change actually admitted by the assigned partition at distance greater than $DL$ satisfies the claimed packing conclusion.

There is a reason for using the frequencies. A test for existence of a change for one list entry and one distance is a single existential predicate over a row in the specified domain, with the required distance and block constraint. The domain has polynomial ordinary membership circuits. The [all-length argument](blocks.md#choosing-among-more-than-polynomially-many-contexts) therefore gives polynomial ordinary size for the test. There are only $`mM`$ of these flags per side. Counters and first-choice comparisons are polynomial too. Even a packing of size $`2^{Pt}`$ could be too expensive to present as an extra input. No such list of centres or test of the packing number is required.

## The second restriction and the order of prices

Make the two assignments separately in the first context. Split both domains by their list indices and agree on a pair of indices through the usual AND and OR gluing. There are at most $`M^2`$ pairs. Apply [the block transfer](blocks.md) to the word $V$ with the positive assigned partition and then the negative assigned partition. Each application freezes the word identically on both sides outside at most $r$ blocks, as its gap is at most $s$. The two partitions can differ. Every pair of final rows from one side thus differs in $V$ within at most $r$ blocks of that side's assigned partition. This witnesses admission of the corresponding change from either centre in the **first** context, proving (11)–(12) for those rows.

Start the price calculation with the final inverse-polynomial advantage tests, including (1) of the ball test. Turn a uniform guarantee of such advantages into exact separators by the [finite voting argument](shift.md#fixing-the-joint-pattern-and-charging-the-wires). Next pay the two block transfers, the membership circuits and both assignment splits. All selectors inside a fixed first context have polynomial size with bounds uniform in that context. There is no demand that the random lists be computable from the context. If every first context could be solved this way, the **first** block transfer could select a correct separator of that overall size, regardless of its construction. It only checks its description on rows of the first context. This handles dependence on a potentially very large set of fixed patterns. All three applications use a fixed number of quantified blocks. Finally use the trace assembly and choose the hard-start exponent to dominate this price. Consequently some first context and final refinement support the required laws.

## Feasibility controls

There really are minimal images at the low end of the exact K3 range. For large lengths $`c\gt2`$. The polynomial $`(2x-k-1)^2`$ has exactly $`\lceil k/2\rceil`$ values on the prescribed points. Equality of two squares identifies equal or opposite arguments, and $`m\gt2k+2`$ eventually. This pairs points reflected about the midpoint. The cardinality rule makes every such image minimal. This supplies neither the large packing in (11) nor the trace premise. Counting polynomials alone gives only $`m^c=2^{O(k)}`$ potential images, compatible at the level of this bound with $`t=o(k)`$ and a growing logarithm of the packing per unit distance.

For an **arbitrary increasing bit** there is an instructive stronger control than [the single wire](shift.md#a-genuinely-varying-coordinate-control). Set $`\ell=\lceil k/2\rceil`$ and use the threshold of $`\ell`$ ones among $`2\ell`$ active positions. Keep those positions and $s+1$ other free positions, with constant address $`m-\ell`$ and the identity head. The last free coordinate may be enabled only at addresses at least $m-p$, for a fixed start $`p=\lfloor m/3\rfloor`$. Every low true retains at least $`\ell`$ ones, and every upper false retains at most $`\ell+s`$. This is a small positive supplier valid on all inputs.

Take $`j=\lfloor\sqrt{\ell L}\rfloor`$ and fix $`\ell-j`$ common active positions. On the remaining $`\ell+j`$ active positions take arbitrary subsets of size $j$ on positives and $j-1$ on negatives. Use zero free ones on positives and all $s+1$ on negatives. Outside the retained pool take $`p-\ell`$ common fillers and one extra filler on negatives. Then the original weights are $`p,p+r`$, both endpoint addresses equal $m-p$ and the retained weights are $`\ell,\ell+s`$. The same large shift and loss occur, and both replays leave the respective retained words unchanged. All variable positions, free positions and the extra filler can be put in one block with the common core outside. Thus (5)–(6) are compatible with this example for large lengths.

At each positive centre take new subsets of size $j$ from the remaining $`\ell`$ available positions disjoint from the centre's variable set. Their distance from the centre is $t=2j$. A ball of radius $`t/4`$ among these alternatives replaces at most $`j/4`$ members, so its size is at most

```math
 2^j\sum_{a\le j/4}\binom{\ell}{a}
 \le 2^j(4\mathrm e\ell/j)^{j/4}.
```

Divide $`\binom{\ell}j\ge(\ell/j)^j`$ by this bound to lower bound a maximal packing. Its logarithm divided by $t$ tends to infinity, since $`\ell/j\to\infty`$, while $`L=o(t)`$ and $`t=o(\ell)`$. The same calculation uses $j-1$ in place of $j$ on negatives, with one more available position. Yet a positive counter on the active positions separates perfectly. This checks compatibility of the packing scale and common losses with easy answers. It leaves the specific image geometry and the simultaneous hardness of K3 open.

[Sphere.lean](Sphere.lean) checks the discrepancy inclusion, the fraction in the selected blocks, the exponent in (12) and the simultaneous avoidance arithmetic. [sphere.py](sphere.py) checks 9,232 cover triples, all 2,187 partitions into three labelled blocks on seven positions for a finite assignment test, 1,848 bounds by integer counts, 5,824 local threshold cases and 176 shifted profiles. These finite checks do not establish the asymptotic sampling or circuit results.
