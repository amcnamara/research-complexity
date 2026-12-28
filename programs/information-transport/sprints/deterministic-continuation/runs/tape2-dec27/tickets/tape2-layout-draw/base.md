# A short draw on one profile

**Base answer.** For each original seed there is a list of $`2^H`$ distinct true negatives. A uniform draw from that list uses exactly $H$ independent fair bits. For each included machine $i$ and each rule with one designated point per comparison input, fewer than $4096i$ members can fail the single-copy test of [the finite cover](tables.md). This holds even if the rule knows the seed, list and distribution. In particular

```math
\Pr[\text{eligible and fewer than }ZQ/(2^{24}i)\text{ remaining moves}\mid\text{seed}]
\le 4096i\,2^{-H}\le 2^{-H/2}
```

for large $n$. Eligibility concerns the entire named weight profile, with no pins or other labels. It allows arbitrary prior preparation and one position-dependent code pair per cell. The probability is for a given rule, with a bound uniform in that choice. One cannot choose the rule after observing the extra draw. The same list works for $a$ copies as in [the cover](tables.md#finite-cover) with $4096ia$ replacing $4096i$, including its heavy-edge conclusion.

## Inherited pool

Use binary logs, fixed rational $`0\lt\mu\lt1/8`$, $N=2^n$, $B=N/2$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lceil\log S\rceil`$, $Z=SL$. Put

```math
Q=2^{\lfloor(\log Z)/2\rfloor-8},\quad t=\lfloor Q/\sqrt n\rfloor,\quad
H=Q\lfloor Q/t\rfloor .
```

Thus $`H=\Theta_\mu(Q\sqrt n)=o(Z)`$. Keep the exact [field planting](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#marginal-and-protected-work) on the original $`Q^2`$ fair bits. Fix the enumeration there for both gate conventions. For each length apply [the simultaneous exclusions](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/law.md#remove-words-by-absolute-counts) with fixed $`\varepsilon=1/8`$. On each seed take the whole surviving set $G$ before the final lexicographic choice. The parameters include one support $U$ of $M$ positions with

```math
32Z\le M\le33Z,\qquad \log |G|\ge M-Z/512-1 .
```

The fallback uses the whole initial $M$-position cube before exclusions. Every member gives a NO for both constant conventions within $33Z$ suffix changes. Keep the planted YES and **every** seed. Off one event of original seed mass $`2^{-\Omega_\mu(H)}`$, both actual executions for every draw cost $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ work moves from the common zero-half cut for each fixed machine eventually. This is precisely the earlier [simultaneous mixture](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#simultaneous-mixture) conclusion. All the earlier pointwise exclusions on $G$ remain true as well. The new law uses their full set, with no claim for an old tie break.

## Keep the draw out of the names

Take a largest class in $G$ with all row weights on $U$ fixed. This costs at most $`(M/Q)\log(Q+1)=o(Z)`$ bits of log size. There remain at least $`2^{M-Z/256}`$ members. The nonzero row names, weights and their increasing order are identical on every draw. Every comparison slice consists of **all** arrangements on those rows, including arrangements outside the surviving set. Adding fixed zero rows or permuting names does not change that domain.

There is just one chosen point per comparison word. An interpretation using any admissible naming of this same profile may be chosen for each target, even in hindsight. Constant zero rows from elsewhere can be treated as exterior. If the rule instead receives a separately variable name list as an extra index, and designates different points of the same input for those aliases, that supplies multiple cut choices. This distinction matters even when renaming has zero storage cost on the machine.

## Sampling a transversal

Here is a finite sampling step allowing a different population in each column. Use $K$ disjoint columns of size $m$ and choose one element independently and uniformly in each. For test $j$ suppose each column has at most $`b_j`$ elements in the test. The chance of at least $`r_j`$ hits is at most

```math
\binom K{r_j}(b_j/m)^{r_j}.
```

Indeed prescribe the $`r_j`$ columns, allow all choices elsewhere, then sum. If these bounds sum to less than one there exists a single transversal with fewer than the respective hit counts for all tests. A sum over the finite descriptions suffices even when the tests are used by a much larger collection of rules. [Sampling.lean](Sampling.lean) proves the simultaneous counting statement with integer cardinalities, including variable thresholds.

Set $K=2^H$. Divide the large class into $K$ disjoint parts of equal size, dropping the remainder. Use these parts as columns, so $`m\ge 2^{M-Z/128}`$ eventually. For each included $i$ and each cap $a$ use every table in [the finite cover](tables.md) as one test. The hit probability per column is at most $`2^{-Z/8+Z/128}\lt 2^{-Z/10}`$. With $`r_{i,a}=4096ia`$ the sum for this machine and cap is bounded by

```math
2^{132iaZ}\,(2^{H-Z/10})^{4096ia}\le 2^{-100iaZ}
```

eventually. Only $`2^{O(n)}`$ index and cap pairs occur. Fix the first successful transversal in a common order for each seed. None of the randomness proving existence is consumed in use. The only extra random bits choose a column, so the resulting failure probability is bounded by $`4096ia/K`$. In fact the same argument permits any $d=o(Z)$ draw bits, replacing $H$ by $d$ in the sample size and numerator exponent calculation.

Thus for fixed $i,a$ one can prescribe an exponent $`\delta H`$ and pay $`\lceil\delta H\rceil+O_{i,a}(1)`$ bits for that error, or allow a growing additive margin for all fixed machines. The [single-target comparison](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md#the-boundary-for-arbitrary-late-conventions) can choose the most likely negative separately in each profile, given this seed. It attains at least the sum over profiles of the largest atom in each, measured before conditioning on that profile, hence at least $`2^{-d}`$ for a $d$-bit draw. This applies on the stated recoverable chunk family. Concentrating the law on one profile avoids a loss from the number of profiles in that test.

This is an existence construction with a nonuniform distribution and no side information passed to the machine. It settles the requested base regime. The calculation below the movement cap does not assume that the actual suffix read was cheap.
