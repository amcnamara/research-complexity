# A selected conjunction can reject every deletion even with new alternatives

**HOST · family · semantic counterexample to the exchange step.** There is a fixed polynomial list of ANDs of requirements, each requirement an OR of independently chosen conjunctions of raw OR clauses. On the whole cube at weight $p$, exactly one listed AND for that weight accepts. Given such a word $X$, its AND rejects **every** $Y$ satisfying

```math
X\not\subseteq Y,\qquad |Y\setminus X|\le D,\qquad
D=\left\lfloor\sqrt{L/\ell}\right\rfloor,\qquad
L=\log_2 n,\quad \ell=\log_2 L. \qquad (1)
```

The guard is the function of the selected AND. Recompute each requirement on $Y$ with **all** its alternatives. The guard still rejects. This strengthens [the fixed-choice example](switch.md), which forced only the original selections to fail. The construction is uniform over all weights and all seed images with one ambient polynomial bound. It uses neither probes nor signed raw inputs. It refutes a simultaneous-certificate principle whose condition is that the same selected conjunction accept again. It does not require the entire output to reject $Y$.

## Buckets

Use the [actual prime, fixed image predicate and gate accounting](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#same-target-and-accounting). In particular $`m=\Theta(L^2\ell^3)`$ names all the positions of the seed. Take an auxiliary prime $q$ strictly between $5D$ and $10D$ by Bertrand's bound at large lengths. The auxiliary field is used only to define sets of wires. The seed remains on the original field.

Assign distinct polynomials $`f_v`$ of degree at most five over the auxiliary field to the $m$ positions $v$. There is room since $`q^6=\Omega(L^3/\ell^3)=\omega(m)`$. For each fixed tuple of five nonconstant coefficients use all constant terms consecutively, ending the last batch early if necessary. Use the $`q^2`$ buckets

```math
U_{a,b}=\{v:f_v(a)=b\},\qquad a,b\in\mathbb F_q .
```

Each row $a$ partitions the positions. Every bucket has size at most $`\lceil m/q\rceil`$ since every full batch contributes exactly one. For a position $v$ and up to $D$ other positions $Z$, each equation $`f_v(a)=f_z(a)`$ excludes at most five evaluation points, so at most $`5D\lt q`$ are excluded altogether. At some $a$ the bucket through $v$ misses all of $Z$. This is the standard disjunct matrix construction. See [Kautz and Singleton, 1964](https://doi.org/10.1109/TIT.1964.1053689) and the [polynomial construction in Inan, Kairouz, Wootters and Özgür](https://arxiv.org/pdf/1808.01457#page=12). The root count here is worst case, with no probabilistic group testing premise.

## One disjunction per bucket

For every $`0\le p\le m`$ list all nonnegative integer arrays $b$ indexed by buckets with every entry at most its bucket size and every row sum equal to $p$. Write $`c_U(X)=|X\cap U|`$. A guard has the following form.

```math
A_b(Y)=\bigwedge_U [c_U(Y)\ge b_U]. \qquad (2)
```

Each bracket is **one requirement**. On $`e=|U|`$ variables, split into at most $`\lceil\sqrt e\rceil`$ blocks of size at most $`\lceil\sqrt e\rceil`$, using a constant for an empty bucket. OR over all quota vectors of total at least $`b_U`$ as in [the quota proof](switch.md#counting-within-the-allowed-layers). One alternative is the conjunction of the positive CNFs for its block quotas. In particular every bottom clause is an OR of raw bits, of positive certificate width one. It is valid in the mixed model with zero clip part.

As binary gates, even without sharing, this uses $`2^{O(\sqrt e\log(e+2))}`$ gates per nonempty requirement. Since $`e=O(L^{3/2}\ell^{7/2})`$, the exponent is $`O(L^{3/4}\ell^{11/4})=o(L)`$. All requirements for all thresholds in all buckets together cost $`n^{o(1)}`$. The total number of profile entries to be wired across the entire list is at most

```math
(m+1)q^2 (m+1)^{q^2}=2^{O(L)}
```

since $`q^2=O(L/\ell)`$ and $`\log_2(m+1)=O(\ell)`$. Thus we can buy **every** guard, with a polynomial number of listed alternative and raw functions, at a single fixed polynomial price. This estimate includes unrealized profiles. In each implemented conjunction the requirements can choose their alternatives entirely independently.

If $`|X|=p`$, row sums show that the only accepting profile on this list is $`b=c(X)`$. For (1) take any $`v\in X\setminus Y`$ and find a bucket through $v$ missing $`Z=Y\setminus X`$. Then

```math
c_U(Y)\le c_U(X)-1=b_U-1 .
```

Thus every alternative of that requirement fails. Any number of further deletions is harmless to this reasoning. In particular one cannot hope for a certificate on fewer than all the remaining image points that survives by allowing a bounded number of new ones in place of a missing point. Here $D$ tends to infinity while an input clip may have just one weight.

## Putting the failure on the actual comparisons

With $`T_p`$ denoting the whole weight threshold, one has on the whole cube

```math
T_p(X)=\bigvee_{b\text{ at }p} A_b(X). \qquad (3)
```

The forward implication takes the profile of any $p$-subset. The reverse implication sums just one row. One can also treat each $`A_b`$ as a separate diagnostic test without a final OR. The following applications use the polynomial OR over selected conjunctions.

1. For the slow proposed rank $`\lfloor |X|/\lceil L\rceil\rfloor`$ the actual even cut at each start $`p=i\lceil L\rceil`$ has the exact representation (3). At every tight word all accepting outer terms fail (1). This price is unconditional. No assumption on the odd comparisons enters.
2. Consider the whole seed table with $`r(X)=|X|`$. For $`0\le i\le m`$, its even answer is $`T_i`$ and its odd answer is the unmasked clip $`C_i`$ on the singleton weight $i$. Realize the odd answer by

```math
G_i(X)=\bigvee_{b\text{ at }i} (A_b(X)\land C_i(X)). \qquad (4)
```

The extra conjunct is an allowed requirement with one clip. Equality follows from $`C_i\le T_i`$ and (3). On **every** seed yes word $X$ at **its own rank**, the unique passing term in each of (3) and (4) fails on **all** exchanges (1), whatever the alternatives. This includes any remaining image outside a chosen background. In particular the conclusion holds simultaneously at all steps of the [moving image test](https://github.com/amcnamara/research-complexity/blob/0ea64814656fbc378e1ccecc730281f30c638f5c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/schedule.md#moving-through-true-words), even if the additions are chosen after seeing the image. On a one-position loss with at least two fresh gains both full answers are one again. The passing **outer** profile must change.

For (4) the price excluding supplied clips is polynomial. To pay for those as well, assume one polynomial bound in $n$ on the ordinary circuit size of $h$. At singleton weight $i$ simulate the ordinary DAG on both signs, replacing the negative input for $v$ by $`[|X\setminus\{v\}|\ge i]`$. These are the correct signs at weight $i$. Intersect the result with $`T_i`$ and include $`T_{i+1}`$ by OR. Positive counters and at most two gates per ordinary gate suffice, repeated polynomially many times. Alternatively use [ROOT's interval construction](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md). The same factorization applies at the starting weights for longer intervals.

The example of (4) has span $m$. Requiring all surviving conjuncts to keep their *names* can be defeated even on these exact comparisons. A new argument exploiting outer reselection, or choosing a more economical representation of the same answers, remains possible. In particular (4) does not furnish a narrower rank.

## A ceiling for guards protecting every present bit

The following limit applies even if the guards are arbitrary increasing predicates, and even when we demand protection only at seed yes words. Fix one valid witness $S$ of size $k$ (use the identity polynomial), take $p$ with $`k+u\le p\le m`$ and fix a positive integer $u$. Suppose at weight $p$ a menu of $N$ predicates has the property that at each seed yes word $X$ some predicate accepts $X$ and rejects every $Y$ missing just one position of $X$ with at most $u$ new positions. Then

```math
N\ge\binom{m-p+u}{u}. \qquad (5)
```

Take any $`(p-u)`$-set containing $S$ and all its $p$-element extensions. For two different extensions $`X,X'`$ choose $`v\in X\setminus X'`$. The union with $v$ removed contains $`X'`$ and is a forbidden exchange for $X$. By monotonicity the predicate protecting $X$ cannot accept $`X'`$. This proves (5). The argument uses all present positions, including optional ones. Protecting only some specially chosen witness positions is a different condition.

For a fixed interior proportion $`p/m`$ and $`N\le n^A`$, (5) forces $`u=O_A(L/\ell)`$. Indeed for $`u\le L`$ the logarithm is at least $`u\log_2((m-p+u)/u)=\Omega(u\ell)`$, and larger $u$ are already excluded at $`\lfloor L\rfloor`$. This rules out protection of this kind all the way to order $`L/\log_2\ell`$, let alone order $L$. There is a gap between (1) and (5) for these four-layer predicates.

## Verification

[Profiles.lean](Profiles.lean) verifies the loss in the separating bucket, rejection of the old profile and row tightness from total counts. Its axiom lists are `propext` and `Quot.sound`. Polynomial separation, the price, the seed instantiation and (5) are hand proofs.

Run `python3 -B profiles.py` here. [The control](profiles.py) uses degree-one labels on seven and eleven positions, with auxiliary field orders three and five and addition radii two and three. It checks 472 expanded count requirements, 366736 old-profile failures and 355024 successful changes of profile. The finite seed controls use all affine images of sizes four and five in those two prime domains. They check 76800 single and longer interval factorizations and 21 instances of the double count underlying (5). A separate example with two rows and two additions shows a loss hidden by one collision in each row when strict separation is omitted.
