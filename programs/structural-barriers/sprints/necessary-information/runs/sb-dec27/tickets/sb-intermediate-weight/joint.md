# A single double logarithm for arbitrary fractional covers

In the [finite exact model](integer.md), for every fractional rectangle cover of weight $w$ and $`p=\lfloor w^{3/4}\rfloor`$ there is a deterministic chain with fixed lengths

```math
|A|\le p,\qquad |B|=O\left(w^{1/4}(1+\ln(1+\ln w))\right).
```

In particular one can take the minimum $w$. Use the [entropy construction](entropy.md) with [the full gain condition (8)](gain.md). Only the report changes. Instead of making the total missed weight very small, we select suppliers one by one. For each supplier a sample has a constant chance to cover **all** its remaining questions. The successes are increasing events under the same random draw.

## A common library for weighted tests

Keep the notation $`k=32w/p`$, $`D=\ln w`$, $`J=1+\ln D`$. We work at sufficiently large $w$, as bounded $w$ is handled in the earlier proof. Write $`\mu_i=\mu(U_i)`$ for the global supplier law. Fix any real $`k\le N\le w`$.

For a subset $R$ of cover indices and a supplier list $S$, set

```math
Z_R(S)=\sum_{i\in R}w_i\mathbf1[S\cap U_i=\varnothing].
```

There is one public library of $`\exp(O(k+\ln w))`$ lists of at most $`\lceil 8N\rceil`$ suppliers, with the following property. For **any** sequence of at most $`2k`$ sets $R$ satisfying

```math
\sum_{i\in R}w_i e^{-N\mu_i}\le1/8, \qquad (10)
```

some list in the library satisfies $`Z_R(S)\lt1`$ simultaneously for the whole sequence.

### Reducing the supplier space

Fix $`n=\lceil w^8\rceil`$ independent supplier draws from $`\mu`$ with empirical frequencies $`\widehat\mu_i`$ of the left sides satisfying

```math
\sum_i w_i|\mu_i-\widehat\mu_i|\le w/\sqrt n .
```

Such a tuple exists by taking expectations, bounding each expected absolute deviation by its standard deviation. Activate its positions independently with probability $`1-e^{-N/n}`$. For any $R$ as in (10) the expected missed weight is at most $`1/8+Nw/\sqrt n\le1/4`$ by the slope bound for the exponential on nonpositive arguments.

Hence $`Z_R(S)\le1/2`$ with probability at least $`1/2`$. All these events are increasing in the activation bits. By [finite positive association](Association.lean) the probability they all hold for one sequence is at least $`2^{-2k}`$. The count of active positions has exponential moment at argument one at most $`\exp((\mathrm e-1)N)`$ by independence. The probability of exceeding $`8N`$ is less than $`e^{-6N}`$. Keeping only short successes leaves probability at least $`2^{-2k-1}`$.

### Reducing the number of tests

Counting the actual subsets $R$ could depend on the smallest weight. Instead approximate the **function** $`Z_R`$ on all $`2^n`$ possible activation masks to additive error $`1/8`$. Under the law that draws $`i\in R`$ with probability $`w_i/w`$ and otherwise draws a dummy, evaluate the indicator that the active positions miss $`U_i`$. The dummy always returns zero. Its mean, including the dummy, is $`Z_R(S)/w`$.

Take $`v=\lceil 256w^2(n+1)\rceil`$ independent draws of this kind. There exists a tuple for which $w$ times the empirical mean differs from $`Z_R`$ by at most $`1/8`$ for every mask. Indeed for each mask the two-sided failure probability is at most $`2\exp(-v/(128w^2))`$. One can get this bound directly by subtracting an independent copy of each indicator inside the exponential moment by Jensen's inequality. The differences are symmetric in $`[-1,1]`$, with exponential moments at most $`\exp(t^2/2)`$ by the hyperbolic cosine bound. Optimize the exponential tail in each direction and take the union bound over masks.

Each draw is described for this calculation by one of $`2^n`$ left-side traces or the dummy. Consequently there are at most $`(1+(2^n+1)^v)^{\lfloor 2k\rfloor}`$ possible sequences of approximants with padding. Its logarithm is polynomial in $w$. These descriptions are for counting only.

For each realized sequence of approximants choose one underlying sequence satisfying (10). With probability at least $`2^{-2k-1}`$ a draw is short and has true values at most $`1/2`$ on the chosen representative. On this event every other underlying sequence of that same profile has true values at most $`3/4`$. Thus for profile count $P$ it suffices by a union bound to take $`\lceil 2^{2k+1}(1+\ln P)\rceil`$ independent draws. Discard oversize draws and fix a successful library. This proves the assertion.

## Finding tests for a terminal class

Use the same $`\nu`$, $`r_i=k\nu(U_i)`$, $`b_i=k\mu_i`$, $`u=1/(64J)`$ and $`h=O(J)`$ as in (8). Set $`N=4096 k h`$, which lies in the stipulated range for sufficiently large $w$. For the given class and observer input, take $E$ to be a side of forced label $j$ with $`\nu(A_E)\le1/2`$. As before $`m(F,E)\le2k`$. Select the $`\lceil k/D\rceil`$ nonpublic suppliers from [estimate (5)](entropy.md#the-remaining-questions), and remove the questions of $E$ they admit.

Let $G$ be the current remainder and $`a=\nu(A_G)`$. While $`a\gt D^{-2}`$, we claim

```math
\sum_{i\in I(F,G)} w_i r_i e^{-N\mu_i}\le ka/8. \qquad (11)
```

To verify it use $`H(a)\le 2Ja`$ and $`H(a)\le3a\ln(1/a)`$ for the binary entropy in nats.

* The terms with $`r_i\lt u`$ contribute at most $`u\,m(F,G)\le 2u kH(a)\le ka/16`$.
* For $`u\le r_i\le D^2`$ use (7) and (8) together. Over these indices $`\sum w_i r_i/b_i\le 16h k H(a)/\ln(1/a)\le48hka`$. Since $`e^{-4096 h b_i}\le1/(4096 h b_i)`$, the contribution is at most $`48ka/4096`$.
* Every index still present was missed by the nonpublic suppliers. Estimate (5) therefore bounds the contribution with $`r_i\gt D^2`$ by $`2kD^2 e^{-D}\le ka/32`$ for sufficiently large $w$.

This proves (11). For each $`x\in A_G`$ define $`R_x=\{i\in I(F,G):x\in U_i\}`$. Outside $`A_G`$ these sets are empty within $F$. The left side of (11) divided by $k$ is precisely the average over $`x\sim\nu`$ of the left side of (10) for $`R_x`$. Hence there is a supplier in $`A_G`$ satisfying (10).

[Witness.lean](Witness.lean) verifies this finite averaging step and the coverage implication below, allowing suppliers of zero mass. Record that test and remove every question of $G$ admitted by the chosen supplier. The indices of $`R_x`$ disappear from the live union on the new remainder. They have weight at least one by covering one admitted question, so there are at most $`2k`$ iterations. Finally $`a\le D^{-2}`$ implies $`m(F,G)\le 2k H(a)=O(k/D)`$. Greedily add that many nonpublic suppliers to cover this last remainder.

## Decoding

Select a public list satisfying the recorded tests. It hits every question removed in the test loop. Otherwise all the rectangles covering that question at the chosen supplier would be missed by the list, giving missed weight at least one in the corresponding test.

Send $j$, the public index, and the actual separate labels on this list. If a listed supplier admits the reader question, use its label. For the nonpublic suppliers send the same [union certificates](unions.md#a-polynomial-list-before-taking-unions) as in [the earlier report](entropy.md#reporting-the-two-parts-together), dropping suppliers that admit no question of $E$. Every certificate contains its supplier's question set and misses the opposite side. If no listed supplier admits the question, use $j$ on the union of the certificates and $`1-j`$ elsewhere. Apply $`D_2`$ to the result. Equal decoder outputs on the two labels need no special case.

The public list costs $`O(k+\log w)`$ bits for the index and $`O(kh)`$ labels. The $`O(k/D)`$ certificates cost $`O(k)`$ bits. All fields have fixed padded lengths. The test sequence, the class name and every real-valued parameter remain out of the report.

The remaining factor $h$ comes from averaging the gains over scales in (7). The [pair obstruction](pairs.md) shows why simply imposing (8) and then demanding an arbitrary common reader of length $`O(k)`$ on all resulting partitions would be false.
