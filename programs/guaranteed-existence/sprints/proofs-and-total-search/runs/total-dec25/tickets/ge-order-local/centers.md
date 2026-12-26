# One comparison can remove the line-sum hypothesis

Here is a second ceiling proof. It needs a different hypothesis on the free entries from [the sums along each line (1)](lines.md) at `c9788c3eb12cb8a8119d4197a4dbdc616498b963`. This distinction matters even for uniformly bounded nonnegative multipliers, as the example at the end shows.

## Hypotheses and claim

Use the same [rank construction](lines.md#rank-data), parameters $k\to\infty$, $`b_i=2^{k-i}b_k`$, $`b_k\ge2`$, $`h=b_1`$, $2h-1\le m\le n$, and post-deletion placement. Require the prescribed splits on all levels through $k$, and the initial support $`\alpha_0\ge b_i-1`$. The remaining entries can change subject to the following conditions. Write $t=k-2$, $s=t+1$, $`b=b_s`$, $B=b+1$.

* Through level $t$ the absolute normalized entries $`|d_i|`$ are bounded by $`M=m^{C_0}\exp(C_0 k\ln k)`$ for a fixed $`C_0\ge1`$. This holds, for example, when all free entries have absolute normalized value at most one, by the split recurrence.
* At level $s$ on free sizes (all at least $B$), mark two centers $v,u$ of groups of sizes $a,g$. For disjoint stars $U$ on all $s$ groups require only the following pair relation, with $\nu$ the source-deleted law,
```math
(a+g)\nu(U\,1_{\{v\to u\}})=a\,\nu(U).
\qquad (23)
```
It suffices that one of the other groups have size $B$ for the relation to be required. One sufficient prescription on free tuples is $`d_s(\mathbf a)=d_s^{\rm ord}(\mathbf a)H(\mathbf a)`$ for **any symmetric multiplier** $H$, subject to the initial support. The multiplier can have either sign, vary with the whole tuple, and be arbitrarily large. Indeed in the ordinary order given all these wins, the first of the $a+g$ labels belongs to the group of $v$ with probability $a/(a+g)$. Summing the order coefficients with the same multiplier gives (23).

No agreement with ordinary order above the prescribed splits is necessary for the argument. To retain the local condition of [the original modification (24)](../ge-order-completions/scope.md) set all free entries through total $h$ to the ordinary ones. Uncovered comparison moments are completely arbitrary, and no bound on the last level $k$ is needed. For $`L=\log_2 n`$, $`z=\log_2(n/m)`$, the resulting peak on triangle refinements satisfies
```math
-\log_2\Delta\le (t+B)z+O_{C_0}(kb+k\log k+L).
\qquad (24)
```
The witness column can again be taken of degree at most $n$. Thus $`b_k=o(k)`$ suffices for a quarter ceiling also in this family. At $`b_k=2`$ the error from $kz$ is $`O_{C_0}(L\log L)`$. This result does not use the matching construction.

## What one additional edge measures

Take $t$ disjoint stars including those centered at $v,u$, and let $\mathbf c$ be the remaining $t-2$ sizes. Reserve a separate final set $S$ of exactly $B$ labels. Consider
```math
U\big((a+g)1_{\{v\to u\}}-a\big) F(S).
\qquad (25)
```
Here first work inside the block with its actual group sizes. The final set has no winner on the event $F(S)$.

If any of the $t$ star sizes is below $B$, both the ordered and unordered deficit have value zero. To see this, expand $F$ by winner stars. In each term forget the marking of the small center first by gap insertion, since it has at most $b-1$ leaves. The extra comparison, if incident to that center, is fixed by its gap relative to the other marked center. Next forget the possible winner of $S$, whose $b$ comparisons fit the new width $2b$. For this step the forgotten small star may compare two unmarked labels. Fix also the relative order of labels outside $S$ within each gap before summing over the possible winner rank. In its own gap, placing the other members of $S$ to its right still uses degree at most $b$, since the remaining slots are filled in that fixed order. The winner contributes a factor $1/B$ by exchangeability, cancelling the constant term of $F$ after summation.

For all sizes at least $B$, the winner terms in (25) vanish from the linear combination by (23), including their signs. Only the ordered difference on the $t$ old groups remains. Its absolute value is bounded by $`3m\,t!M`$ at every such tuple by the slot count for each marked order.

Delete any groups of $\mathbf c$ eligible under the rule in [the disjoint-star calculation](lines.md#disjoint-stars-and-a-deletion-rule) while reserving $v,u$. Suppose all can be deleted, and
```math
C=B+a+\sum c_j\le h/2 .
```
The other groups factor out at cost $`1/\prod c_j`$, also for the ordered term. At the last two groups $`a\le h/2=b_2`$, so the marking of $v$ can be forgotten. Define $f(j)$ as $j$ times the probability of a specified center winning a group of size $j$ in the one-row law. We use signed sums throughout. Then $f(j)=1$ for $j\le h$ by insertion and $f(j)=0$ for $j\gt m-h+1$ by the first rank support.

With just $v,u$ left, the unordered win probability is $f(g)/(ag)$. Requiring $u\to v$ instead of $v\to u$ gives $f(g+a)/(a(g+a))$. In fact, after forgetting $v$, the group of $v$ is exchangeable. The requirement that its earliest label be $v$ and that $u$ beat it is equivalent to $u$ beating all those labels and $v$ being earliest among them. Subtracting this value from the unordered term gives the $v\to u$ probability. Hence the value of (25) at $g\ge B$ is
```math
\frac{f(g)-f(g+a)}{a\prod c_j}.
\qquad (26)
```
For $G=m-C$, summing this from $g=B$ through $G$ gives exactly $`1/\prod c_j`$. The first $a$ indices have $f=1$ and the last $a$ shifted indices have $f=0$. All other terms cancel. The terms below $B$ are zero by the first argument. This uses no assumption on $f$ between its two endpoint ranges.

## Observable weights

Choose $t+B$ named labels for the centers and $S$. For every other label assign it as a leaf to one of the $\ell=t-1$ centers other than $u$ with probability $q$ per center, disjointly. Assign each remaining label to $u$ with probability $x$, where $x$ is uniform on $[0,1]$. The labels are independent conditional on $x$. All these choices precede placement.

If any named label misses the block then both unweighted tests are zero in signed expectation at that placement. Indeed tail comparisons are either automatic, fixed by the tail order or kill the conjunction. Any nonempty internal part of $S$ supplies all possible winners. If a center is missing the new width is at least $2b$, and if a member of $S$ is missing there are at most $b-1$ winner comparisons. In either case insertion forgets the internal winner and the deficit cancels. With no internal member the transitive tail has a winner. Thus these placements contribute zero even with arbitrary weights depending on the selected tests.

When every named label is internal the assigned tail leaves automatically lose. With $`N_v,N_u`$ the **total** assigned leaf counts, use
```math
\widehat a=1+N_v-(n-m)q,\qquad
\widehat g=1+N_u-(n-m)(1-\ell q)x .
\qquad (27)
```
For a fixed placement and given $x$ and all internal assignments, averaging the tail assignments replaces these two numbers by $a,g$. Hence using (27) in (25) realizes its internal mean exactly. No observation of the block, the tournament or an actual rank enters the test. Conditional on just the internal assignments to the first $\ell$ centers, the internal size $g$ is uniform on $1,\ldots,G$ by integration of the binomial probabilities over $x$. Thus if the hypotheses before (26) hold and $a,\mathbf c$ have sizes at least $B$, the mean over this last choice is $`1/(G\prod c_j)`$.

## Keeping the error below the signal

Write $N=m-t-B$ and choose
```math
\eta=\exp\left[-D\left(1+\frac{\ln k}{b}+\frac{\ln m}{kb}\right)\right],
\qquad q=\frac{\eta b}{N+\ell\eta b}
\qquad (28)
```
for a large constant $D$ depending only on $`C_0`$. We compare all counts with exactly $b$ internal leaves at each of the $\ell$ centers. The latter event has probability
```math
P_0=\frac{(N)_{\ell b}}{(b!)^\ell}
       \left(\frac{\eta b}{N}\right)^{\ell b}
       (1+\ell\eta b/N)^{-N}
\ge \exp[-O_D(kb+k\ln k+\ln m)].
```
Here $`(N)_j`$ is a falling factorial. Use $\ell b=o(N)$, bound its factors below by $N/2$, and use $`b!\le b^b`$. This event leaves all groups of $\mathbf c$ deletable at the first width $2b$ or later, and $C=tB\le h/2$ for large $k$. Its mean contribution is at least $`P_0/(m B^{t-2})`$.

Every possibly negative event with nonzero internal mean must have all these leaf counts at least $b$. Let $E$ be their total excess over $\ell b$. If $C\gt h/2$ then $E\ge(k-4)b$ for large $k$. Otherwise a failure to delete all of $\mathbf c$ leaves $d\ge1$ groups of size greater than $`b_{d+2}`$. As $d\le k-4$, this implies
```math
E\ge db(2^{k-3-d}-1)\ge db(k-3-d)\ge (k-4)b .
```
The probability of any specified excess vector with sum $E$ divided by $`P_0`$ is at most $`\eta^E`$. Indeed each additional leaf costs a factor at most $Nq/((1-\ell q)b)=\eta$ by the multinomial formula. Summing over vectors gives relative probability at most
```math
\eta^{(k-4)b/2}(1-\sqrt{\eta})^{-\ell}.
```
Multiplying this by $3m t!M$ costs less than $`1/(2mB^{t-2})`$ for sufficiently large $D$ and $k$. The negative logarithm from the first factor is at least $(D/4)(kb+k\ln k+\ln m)$ for $k\ge8$, whereas all other logarithms to absorb are $`O_{C_0}(kb+k\ln k+\ln m)`$ for $D\ge2$. Thus the mean internal response is at least $`P_0/(2m B^{t-2})`$.

## Price

Expand $F(S)$ by [the two-copy expansion](../ge-order-completions/ceiling.md#from-the-average-to-an-actual-refinement) at `139791e321f87fc6f6bfc4aca73758c74f10befd`, at cost at most $`2^B`$ and degree $B$. The weights (27) cost together at most $3n$ for the two lists in (25). Each product fixes at most $B+(n-t-B)+1\le n$ pairs, with a genuine directed triangle. The mean is at least the internal bound times $`(m)_{t+B}/(n)_{t+B}`$. Consequently
```math
\Delta\ge\frac{(m)_{t+B}}{(n)_{t+B}}
  \frac{P_0}{6mn B^{t-2}2^B}.
```
For large $k$ each numerator factor in the placement probability is at least $m/2$. This proves (24).

## An adverse example for the disjoint test

Multiply the ordinary normalized coefficient on every free tuple by the following symmetric zero-one value,
```math
I(\mathbf a)=1
\quad\Longleftrightarrow\quad
\sum_{j\in J} a_j \le m-b_{|J|}+1
\quad\text{for every nonempty subset of positions }J.
\qquad (29)
```
The full set enforces initial support and every tuple through total $h$ passes. Thus the local construction and (23) apply. The disjoint-star value $T(\mathbf a)$ of [the first argument](lines.md#disjoint-stars-and-a-deletion-rule) equals $I(\mathbf a)$ **also on prescribed tuples**. Indeed deletion of an eligible size at level $i$ preserves $I$. It satisfies its singleton constraint, and adding it to a passing subset of size $j-1\ge1$ increases the total by at most $`b_i\le b_j=b_{j-1}-b_j`$. Iterate and use the free value.

For any one distinguished size $g$ with all other sizes including the final set totaling at most $h/2$, the disjoint response is zero **for every $g$**. If $g\gt m-h+1$ both tuples fail. Otherwise every subset of size at least two has total at most $m-h/2+1$ and all singletons pass. Thus the uniform summation over one large size in [equation (6)](lines.md#sum-over-one-more-group) cannot enforce the same positive signal on this family. In particular (1) there cannot follow from the local marginal requirement.

There is also a quantitative obstruction for arbitrary placements of the disjoint stars with the fixed final set of size $B$. For nonzero response all named labels must enter. The $t$ internal old sizes must pass, and adding $B$ must first fail on the full set because $`B\le b_j`$ for $j\le t$. Their sum must therefore equal $`m-b_t+1`$ since $`b_t=2b`$ and $B=b+1$. Sort them as $`a_1\ge\cdots\ge a_t`$. For $1\le j\lt t$,
```math
(t-j)a_{j+1}\ge\sum_{i=j+1}^t a_i
\ge b_j-b_t\ge b_j/2 .
```
Hence $`\log_2\prod_{i=1}^t a_i\ge k^2/2-O(k\log k)`$ by summing $`k-j-\log_2(2t)`$ over $1\le j\lt t$. For **every** choice of the disjoint leaves on $n$ labels, (4) of the first argument now gives
```math
|Y(U F(S))|\le (m/n)^{t+B}\,2^{-k^2/2+O(k\log k)} .
\qquad (30)
```
At $`m=2^{k+1}-1`$ with $k+1$ nearest $L/2$, the right side is at most $`2^{-3L^2/8+O(L\log L)}`$. This is before charging for the expansion of a single such product. It is not an upper bound on the peak. In fact (24) recovers the quarter ceiling here precisely by adding the comparison between two centers and using (27). For instance at $a=B$ and $g=h$, with all other ordinary sizes $B$ and large $k$, (26) is positive while the disjoint response is zero.
