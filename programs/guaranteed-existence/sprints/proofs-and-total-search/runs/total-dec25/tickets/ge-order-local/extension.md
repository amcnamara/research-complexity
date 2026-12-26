# A completion with both small peak and exact local orders

**Candidate construction.** Use the specific choice [(24)](../ge-order-completions/scope.md) at `e29d5c286607e916faf2558c36f03736d6a22e88`. Write $`h=b_1=2^{k-1}b_k`$, $`b_k\ge2`$, $m\ge2h-1$, and take $k\to\infty$. There is a single invariant signed completion of the prescribed moments through $k$ rows with the following properties. After deleting sources and placing the $m$ leaders over a uniform transitive tail on $n-m$ labels,

* every marginal on at most $h$ labels is the uniform transitive law,
* all source refinements vanish, the mass is one, and for $n\ge10m$ the peak over **all degrees** of triangle refinements satisfies
```math
\Delta\le m^2\,2^{O(k\log k)}(10m/n)^k .
\qquad (16)
```

At $`m=2^{k+1}-1`$ with $k+1$ nearest $`(\log_2 n)/2`$, this gives $`\Delta\le 2^{-L^2/4+O(L\log L)}`$ with $`L=\log_2 n`$. Together with [the obstruction (9)](placement.md) at `ab07223ea8dbb23c42bf2ae28c8be4334915f5e5`, this determines the leading exponent even among completions required to preserve every local order through $(m+1)/2$ labels.

## The measure before correcting sources

Use the character basis on comparisons. Each $`\chi_{ij}`$ is $+1$ if $i$ beats $j$ and $-1$ otherwise. Take products $`\chi_E`$ over distinct pairs in any fixed orientations. Write $\tau(E)$ for minimum vertex cover size. Let $O$ be the uniform transitive probability measure, and $`\lambda_A`$ the marked law of (24) with marked set $A$ in the block $V$. Use
```math
\mu=O+H,\qquad
H(\chi_E)=
\begin{cases}
(\lambda_A-O)(\chi_E),&\tau(E)\le k,\ A\text{ a cover of size at most }k,\\[0pt]
0,&\tau(E)\gt k .
\end{cases}
\qquad (17)
```
This is well defined by [the common observations and uniform entries](lines.md#rank-data) at `c9788c3eb12cb8a8119d4197a4dbdc616498b963`. In particular $H$ vanishes on **every** character on at most $h$ labels. The use of $O$ on all uncovered characters permits a direct estimate on unrestricted subcubes.

For a subcube $W$ write $s(W)$ for the number of labels having an outgoing requirement. We will use
```math
|\mu(W)|\le 2^{O(k\log k)}2^{s(W)}.
\qquad (18)
```
Here are the two tools and the proof, including the features needed for correcting the sources.

1. For a fixed order of $i\le k$ marked labels, each remaining label may supply a factor depending on its gap. For a profile $`u=(u_0,\ldots,u_i)`$ let $`N(u)=|u_0|+\sum_{j=1}^i |u_j-u_{j-1}|`$. The contribution of that marked order under $`\lambda_A-O`$ is bounded by $`2^{i+1}\prod N(u)`$, allowing factors of modulus at most one between marks. Expand profiles into initial and successive steps as in [the normalized profile estimate (2)–(3)](../../reports/2026-12-26-053558-truncated-mass.md#normalized-coefficients) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`. For every assignment of steps the coefficient is the corresponding normalized $`d_i`$ from [the rank data](lines.md#rank-data). For (24) the free entries have absolute value at most one, by the ordinary slot interpretation. The prescribed entries have absolute value at most $`2^i`$ by the two-merge recurrence. The same bounds hold under $O$.
2. Use [the exposure rule](../ge-order-peak/exact.md#the-exposure-rule) at `23815365fee47d73d610e1388f72c4366eb44aac`. For a set of positive pairs this rule decides $\tau\le k$ by querying individual pairs. On acceptance there is a known cover of at most $k$ vertices for all positives and all unread pairs. On either outcome at most $4k$ labels occur in queried positive pairs. For the rejection bound stop a greedy matching as soon as it has $k+1$ edges. Otherwise the initial endpoint set has at most $2k$ labels and each subsequently collected label is matched into it. The final exchange in that proof produces the required cover. Deterministic input bits are allowed, by answering their queries as fixed. Each transcript leaves the unqueried random bits independent when the input bits were independent.

Expand the literals of $W$ as independent fair choices between one and the corresponding sign character in its required orientation. This means taking the **expectation** of the product. On a rejected transcript $H$ contributes zero. On acceptance use a single known marking $A$ for all remaining terms and sum unread choices back to literals. Queried positives are sign factors affecting at most $4k$ labels. Their unmarked labels cost at most $2(k+1)$ each in the profile norm. For every other unmarked label the profile is an interval of allowed gaps, of norm at most one unless it must beat some marked label, and at most two in that case. Sum over at most $k!$ orders and average the transcripts. This proves (18).

## Correcting sources

For $v\in V$ put $`V'=V\setminus\{v\}`$, $`X_J=\prod_{j\in J}\chi_{vj}`$ for $J\subseteq V'$, and let $`S_v`$ be the indicator that $v$ beats all of $V'$. For graphs $F$ on $V'$ define $`\eta_v`$ by
```math
\eta_v(\chi_F X_{V'})=-2^{m-1}\mu(\chi_F S_v)\space
\quad(\tau(F)\ge k,\ F\text{ has no universal vertex on }V').
\qquad (19)
```
Set every other character value to zero. Put $`\mu'=\mu+\sum_v\eta_v`$. This is the additive form of [the source correction (22)–(23)](../ge-order-completions/components.md#second-step--correct-source-intersections) at `632da74351e7925f2a7b8ea1c9bd2f199977b019`.

Indeed the changed graphs have exactly one universal vertex, $v$, and any cover of size at most $k$ would have to include $v$, leaving too few labels for $F$. The products $`\chi_F X_J`$ for proper subsets $J$ in the expansion of $`\chi_F S_v`$ have no universal vertex when $F$ has none. Thus (19) cancels each indicated intersection exactly. For $\tau(F)\lt k$ it was already zero by marking a cover and $v$. No correction changes a character on at most $h$ labels since all changed graphs are spanning.

Delete sources to obtain $\nu$. For any character on at most $h$ incident labels, its intersection with $`S_v`$ reduces to a sign times $`\chi_F S_v`$ for a graph on $V'$ with at least one isolated vertex, since $h\le m-2$. Hence there is no universal vertex there and the intersection vanishes under $\mu'$. The stars are disjoint, so $\nu$ retains the full uniform marginal on the indicated labels. The construction commutes with relabeling. Under placement every induced tournament on at most $h$ labels is transitive in its signed marginal and uniform by symmetry. In particular this is equality of signed marginals on all events.

## Paying for a full row

We claim that uniformly in $v$ and $W$,
```math
|\eta_v(W)|\le 2\,2^{s(W)}
\quad\text{for all sufficiently large }k .
\qquad (20)
```
There is no cost unless $W$ fixes **every** comparison incident to $v$. Otherwise every character in the expansion misses a required edge of (19). In the full case the probability of selecting the whole row in the character expansion is $`2^{1-m}`$, cancelling the multiplier in (19). Up to one sign, the result is now the mean of $`\mu(\chi_F S_v)`$ over a fair random subset $F$ of the remaining specified pairs, with the indicator of the two graph conditions in (19). Use the orientations required by $W$. The contribution from $O$ is bounded by one.

For $H$ expand $`S_v=2^{1-m}\sum_{J\subseteq V'}X_J`$. In a nonzero summand $F$ must have cover number at least $k$ and the graph of $`\chi_F X_J`$ at most $k$. Consequently $\tau(F)=k$ and any cover of the larger graph of size at most $k$ must omit $v$ and contain $J$. Thus $`|J|\le k`$.

Use inclusion-exclusion for the absence of a universal vertex of $F$. For $R\subseteq V'$ of size $a$ force every vertex of $R$ to be universal in $F$. This requires
```math
d_a=a(m-1)-a(a+1)/2
```
distinct positive pairs, hence costs $`2^{-d_a}`$ or is impossible. Every such vertex must lie in the cover, so $a\le k$. Conditional on these forced pairs all remaining inclusion coins stay independent.

For fixed $R,J$ perform two scans of the same coins, one testing cover at most $k$ on the graph of $`\chi_F X_J`$, the other testing cover at most $k-1$ on $F$. Keep only acceptance in the first and rejection in the second. Each scan uses its own deterministic rule, sharing the answers. On a joint transcript still in play, use the first cover for the marked difference. It includes $R$, omits $v$ and covers every remaining unread pair. Sum the unread fair choices back into literals. Account separately for all deterministic positives, including those that the scans have not queried.

* The labels in queried positive pairs together with $v$ and $J$ number at most $8k+k+1$. Each unmarked one costs at most $2(k+1)$.
* At any other unmarked label the only extra factors are the forced signs to $R$. As its gap increases these signs together can flip at most $a$ times. Multiplying by its interval of permitted gaps therefore costs at most $2a+1$ in profile norm if the interval extends to the last gap or is empty. Otherwise that label must beat some marked label by a literal of $W$, so we may use $2a+2\le 2(2a+1)$ and charge one factor of two to $s(W)$.

After summing marked orders this costs at most $`2^{O(k\log k)}2^{s(W)}(2a+1)^m`$ per transcript. Averaging the transcripts incurs no extra factor. Together with the source expansion and forced pairs the exponential part is
```math
2^{1-m-d_a}(2a+1)^m=2^{1+a+a(a+1)/2}\left(\frac{2a+1}{2^{a+1}}\right)^m\le 2^{O(k^2)}(3/4)^m .
\qquad (21)
```
The ratio is $1/2$ at zero, $3/4$ at one and decreasing thereafter. There are at most $`(k+1)^2 m^{2k}`$ choices of $R,J$. Since $`m\ge2^{k+1}-1`$, the entire $H$ contribution is $`o(1)2^{s(W)}`$. This proves (20). Both the suppression from the source expansion and the restriction on $J$ enter this estimate.

## Placing the corrected measure

By (18), (20) and subtraction of the $m$ disjoint source intersections, each adding at most one outgoing label,
```math
|\nu(W)|\le m^2\,2^{O(k\log k)}\,2^{s(W)} .
\qquad (22)
```
A triangle refinement of cover number at most $k-1$ has value zero by the transitive covered laws retained after deletion.

For completeness take a maximal matching of size $q$ in an arbitrary triangle column on $n$ labels. Its endpoints $P$ cover every fixed comparison. Let $A$ be the intersection of $P$ with the block, $`u=|A|`$. A surviving triangle must be internal, so a nonzero response needs $u\ge k$. Let $j$ count the labels outside $P$ required to beat some member of $A$. They must enter the block and the internal outgoing count is at most $u+j$. For fixed $A$ the placement probability is bounded by $`p^{u+j}`$ with $p=m/n$. The transitive tail needs at least $q-u$ disjoint prescribed pairs and costs at most $`2^{u-q}`$. Apply (22), bound $`(2p)^j`$ by one and sum over $A$. After dividing out $`m^2 2^{O(k\log k)}`$ the result is at most
```math
2^{-q}\sum_{u\ge k}\binom{2q}{u}(4p)^u
\le (10p)^k(49/50)^q .
```
This is the [placement moment bound (5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) with threshold $k$. Multiply terms by $`(10p)^{k-u}\ge1`$ to obtain the last inequality. This proves (16). The bound is on the peak of the same witness that has the local marginals, with no restriction on the number of additional literals.
