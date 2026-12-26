# One changed panel weight, two coverage requirements

The minimum panel is easy. At a **single** larger panel weight we can compare two quantifiers even while holding fixed the number of selected vertices in [the supervisor's repair](ties.md#one-shared-test-for-every-tie-in-6).

Take [the parameters (1)](cores.md#an-unconditional-positive-separator-for-the-intrinsic-family) and [the two-rail test](slots.md#orders-layout-and-statement), with fixed positive exponents. For fixed $`0\lt\kappa\lt1`$ take
```math
 s=\lfloor t^\kappa\rfloor,\qquad
 D_s=s(l-1)+\binom s2,\qquad
 u=h+D_s=\binom{l+s}2-s.
 \qquad (14)
```
In particular $`D_s=o(t^2)`$ and the old total weight is still $a$. Let $W$ be the following invariant subfamily of $`U_{D_s}`$. Use the intrinsic core $C$ of size $`c=k-l+t`$ and the subset $A$ of vertices with degree at least $`k-1`$ inside it.

* $`|A|=k+s`$, and every member has degree at least $`k-1`$ **in** $A$.
* Every member of $`C\setminus A`$ has degree at most $`k-2-g`$ in $C$.

The matching examples (6) belong to $W$. The definition is purely old-graph information. A test on a subfamily means the uniform law on its distinct labelled graphs, followed by the reference placement and the actual masks. Circuit price, both the size and success exponents, and all enlargement parameters are fixed before the input order and family. Choice of the signed entry is allowed separately for each tested family. Require rejection of every physical false input at $`w+g`$.

**Two results.** No ordinary polynomial size premise is needed.

1. For any fixed $`L\gt0`$, one unconditional entry has masked success $`1-o(1)`$ on **each** subfamily of $W$ of relative size at least $`2^{-L s\log_2(t/s)}`$. Invariance is unnecessary here. The size degree can depend on $L$.
2. Fix any $`0\lt\xi\lt1`$. To obtain polynomial positive native HC answers on **every** interval of span $`\lceil\sqrt{\log_2 n}\rceil`$ at every sufficiently large native edge length $n$, it suffices to supply inverse-polynomial masked success on all invariant subfamilies of $W$ of relative size at least $`2^{-s^{1+\xi}}`$. It even suffices to test only subfamilies consisting of **misses** of the old separators in part 1 for a specified fixed $L$ and of (4), (5), (11), (12) and the bipartite repair. The denominator is still $`|W|`$. The converse under redesign holds by using the positive physical band itself.

The second guarantee is a stronger hypothesis about the range of populations covered. This comparison does not prove a transition in optimum size, nor a general lower bound in the interval between the two exponents.

## The large subfamilies one circuit already covers

First choose $P$ consisting of $`p=k-l`$ universal core vertices as in the definition of $`U_{D_s}`$ and a $k$-clique $T$ containing them. Both lie in $A$. There is always such a choice. Use the notation
```math
 L_0=T\setminus P,\qquad B=A\setminus T,\qquad R=C\setminus A,\qquad
 |L_0|=l,\quad |B|=s,\quad |R|=t-l-s .
 \qquad (15)
```
Write $M$ for the number of missing pairs within $A$. Every missing pair touches $B$, and each vertex of $A$ misses at most $s$ others there. The number of panel edges touching $R$ is exactly $`M-s`$ by (14), so $`s\le M\le s^2`$.

### A positive circuit with a fixed correction budget

Use the positive paired cuts for $C,A$ of (11) with both quotas fixed at this $s$. Inside $A$ test degree at least $`k+s-1-\lfloor s/2\rfloor`$. Use the paired opposite by counting all other edges as in [the second degree test](cores.md#uniform-heavier-layers-and-a-simultaneous-miss), with vertices outside $A$ opposite by default. Fix a constant integer $b$ and OR over all ways of overriding these last two marks on at most $`2b`$ named vertices, with each override selecting one mark only. Enforce at least $k$ final selected marks, at least $`v-k`$ final opposites and the clique check on the final selected vertices. This last check uses an edge OR either endpoint's opposite. For any graph through weight $`a+g`$, earlier quotas make the complementary counts correct, and final marks are disjoint even under overrides. Thus acceptance certifies a $k$-clique. The size is $`v^{O(b+1)}`$.

Say a description $(P,T)$ is good if fewer than $b$ members of $B$ miss less than $`3s/4`$ in $A$, and fewer than $b$ members of $`L_0`$ miss more than $`s/4`$ there. On a good description the final marks can be corrected to $T$ since $`g=o(s)`$. We may OR in the earlier positive controls at the same cap. In (4) use any one fixed constant in the excess bound. In (5) use the shared list over all the permitted cutoffs.

### Counting bad descriptions

Count uniformly triples consisting of a word of $W$ and choices $P,T$ as above. Conditional on fixed roles in (15) and inside $P$, the exterior fill count is a common factor. Fix the missing graph inside $B$ with degrees $`d_i`$. For each $`i\in B`$ let $`a_i\le s-d_i`$ be the count of its missing links to $`L_0`$. The weight of this vector in the count is
```math
 \prod_{i\in B}\binom l{a_i}\, F(M-s),\qquad
 M=|E_{\rm miss}(B)|+\sum_{i\in B}a_i .
 \qquad (16)
```
Here $`F(j)`$ counts choices of $j$ present panel edges touching $R$ that respect the opposite quota there. It vanishes for negative $j$. For $`0\le j\le s^2`$ and $`D=\binom t2-\binom{l+s}2`$,
```math
 \tfrac12\binom Dj\le F(j)\le\binom Dj .
 \qquad (17)
```
Indeed the available $D$ positions are of order $`t^2`$ and the density is $o(1)$. A vertex of $R$ sees $`t-1`$ possible positions and can tolerate $`l-2-g`$ links beyond the mandatory $p$. Use independent bits at rate $`j/D`$ and condition on the binomial mode, losing a polynomial factor. A union of the upper tails at any fixed small linear fraction of $t$ tends to zero uniformly. All $A$ degrees already pass their requirements without any links to $R$.

Conditional on all other counts, the probability that a given $i$ has $`a_i+d_i\lt 3s/4`$ is at most
```math
 2(s+1)\left(\frac{s}{l-s}\right)^{s/4}.
 \qquad (18)
```
Compare to $`a_i=s-d_i`$ in (16). Raising to that count takes at least $`s/4`$ steps for a bad $i$, improves the binomial factor by at least $`(l-s)/s`$ per step and loses at most a factor two on completions for the entire change by (17). This maximum count remains feasible whenever the conditioning has positive mass. The bound applies after any conditioning on the other counts, so for $b$ specified bad extras take the $b$-th power.

Conditional on all counts, the rows of missing links to $`L_0`$ are independent uniform subsets of the given sizes. If $b$ specified vertices of $`L_0`$ each miss more than $`s/4`$, at least $`bs/4`$ of the $bs$ incidences to $B$ are missing. Each specified collection has probability at most $`(s/l)^{bs/4}`$ for collections of that size or larger, by sampling without replacement in each row. Union over at most $`2^{bs}`$ choices. Since $`s=t^{\kappa+o(1)}`$, union over choices of the $b$ vertices on either side gives bad-description fraction at most $`2^{-(b/4-o(1))s\log_2(t/s)}`$ for fixed $b$.

A good graph can have several descriptions. Each good $T$ differs from the high-degree set of the last cut by at most $`2b`$ vertices, giving $`v^{O(b)}`$ possibilities. Every universal core vertex beyond $P$ must meet all of $R$, costing $`|R|`$ links from the $`M-s`$ residual edges. At most $`s^2/|R|`$ further universal vertices are possible, hence $`v^{O(1+s^2/t)}`$ choices for $P$. These multiplicities together cost $`2^{o(s\log(t/s))}`$. Divide the number of bad descriptions by the number of good descriptions after accounting for this factor. The same exponent with $o(1)$ adjustment bounds the fraction of **distinct graphs** missed.

Choose $`b\gt4(L+1)`$. Even after conditioning on any of the subfamilies in part 1, missed mass tends to zero. The circuit ORs over every override and is invariant. [The singleton transfer (7)–(9)](slots.md#comparing-success-at-the-same-orders) now loses only a further $o(1)$, simultaneously with the original rejection requirement.

## Small changes around every word of the same family

For part 2 fix $`0\lt\omega\lt\xi`$ and set
```math
 q=\lfloor s^\omega\rfloor,\qquad
 y=\lfloor q/2\rfloor,\qquad
 b_*=\lceil y/2\rceil,\qquad d=b_*+1,\qquad n=\binom y2 .
 \qquad (19)
```
Thus $`g=o(q)`$ and $`q=o(s)`$. Take any base graph $`X\in W`$ and any smaller weight $`0\le i\le n`$. We construct a map $`\Psi_{X,i}`$ whose only nonconstant coordinates are the edges of a variable graph $z$ of order $y$, each used once. The choice of roles and constants may depend on $X$ and $i$. Use any fixed choices when several are possible.

1. Choose (15). Take the $q$ vertices $I$ of $B$ and the $d$ vertices $J$ of $`L_0`$ with the fewest links to $R$ in their respective classes. Together they have at most $`2qs`$ links to $R$, by averaging $`M-s\le s^2`$ over classes of size at least $s$.
2. Make all pairs of $A$ touching $`I\cup J`$ present, at a cost of at most $`(q+d)s`$ edits. Within $I$ put $z$ and $`q-y`$ isolated vertices. Within $J$ put no edges. Leave all links between $I$ and $J$ present. The new deletions number at most $`\binom q2+\binom d2\lt q^2`$.
3. Give the $`s-q`$ remaining extras in $`B\setminus I`$ distinct partners in $`L_0\setminus J`$. Require each such pair to be missing. If a new deletion is needed at an extra already missing $s$ neighbors in $A$, first restore any missing pair incident to that extra. This cannot undo an earlier reserved pair, which uses a different extra and its own clique partner. Each partner misses at most $`s-q`$ before the reservations and gains at most one missing neighbor. This costs at most $`2s`$ edits.

All members of $A$ now miss at most $s$ others there. The clique number of the part of $A$ outside $`I\cup J`$ is exactly $`k-d`$. It contains $`T\setminus J`$, and any clique omits at least one endpoint of each of the $`s-q`$ reserved pairs. The two new blocks are joined completely to this remainder. Together they contribute $`1+\max(1,\nu(z))`$, where $`\nu`$ denotes maximum clique size.

To reset the weight let $`M'`$ be the new missing count in $A$ computed for $`|z|=i`$. This depends only on $i$ once the base and roles are fixed. We have
```math
 s\lt s-q+\binom d2\le M'\le (s-q)s+q^2\le s^2,\qquad
 |M'-M|\le 5sq.
 \qquad (20)
```
Indeed every remaining missing pair outside the new blocks touches a remaining extra. Remove all links from $`I\cup J`$ to $R$. Restore the count of present panel links touching $R$ to $`M'-s`$ by at most $`7sq`$ more edits. If the count is too large remove arbitrary such edges. To increase it, use missing pairs among $`\lfloor l/4\rfloor`$ members of $R$ of panel degree at most $`l/4`$. There are enough such vertices and pairs because $`|R|\sim l`$ and only $`s^2=o(l^2)`$ links were available. The new core degrees on $R$ stay at most $`k-2-g`$, as the altered vertices in this increase have degree at most $`p+l/2`$. No mandatory padding links change.

Keep the exterior unchanged. Neither $R$ nor exterior vertices can enter a $k$-clique, since exterior vertices have low total degree and then vertices in $R$ have low degree within $C$. For **every** $z$,
```math
 |\Psi_{X,i}(z)|=a-i+|z|,\qquad
 {\rm HC}_v(\Psi_{X,i}(z))={\rm HC}_y(z).
 \qquad (21)
```
For true $z$ of weight $i$ the image lies in $W$, within $`14sq`$ edge edits of $X$. This uses at most $`5sq`$ edits within $A$, $`2sq`$ removed contacts and $`7sq`$ balancing edits. No choice of a constant depends on the locations of the ones of $z$.

### Why all the indicated tests miss

At weight $a$ the high and opposite cuts recover exactly $C$ and $A$. The excess in (14) exceeds the budget of (4), so its exterior floor and that of $`G_0`$ fail. For (5) all members of $J$ have the same degree $`k+s-d`$ inside $C$. Every member of $I$ has degree at most $`k+s-q+y-1`$, strictly smaller, and $R$ has smaller degree still than $J$. A threshold selecting $J$ cannot select a clique. A threshold omitting $J$ cannot select a $k$-clique, by the bound on the remainder. For the corrected cut in part 1 **all** $d$ members of $J$ pass since they miss just $`d-1=o(s)`$ in $A$. Even $`2b`$ overrides cannot remove all but one eventually.

The count in (11) fails by (20). The missing graph contains a triangle on $J$, ruling out the bipartite test. In (12) the unrounded, unscaled contribution of the remainder is at most its clique number $`k-d`$. That of $J$ is one and that of $I$ is at most $`q/(q-y+1)\le 2`$, since each vertex there misses at least $`q-y`$ neighbors. Thus the total is less than $`k-1`$ eventually. This verifies simultaneous failure for the specified old circuits only.

## From small invariant subfamilies to all smaller words

Take **any nonempty subset** of true words of order $y$ and weight $i$. Choose $z$ uniformly from this subset and $X$ uniformly and independently from $W$. Apply (21), then permute its $v$ vertices uniformly. The resulting law $\mu$ is invariant, supported on simultaneous misses since the tests above are invariant there. In particular the branch (4) fails by its exterior floor regardless of the chosen colorings.

Given the permutation and $z$, a fixed image has at most $`(r+1)^{14sq}`$ possible bases. Undo the permutation and specify the edited pairs, padding the list by a null symbol. Thus each point has mass at most $`(r+1)^{14sq}/|W|`$. Partition by point probabilities in $`(2^{-j-1},2^{-j}]`$ for $`0\le j\le r`$. At most half the mass is left out, since there are at most $`2^r`$ graphs. Some bin $D$ is an invariant family of misses with
```math
 \mu(D)\ge \frac1{2(r+1)},\qquad
 \frac{|D|}{|W|}\ge\frac1{2(r+1)^{14sq+1}}\ge 2^{-s^{1+\xi}}.
 \qquad (22)
```
This last step uses $`q\log(r+1)=o(s^\xi)`$. In particular the stronger test is nonvacuous even with the miss restriction.

Suppose the signed size cap is $`N^C`$ and the masked success floor is $`N^{-F}`$ on each tested family, with common fixed constants. By [(10)](slots.md#comparing-success-at-the-same-orders) there is an old positive separator covering fraction at least $`N^{-F}/2`$ of the **uniform** law on $D$ eventually. It rejects all old false words through $`a+g`$. The bin loses at most another factor two conditionally. Hence the separator covers at least $`N^{-F}/(8(r+1))`$ of $\mu$. Fix a base and permutation achieving this average on the original subset. Substitution by (21) uses only wires and constants. Every smaller false word through $`i+g`$ is rejected, regardless of the subset or choices.

Repeat on the uncovered subset, fixing all choices before evaluation. OR the resulting circuits. The number of copies and the gate price at one weight are bounded respectively by
```math
 R_*=\left\lceil8(r+1)(n+1)N^F\right\rceil,\qquad
 T_*=R_*(N^C+2).
 \qquad (23)
```
Indeed $`2^n\exp(-(n+1))\lt1`$. For an empty true layer take constant zero. At a band starting at $i$, OR for starts $`j\ge i`$ up to its end the corresponding weight-$j$ separator gated by weight at least $j$. Every false graph in that band is rejected as long as its span is at most $g$. The weight gates and the separators are shared if several bands are needed.

Every sufficiently large order $y$ occurs. The nested powers and floors giving $q$ increase by at most one at each step eventually, so take $`q=2y`$. Then
```math
 v=\Theta(y^{1/(\eta\kappa\omega)}),\qquad
 N=\Theta(n^{16/(\epsilon\eta\kappa\omega)}).
 \qquad (24)
```
This covers the span in part 2. By taking $\omega$ small enough one gets any **fixed multiple** of that span, with a possibly different polynomial degree. There is no length-dependent tuning. Conversely, positive native bands of the stated span on all sufficiently large lengths include the physical interval from $w$ to $`w+g`$. That band as a signed entry has no negative rails and covers every reference true word, with at most the negligible placement failure. This proves the equivalence under redesign.

## Verification and scope

[Patch.lean](Patch.lean) checks the injection for the remainder, the edit budget and the false clique cap by [the pinned method](cores.md#verification). Only `propext`, `Classical.choice` and `Quot.sound` occur. Run `python3 -B patch.py` and `python3 -B counts.py`. [The first](patch.py) checks 32 fixtures with 128 increases and 384 decreases, at most 588 edits per fixture and weight, 88,572 choices on reserved pairs and 32,768 words on the variable part. [The second](counts.py) checks 256 row choices, 1,800 binomial comparisons and 3,297 degree cases. The asymptotics, distribution estimates, simultaneous misses and circuit transfer are hand arguments. The result leaves open whether the stronger coverage follows at polynomial price. In particular applying part 1 with ever increasing $L$ would not give one polynomial degree.
