# Where integer changes can be made

Use [the balanced collections of supports](supports.md) and put $`H=\lfloor .501w\rfloor`$. A *small fraction* in this argument means bounded in magnitude by $`w^{-\omega(1)}`$, uniformly in the indicated indices. Polynomial sums and polynomial losses preserve this convention. All probabilities used to pick the table will be eliminated by fixing one realization.

## 1. Scale at each tree weight

Let $`\mathcal C_s`$ be the internal minimum-by-inclusion words of $`G_1`$ of size $s$ that have $`G_0=0`$. Write $`m_s=|\mathcal C_s|`$. These numbers are the same for every designated term. Every internal pivotal word contains such a word, and the first nonempty family is at $`s_*=Kb-1`$ by transitivity of the seed. With $`k_0=\lfloor b/3\rfloor`$, put
```math
B_h^*=\max_{\substack{0\le s\le p\\[0pt] k=h-s\ge k_0}} m_s\binom Nk
\qquad(0\le h\le H). \qquad (6)
```
Use zero for an empty maximum. The dependence on $h$ is important. No smoothness of the seed minimum counts is assumed. The supply becomes positive at $`s_*+k_0`$. For an absolute $`c\gt0`$ and $`h\lt H`$,
```math
B_{h+1}^*\ge cw B_h^* . \qquad (7)
```
Keep the maximizing $s$ and increase $k$ by one, using $`N=\Theta(w^2)`$.

If $`k_0\le k\le H`$, a uniform $k$-subset of the free positions has a small chance of putting $`b-1`$ or more zeros in **any** seed block outside $P$. Indeed the union bound is at most $`r(mH/N)^{b-1}`$. Call this exceptional and all other sets safe. The same estimate with a polynomial loss holds after conditioning on either value of up to two specified positions whenever feasible. At a safe free set **no other term** can fire for any internal assignment, even after the replacements. Every different block support has an extra block and still requires at least $`b-1`$ actual zeros in it. This holds even for terms with changed decisions on their own pivotal internal words.

A useful counting observation is that if a collection of words on rank $h$ requires a pivotal internal word, then it can be counted from its contained $`\mathcal C_s`$ words. For $`k=h-s\ge k_0`$ the contribution with $l$ additional internal positions is at most
```math
m_s\binom pl\binom N{k-l}
\le B_h^*\binom pl(C/w)^l ,\qquad C\text{ absolute}. \qquad (8)
```
The sum of the factors on the right is bounded since $`p=\mathrm{polylog}(w)`$. If there must also be an extra nearly failing outside block as above, the total is at most a small fraction of $`B_h^*`$ by the same union bound for free size $`k-l`$. When $`k\lt k_0`$ the extra block is impossible.

Consequently the difference between the **change of the union** and the **sum of changes** of the terms costs at most a small fraction of $`B_h^*`$, for counts and every incidence on rank $h$. Indeed a discrepancy requires a changed term together with some other term active before or after the changes. Only polynomially many terms are changed. Even when many unchanged terms are active the absolute discrepancy is bounded by one plus the number of changed terms. This argument avoids summing over all the unchanged witnesses.

## 2. Opening ties

For each $h$ with positive supply use one maximizing $s$ in (6), so $`k=h-s`$. We will want two separate lists for unit additions and deletions and one for each directed exchange between the hub and each other bit, all on that rank. For **each list** take a new sequence of $N$ packets. Only the packets at thresholds $k$ and $`k+1`$ are varied. At free counts below $k$ or above $k$ their tests already agree. At count $k$ in both packets take a fair independent bit for each pair of support and free subset, using it as the test $f$ in (4). The test remains increasing. The expected sum of counts and incidences in the two packets is unchanged since roles are balanced identically in both. Use the original threshold tests in every other packet. The number of packets is $`O(HrN)`$, below the supply in the construction.

At all ranks through $H$ the sum of answers and each sum of incidences of this random table differ from their original sums by at most a small fraction of $`B_h^*`$, simultaneously with probability tending to one. Here $h$ can be **any** rank being measured. For each open term with tie at $k$, the errors in the number of selected free sets and their separate incidences compared with their expectations are at most $`\binom{N}{k}^{3/4}`$ with high probability, by variance at most $`\binom Nk`$ and a union bound. All such binomials are superpolynomial uniformly since $`k\ge k_0\to\infty`$. Each error is multiplied by at most the number of pivotal internal words at size $`h-k`$. Thus (8) with $`l=h-k-s`$ bounds the resulting error by a small fraction of $`B_h^*`$. On ranks where it is zero all errors vanish exactly. The union therefore has the same small errors relative to $U$ by section 1.

## 3. Ordered changes on individual words

For each list choose just one term in its first varied packet. Use [the choice in section 2](supports.md#2-enough-supports-with-balanced-labels) to keep the spare block, hub and required exchanged coordinate outside $P$. At a safe free set of size $k$ with current test one we may delete the answer on any subset of $`\mathcal C_s`$. These words are minimal internally, smaller free sets cannot use the threshold, and $`G_0`$ vanishes there. At a safe free set with current test zero we may include any subset of $`\mathcal C_s`$ **and its internal upward closure**. Larger free sets already use $`G_1`$. These operations respect both orders and affect no earlier rank. The term now need not use just a single test on the free set. Its values stay between $`G_0`$ and $`G_1`$.

For a unit addition take one eligible inclusion and for a unit deletion take one eligible deletion. For an exchange from $i$ to $j$ use two free sets differing by replacing $i$ by $j$, safe on both sides with current tests one and zero in that order. Delete at the first and add at the second on the **same** internal word. This changes exactly the two desired incidences at rank $h$ with no count change. Within one list the candidate free sets, or pairs of free sets, are disjoint as entries of the random table. Different lists use distinct supports and cannot interfere at safe sets. This includes operations for different target ranks.

## 4. Size and distribution of the lists

For a count list start with all $k$-sets of $F$. For a directed list start with all sets containing the source and omitting the destination, paired with their swaps. Before the safety test the respective sizes are
```math
W=\binom Nk,\qquad W=\binom{N-2}{k-1}.
```
Both are at least $`\binom Nk/(2N)`$ eventually. Keep the safe choices having the required random values. Order the kept choices so that, for **every prefix**, the incidence vector of its adding sides differs in $`\ell_1`$ norm from its length times the uniform mean before filtering by at most a small fraction of $W$. Use the deleting side for a deletion list. For an exchange, the uniform mean on the adding side includes the destination and excludes the source. The list can have length at least $`W/8`$.

Here is a simultaneous proof. Give each candidate an independent uniform priority in the unit interval. For priority up to any fixed cut the expectations of the retained count and individual incidences are those of the original family times the cut and either $`1/2`$ or $`1/4`$, with errors at most a small fraction of $W$ from safety. The variances are at most $W$ because the required table entries are disjoint within the list. Test a uniform grid of $`\lceil W^{1/8}\rceil`$ intervals, allowing $`W^{3/4}`$ fluctuation in each sum. Chebyshev and a union bound cost $`O(r W^{-3/8})`$ per list. Monotonicity in the cut bounds the intermediate errors by another $`O(W^{7/8})`$. These are small fractions even after summing over coordinates. Priorities have no ties almost surely. Intersect the good events for every list with those of section 2 and fix a successful realization once.

For each retained choice take all $`m_s`$ internal words before going to the next one. This gives at least $`B_h^*/(16N)`$ available units per list. A partial last choice is allowed. Its $`m_s`$ words are a small fraction of $`B_h^*`$. In using such a prefix we make the same changes at the other end of every included exchange. This proves the list guarantees needed for exact correction.
