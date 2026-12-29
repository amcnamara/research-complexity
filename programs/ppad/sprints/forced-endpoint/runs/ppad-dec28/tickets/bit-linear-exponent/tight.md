# A shorter alternative for the centers

This is a second proof of the center reduction. The original [composition argument](centers.md#composing-the-witnesses) was developed before this comparison. After reading [Sheshadri, v2, Lemma 14, p. 24](https://arxiv.org/pdf/2608.07611v2#page=24), I used its maximal subfamily and tight sets. The stated layer count there corresponds to the empty prescribed set below. For the incidence estimates we need the count in **every link**. Here is the direct deduction.

At each size $r$ separately take a maximal subfamily $`\mathcal A`$ of the original prohibitions of that size satisfying

```math
d(B)=\#\{e\in\mathcal A:B\subseteq e\}\le\kappa^{r-|B|}\qquad (|B|\le r),\qquad \kappa=m z^A.
```

Use every tight set $C$ attaining equality as a new prohibition. Each original prohibition contains one, since a chosen member is tight itself and an unchosen one cannot be added. Here the capacities are integral. For a tight proper subset take a uniform member of $`\mathcal A`$ above it and remove $C$. The resulting nonempty residuals have spread bound $`\kappa^{-j}`$ for any $j$ prescribed literals by the capacity at their union with $C$.

Fix $B$ of size $b$ and $`b\le j\le r`$. Let $T$ consist of the tight sets of size $j$ containing $B$. Count pairs $`(C,e)`$ with $`C\in T,\ e\in\mathcal A,\ C\subseteq e`$. Each selected extension above $B$ has at most $`\binom{r-b}{j-b}`$ such choices of $C$, selecting only its extra literals outside $B$. Thus

```math
|T|\kappa^{r-j}
\le d(B)\binom{r-b}{j-b}
\le\kappa^{r-b}\binom{r-b}{j-b}.
```

[Tight.lean](Tight.lean) proves the restricted incidence count given the indicated capacities and equalities. [tight.py](tight.py) checks all 32,768 families of nonempty patterns on four literals at capacity base two, including 23,488 with a tight empty center.

Summing over the boundedly many original sizes gives (1) of [the center proof](centers.md) with a constant depending only on $h$. This changes only constants in the weighted moments. Delete supersets and duplicates after taking the union. Any retained center which was itself original is already missed by an original avoider. For any other retained center one of the indicated nonempty residual laws suffices.

This transfer uses the counting portion of Lemma 14. Its error guarantee concerns unbiased boundedly independent bits. Distinct names at one slot in our list give mutually exclusive indicators, and a record can constrain multiple slots. [Placement](placement.md) and [whole-record moments](moments.md#record-estimate) are still needed for the error charge.
