# A single report bit from a sparse fractional representation

Use [the same exact model](integer.md) with a positive weighted cover $`(U_i\times V_i,w_i)`$ of total weight $w$. It need not be optimal for this lemma. Suppose

```math
1\le d\le w,\qquad \sum_{i:x\in U_i}w_i\le d \quad (x\in X).
```

Then one report bit suffices with at most

```math
\left\lfloor 8d\log_2(\mathrm e w/d)\right\rfloor
```

supplier bits, regardless of alphabet sizes or the number of terms. In particular this handles $`d\le c w^{3/4}/\ln(\mathrm e w)`$ for a sufficiently small absolute $c$ in the assigned problem with an optimal cover.

## Predicting incidence

Set $`T_z=\{i:z\in V_i\}`$. Each supplier $x$ defines a nonnegative vector $`v_i=w_i\mathbf1[x\in U_i]`$. Its sum on $`T_z`$ is zero if it misses $z$ and at least one if it admits $z$. For a current nonempty class $F$, work only with the live indices $`I(F)=\{i:U_i\cap F\ne\varnothing\}`$. Maintain positive estimates $`r_i`$ there, initially $`dw_i/w`$. Keep the following nonnegative quantity for each $`x\in F`$ with the zero convention for the logarithmic summand.

```math
D_x=\sum_{i\in I(F)}\left(v_i\ln(v_i/r_i)-v_i+r_i\right).
```

Nonnegativity follows termwise from $`\ln u\le u-1`$. Initially $`D_x\le d\ln(w/d)+d`$. On passing to a subclass discard all newly dead indices, which only helps.

If no two questions incident to $F$ have disjoint supplier supports within $F$, one bit suffices. Indeed, for any actual observer input the permitted questions with a forced bit all force the same bit by pairwise intersection. Send it, with a default if unused. The common reader applies $`D_2`$. Otherwise take a disjoint pair and let $`a\le b`$ be the sums of $`r_i`$ on their respective live index sets. Both are positive. These index sets are disjoint since a live common rectangle would supply a witness for both.

Branch on admitting the first question. The negative branch deletes the first set, lowering $`D_x`$ by at least $a$. The positive branch deletes the second set, lowering it by at least $b$. Every branch loses an incident question, so the tree terminates.

## Paying for the branches

If $`a\ge1/8`$ keep these decreases alone. Their charges satisfy $`e^{-8a}+e^{-8b}\le 2/e\lt1`$.

If $`0\lt a\lt1/8`$, additionally multiply the estimates on the first set by $`1/(2a)`$ on the positive branch before discarding dead indices. There the true mass on this set is at least one, so the decrease is at least

```math
b+\ln(1/(2a))-1/2+a\ \ge\ \ln(1/(4a)).
```

Indeed the estimated sum increases by $`1/2-a`$. For the two lower bounds on the decreases we have

```math
e^{-8a}+(4a)^8\le1.
```

For $`8a\le1`$, $`1-e^{-8a}\ge4a`$ by $`e^{8a}\ge1+8a`$, and $`(4a)^8\le4a`$.

Use these public lower bounds as edge costs. The product of $`e^{-8\,\mathrm{cost}}`$ along each path gives leaf weights summing to at most one by the two inequalities. A supplier reaching the leaf certifies that the path costs sum to at most its initial $`D_x`$. Thus there are at most $`\exp(8d\ln(\mathrm e w/d))`$ leaves. To obtain the stated floor for binary lengths, use the following slack. In both cases the same charge inequalities hold with **six** in place of eight. For the large case $`2e^{-6/8}\lt1`$. For the small case $`1-e^{-6a}\ge3a`$ and $`(4a)^6\le3a`$. Hence the ceiling of the length using six is at most the floor using eight since $`2d\log_2(\mathrm e w/d)\gt2`$. The supplier sends the padded leaf name, and no part of it is sent again.

## A tight scale for requiring one bit

In [ordinary indexing](examples.md#equal-size-measures) take $t$ rows and $h$ ordinary symbols with the additional dummy option. The canonical cover has $`w=th`$ and $`d=t`$. If a class has two ordinary symbols possible in any row, all four assignments to them need different reports. Consequently a one-bit chain must distinguish all $`h^t`$ words without dummy symbols. Sending the whole word after replacing dummy symbols by one attains the lower bound $`\lceil t\log_2 h\rceil`$. This matches the order when $`h\ge2`$.

## The remaining issue

One can always send $`O(w/d)`$ additional bits to reduce the largest supplier weight to $d$. While a supplier touches weight above $d$ among indices still attached to outstanding questions, remove every outstanding question it admits and send its one label in a public slot. All its incident live indices disappear. Different steps therefore charge disjoint weight, and at most $`w/d`$ slots are needed. The reader locates the slot by the question. The residual cover has supplier weight at most $d$. At the present budget this recovers the logarithmic loss. It is the requirement of a single bit on the residue that costs the logarithm on indexing.
