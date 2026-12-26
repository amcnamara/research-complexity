# Correcting the row marginals at polynomial cost

**Stability lemma.** Fix $`k\ge1`$. For some finite $`J=J(k)`$ and $`C=C(k)`$ the following holds for all sufficiently large $m$. Let $`\lambda`$ be a relabeling-invariant signed law of total mass one on tournaments on $m$ vertices. Put $`e=e_J(\lambda)`$ as in [the row lemma](blocks.md). There is a signed law $`\lambda'`$ of total mass one such that

```math
\|\lambda'-\lambda\|_1\le m^C e,\qquad e_{k+1}(\lambda')=0. \qquad (9)
```

The exponent is fixed before choosing the precision in (7). We need control of **all** comparison literals of either sign incident to the observed vertices. Bounding the number of specified comparisons would miss full stars.

Use $`q=k+1`$, $`K=2q`$, $`b_t=(2K+1)2^{K-t}`$ for $`1\le t\le K`$, and $`J=K+b_1`$. We first obtain consistent signed laws on transitive orders for $t$ marked labels. The exact compatibility mechanism comes from [the gap construction](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.md). Here the new requirement is proximity to **given** marginals. We bound costs in the ordinary gap variables throughout.

## Near identities from extra labels

Use a fixed list of $t$ distinct labels. On good row patterns they have an order, and all remaining labels are assigned to the $`t+1`$ gaps with sizes $`g_0,\ldots,g_t`$ summing to $`m-t`$. Define $`w_t(g)`$ as $`(m)_t`$ times the signed mass of the good event with that specified order and those gap sizes. Here $`(m)_t`$ denotes the falling factorial. By relabeling symmetry this number is independent of the named order. Within these data the gap allocations have equal signed weight. More precisely, assigning each permutation weight $`w_t(g)/m!`$ for its marked gaps reproduces the law on all good row patterns. The other patterns have total absolute mass at most $e$. Set

```math
P_t(z)=\sum_g w_t(g) z^g,\qquad P_0=z_0^m.
```

Take $`t-1`$ of the marks, an order and gaps for them, and one gap of size $h$. Let $`w_*`$ denote that weight at level $`t-1`$. Insert the last mark into the gap, with $a$ labels before it in the gap and $b$ after it, and write $`w(a,b)`$ for the weight at level $t$ with these new gaps. For $`0\le r\lt b_t`$ we have

```math
\left|\sum_{a+b=h-1} (b)_r w(a,b)
       - \frac{(h)_{r+1}}{r+1} w_* \right|
\le 2(m)_{t+r}e . \qquad (10)
```

To see this, name $r$ more labels distinct from all $t$. In the specified old gap require the inserted mark and the $r$ extras, with the mark beating all the extras. On good $t$-row observations the resulting signed mass is the first sum in (10) divided by $`(m)_{t+r}`$. Indeed, for each new gap vector the extras occupy the later subgap with fraction $`(b)_r/(m-t)_r`$ by symmetry.

Compute the same mass on good observations of **all** $`t+r`$ rows. In the old event, the $`r+1`$ specified labels occupy the gap with fraction $`(h)_{r+1}/(m-t+1)_{r+1}`$. With the extra goodness condition their order within it is transitive and symmetric, so the designated mark comes first with fraction $`1/(r+1)`$. For precision, first impose the location condition on the good old rows. Removing bad $`t+r`$ patterns from this event changes its mass by at most $e$. Symmetry among the $`r+1`$ labels still holds after removal. The first computation with good $t$ rows changes by at most $e$ on imposing the same larger goodness condition, as goodness projects down. These statements use linear sums of equal weights and remain valid if an event has signed mass zero. They give (10), including $`h=0`$.

## Correcting all gaps simultaneously

For $`1\le i\le t`$ let $`L_i=z_i-z_{i-1}`$ and define the divided difference

```math
B_i(Q)=\frac{Q(z\text{ omitting }z_{i-1})-Q(z\text{ omitting }z_i)}{L_i}.
```

A power of degree $h$ in the split variable becomes the sum of all $`z_{i-1}^a z_i^b`$ with $`a+b=h-1`$. Let $`T_i`$ be the Taylor projection obtained by expanding in $`L_i`$ with all $z$ variables except $`z_i`$ held fixed, truncating before degree $`b_t`$ and substituting $`L_i=z_i-z_{i-1}`$ back. Use $`|\cdot|_c`$ for the absolute sum of ordinary monomial coefficients. On polynomials of degree at most $m$,

```math
\|B_i\|_{c\to c}\le m,\qquad
\|T_i\|_{c\to c}\le \sum_{r=0}^{b_t-1} 2^r\binom mr . \qquad (11)
```

Indeed a retained power from $`z_i^b`$ gives $`\binom br z_{i-1}^{b-r}L_i^r`$. Thus (10) and $`\sum_{b=0}^{h-1}(b)_r=(h)_{r+1}/(r+1)`$ imply

```math
|T_i(P_t-B_i(P_{t-1}))|_c\le m^{O_K(1)} e .
```

There are at most $`(m+1)^{K+1}`$ possible old gap vectors. Each coefficient in the expansion before substituting $`L_i`$ back is a discrepancy from (10) divided by $`r!`$. Each substitution costs at most $`2^r`$. No dimension factor exponential in $m$ occurs.

Correct inductively starting at $`\widehat P_0=P_0`$. At level $t$ we want

```math
\widehat P_t\equiv B_i(\widehat P_{t-1})\pmod {L_i^{b_t}}
\quad(1\le i\le t). \qquad (12)
```

**Compatibility.** A simultaneous polynomial solution $U$ exists without any norm claim. In the common coordinates $`z_0,L_1,\ldots,L_t`$, each congruence prescribes coefficients low in one variable. Pairwise agreement on the overlaps suffices. For disjoint splits use (12) one level earlier on the other pair. The two main terms are commuting divided differences of $`\widehat P_{t-2}`$. The remaining errors retain the other pair's factor to power $`2b_t`$, since it is independent of the current split. For adjacent splits on three successive variables $`A,B,C`$, the main terms are the common second divided difference. For an input monomial of degree $h$ this gives all triples of nonnegative exponents summing to $`h-2`$, or zero for $`h\lt 2`$. In the error before the last division every term is divisible by a power $`2b_t`$ of one of $`B-A,C-B,C-A`$. The numerator has degree at least $`2b_t`$ in the two differences together, meaning that all monomials of smaller combined degree vanish. Division by one of the two differences leaves minimum combined degree at least $`2b_t-1`$. This lies in the ideal generated by the two powers of degree $`b_t`$. This is precisely the compatibility calculation in the gap construction. It needs only $`b_{t-1}=2b_t`$ for $`t\gt 1`$. The case $`t=1`$ is automatic. All operations preserve the desired homogeneous degrees.

**Stability.** Start at $`Q=P_t`$. For $`i=1,\ldots,t`$ **in this order**, set

```math
Q\ \longleftarrow\ Q+T_i\big(B_i(\widehat P_{t-1})-Q\big). \qquad (13)
```

The increment is $`T_i(U-Q)`$ since the kernel is the ideal of multiples of $`L_i^{b_t}`$. For $`j\lt i`$ any previously secured factor $`L_j^{b_t}`$ in $`U-Q`$ is independent of $`z_i`$ and factors out of $`T_i`$. Thus earlier congruences survive, and the current one becomes exact. Taking the last value as $`\widehat P_t`$ gives (12). By (11), the initial discrepancies, and the induction bound at $`t-1`$, each increment has norm at most $`m^{O_K(1)}e`$. Indeed split the argument of $`T_i`$ into the original discrepancy, the correction of the previous level inside $`B_i`$, and the increments already made at this level. There are only $`K(K+1)/2`$ steps in all. In particular

```math
|\widehat P_t-P_t|_c\le m^{O_K(1)}e .
```

Only the existence of $U$ was used. Replacing a given table by the low-power completion in **all** successive differences could have exponential coefficient cost.

## From corrected gaps to one signed measure

For $`|A|=t\le K`$ weight each permutation by $`\widehat w_t(g)/m!`$, using the coefficients of $`\widehat P_t`$ on the sorted positions of $A$. Orient earlier labels towards later ones, giving a signed measure $`\sigma_A`$ on transitive tournaments. Its marginal on the rows of $A$ differs from $`\lambda_A`$ by at most $`m^{O_K(1)}e`$ in absolute sum. The cost on good patterns is at most $`t!|\widehat P_t-P_t|_c/(m)_t`$, and the bad patterns cost at most $e$.

For clarity, the [review's agreement argument](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#what-is-consistent-across-marked-sets) applies to (12). Suppose $A$ and $`A'`$ both cover an edge set $F$, meaning that each edge meets each covering set. Every edge in $F$ is incident with a common mark or joins members of $`H=A\cup A'`$. Delete marks of $A$ outside the intersection one at a time. When deleting $v$, fix the ranks of the remaining marks, the allocation of the other labels to their gaps, and the order of members of $H$ within each gap. These data determine the comparisons in $F$. Within the gap $`[l,u]`$ of $v$, the multiplicity at position $x$ is a constant times $`\binom{x-l}{a}\binom{u-x}{b}`$ for the numbers $`a,b`$ of other ordered labels before and after it. This has degree at most $`2K\lt b_t`$. Equation (12) supplies the exact version of (10), hence agreement on such polynomial sums. This deletion therefore preserves each $F$-event. Both measures reduce to the law for the intersection. In particular all have mass one by taking the empty observation.

It remains to repair $`\lambda`$ as a **single global measure**. Merely listing consistent low-order views would leave its absolute mass uncontrolled.

Use the Walsh characters $`\chi_F`$ of the independent comparison bits, indexed by edge sets $F$. Scan the edges of $F$ in a fixed order by querying membership for each pair whose endpoints are still unmatched. Match on a positive answer. Stop and reject at $`q+1`$ matched edges. On completion let $A$ be the matched endpoints, at most $`2q=K`$ labels. These cover $F$ and all edge sets giving this same transcript. Every $F$ covered by $q$ labels is accepted. There are at most $`\sum_{i=0}^q \binom{\binom m2}i`$ accepting transcripts, since their positive replies determine them.

For each accepting transcript take the difference of the $A$-row marginals of $`\sigma_A`$ and $`\lambda`$. Lift it to a signed measure on tournaments by filling the other bits independently and uniformly. Keep only character moments whose index sets yield that transcript. This filtering has norm at most one on signed measures under the absolute sum norm. For a queried pair $f$, let $`S_f`$ flip that comparison. Apply $`(I-S_f)/2`$ for a positive reply and $`(I+S_f)/2`$ for a negative reply. Each is a contraction and the product selects precisely the desired characters. The path conditions consist only of these individual replies, including for the adaptive scan.

Add the filtered differences for all accepting transcripts to $`\lambda`$. Their total norm is at most $`m^{O_K(1)}e`$. Each character is affected by at most one transcript. For $F$ covered by at most $q$ vertices, the resulting moment is that of the corresponding $`\sigma_A`$, which agrees with every other adequate covering law by the preceding paragraph. In particular the empty moment remains one. For any $q$ rows every subset of the observed comparisons has these moments for the very same transitive measure. Inverse sign expansion gives exact agreement of the full marginal. No bad row pattern has any remaining signed mass. This proves (9).

A final consequence combines (9) with [the block induction (7)](blocks.md). For any fixed $`k\ge1,\eta\gt 0`$, on every sufficiently large $m$ there is a mass-one signed law $`\nu`$ of norm at most $`1+\eta`$, supported on winnerless tournaments, killing **every** triangle refinement covered by $k$ rows. Use (7) at $`j=J`$ with norm allowance $`\eta/2`$ and precision exponent greater than $`C+1`$. Before correction the law is winnerless. The corrected law has total absolute mass $`o(1)`$ on winner atoms by proximity. Delete them. We did not impose a rank cutoff on the corrected polynomials. The remaining signed mass is $`1+o(1)`$, so normalize it back to one. For each triangle refinement covered by $k$ rows, the removed terms split into disjoint intersections with winner stars. Each intersection is a bad observation covered by $`k+1`$ rows, so it has signed mass zero by (9). The same holds for the original refinement. This proves the consequence after normalization.
