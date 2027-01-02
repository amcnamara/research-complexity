# Unknown supported backgrounds at every scale

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Take the equal average $B$ of the two independently relabeled clean layers of [the paired result](paired.md) at `0a084f708113aa8f371eb5cfcfaa7ab7f0241dab`. One polynomial list works with any fixed number of additional background laws of fixed positive singleton floor, even on different unknown supports. The relative weights can be arbitrary and may depend on the whole input.

## Claim

Use normalized pairs in this proof. The input circuit gets only the [signed fields](../../../../MODEL.md#the-registered-test), with mask size $R$, $`k=3R`$, field width $w$, and $C$ copies per layer as [specified earlier](../cc-moment-joint/copies.md#statement) at `59572f258be4fdfc9a2a6337fa31eb1ea00a1992`. It is enough that **one** realizing law is

```math
        \mu B+\sum_{i=1}^{p}\lambda_i W_i,\qquad
        \mu,\lambda_i\ge0,\qquad\mu+\sum_i\lambda_i=1,                  \qquad (1)
```

where every positive singleton in each probability law $`W_i`$ is at least $`1/b`$. These laws may have zero probabilities outside their individual supports. The circuit knows just upper bounds $`p,b\ge1`$, taken integral. There is no exposure of $B$, its padding, supports, scale or unrounded entries. Include zero separately. The [lift with exceptions](cover.md) covers (1) at polynomial cost for fixed $`p,b`$ and quasipolynomial cost if both are polylogarithmic. In particular it covers the entire two-layer family with any one full-support dense background of arbitrary weight. The claim includes overlap between all the components.

Three properties of $B$ will be used. Each of its two paddings is deterministic in its layer. Outside both paddings, each singleton is at most $`1/C`$ and is a multiple of $`1/(32C)`$. On the valid single and paired reports of the earlier proof, each positive weighted singleton **before dividing by the local size** is at least $`1/(512C)`$ and the normalized floor is $`1/512`$.

## List produced on the observed input

In [the notation of the lift](cover.md#a-lift-with-exceptions-and-intervals) use

```math
 \begin{aligned}
    A&=2b^2(1025p+2),\qquad T=A(2A+1),\qquad d_0=2b(p+2),\\[0pt]
    q&=33(p+1),\qquad t=\max(1536,3p^2b^2),\qquad
    L=d_0(T-1)+q(t-1).
 \end{aligned}
```

Generate every union $E$ of at most $`d_0`$ observed neighborhoods $`D_v`$. For each choice make the following proposals on the labels outside $E$.

1. No active labels there.
2. For each single row $`z_{vx}`$ and each paired score $`z_{vx}+z_{jx}-h_x`$ in [the paired list](paired.md#the-list), take every prefix in decreasing score order as one active set. Use a fixed order for ties.
3. Sort the exterior by increasing **observed** singleton, breaking ties by position. Propose every partition into at most $q$ consecutive intervals as the slot's sets. Include the empty case.

All total and slot tests of the lift are imposed at once. Prefixes and intervals can be formed by ranking using pair comparisons. Passing through a threshold in the proof below therefore uses no unpriced input parameter.

## Covering large contributions with few neighborhoods

Assume first $`\mu\gt0`$. Call a background large if $`\lambda_i\ge\mu/(1024pC)`$. The others together have mass less than $`\mu/(1024C)`$. Include the two padding sets as regions with strengths $`\mu/2`$, and each large positive background support as a region with strength $`\lambda_i`$. Assign each label in their union to a region of maximum strength among its memberships. Write $u$ for the strength where it is assigned. Then

```math
                        h_x\le (1025p+2)u .                             \qquad (2)
```

Indeed each padding contribution is at most $u$, each background contribution is at most $u$ including smaller backgrounds, and the remaining clean local contribution is at most $`\mu/C\le1024p u`$. For a label assigned solely by padding the last bound follows from $`u=\mu/2`$.

Within one assigned class use probability conditional on the region, with the deterministic padding indicators in a padding class and the true background law otherwise. All its singletons are at least $`1/b`$. Greedily choose a maximal family of labels with pair probabilities less than $`1/(2b^2)`$ between them. Its size $n$ is at most $`2b`$. Indeed its mean count $H$ satisfies $`H\ge n/b`$, and the second moment bounds give

```math
            H^2\le H+2Z\le H+n^2/(2b^2)\le H+H^2/2 .
```

Every assigned label meets a chosen one, possibly itself, with conditional pair probability at least $`1/(2b^2)`$. In total units that pair has weight at least $`u/(2b^2)`$. By (2) it belongs to the selected label's $`D_v`$. Thus some generated $E$ contains the two entire paddings and **every** large support. Overshooting by arbitrary labels does no harm. The generator does not use the greedy choices or know the regions.

If $`\mu=0`$ use the same argument on all positive backgrounds with no padding regions. The local contribution is then zero. The empty-exterior proposal for the chosen $E$ takes the entire mass. This case requires no positive lower bound on the relative sizes of the different regions.

## Exterior supports for the two layers

For $`\mu\gt0`$, put the large backgrounds together in the first slot. Consider the single and paired reports valid for $B$ in the earlier proof. At an exterior label $x$ the observed report score differs from $`\mu`$ times its clean score by less than $`\mu/(1024C)`$ in absolute value. The large components contribute zero at that label, even when the row names lie in their supports. On any mask the two-row factor $`X_v+X_j-1`$ has absolute value at most one. It need not be nonnegative on a background.

Each positive scaled clean score is at least $`2\mu/(1024C)`$. Thus the active exterior set is exactly the strict upper level set at $`\mu/(1024C)`$ in the observed score. This is one of the proposed prefixes. Use the actual split of $`\mu B`$ from [the paired proof](paired.md#why-the-two-rows-suffice), including its unknown pairs. Its positive exterior singleton floor within each slot is at least $`1/512`$. The exceptional coordinates are free of support restrictions. Since $`t\ge3\cdot512`$, the sufficient condition in [the general test](cover.md#a-lift-with-exceptions-and-intervals) applies.

## All smaller backgrounds in one slot

Write $`s_x`$ for the singleton of the combined small background mass at $x$, in units of (1). On the exterior $`h_x=\mu h^B_x+s_x`$ where $`0\le s_x\lt\mu/(1024C)`$. There are at most 33 clean levels on the exterior and any two distinct ones differ by at least $`1/(32C)`$. Thus increasing observed order places the clean levels consecutively, and within one level orders the $`s_x`$ themselves. No separation between the two clean contributions is used, or between any two background weights.

At each level take one interval for the zeros. Among the remaining labels start at the least positive $`s_x=l`$ and take the maximal consecutive interval with $`s_x\le pb\,l`$. Repeat. At most $p$ positive intervals are needed. For each first label choose a touching small component of largest weight $`\lambda_i`$. Then

```math
                      \lambda_i/b\le s_x\le p\lambda_i .
```

Two first labels choosing the same component would have ratio at most $`pb`$, contradicting the strict start of the next interval. Hence this is one of the proposed interval lists.

For a $t$-set $X$ within a positive interval let $`M_X`$ be the sum of the weights of all small components touching $X$. Each touching component has weight at most $`b\max_{x\in X}s_x`$. Consequently

```math
            M_X\le p^2b^2 l,\qquad
            \sum_{x\in X}s_x\ge t l\ge3M_X .
```

The zero intervals have zero touching mass. The sufficient condition therefore applies to the entire small remainder as a single slot. This proves coverage with the same pair sum for all words. In particular a dense background does not have to be distinguished from clean entries of the same magnitude.

## Price and checks

With at most $`(k+1)^{d_0}`$ choices of exception seeds there are at most

```math
              P\le (k+1)^{d_0}\big(1+(k+1)^3+(k+1)^q\big)
```

slots, using padding of lists and repeated endpoints for empty intervals. For $k$ labels the number of single and paired scores is $`k+\binom k2\le(k+1)^2`$. Evaluate all membership bits by direct scans and pairwise comparisons in at most $`O(P(k+p+b+1)^6(w+\log(kA+2))^2)`$ gates, including copying the membership choices and ranking. Clearing common denominators uses exact integers. With [the inequality count](cover.md#generating-the-tests) and its generation rules, these are the claimed polynomial or quasipolynomial prices. All constants can be large. This is a linear lift for Boolean corners, with the signed and free-case guarantees of that proof. It assumes no procedure for deciding membership of the moment system.

Run `python3 -B dense.py` here. [The check](dense.py) tests witness inclusion in 250 small mixtures, both independently relabeled and highly aligned, with three backgrounds ranging from zero through both sides of the scale cutoff to much larger than the clean weights. It exercises up to 12 seeds, 26 exterior labels and seven intervals. It separately checks 39 small conditional deletion tests. These controls test the order and threshold arithmetic. They do not instantiate the large asymptotic lift. The five [Lean checks](Cover.lean) linked from [the coverage criterion](cover.md#verification) cover the moment, packing, deletion and signed threshold steps. The mixture argument and asymptotic price are hand proofs. This result uses the earlier paired law and the observed comparisons above. Priority and independent verification remain open.
