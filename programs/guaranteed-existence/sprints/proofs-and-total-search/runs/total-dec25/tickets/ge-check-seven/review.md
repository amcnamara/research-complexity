# Checking the first quadratic logarithmic exponent for ordering

**Confirmed.** Write $`L=\log_2 n`$. For $`n\ge 2^{256}`$ I obtain

```math
\sum_W |c_W|\ \ge\ 2^{L^2/4-10 L^{3/2}\log_2 L}.
```

These constants suffice. No optimization of the threshold is intended. The input is a tournament on $n$ labeled vertices, one independent bit for each unordered pair. A column fixes all wins of a vertex or the three edges of an indicated directed triangle, with any further comparison literals of either polarity. Equality $`\sum_W c_W W=1`$ is pointwise on **all** tournaments. The sum is finite with arbitrary real coefficients. There is no promise, error, auxiliary variable, degree limit, coefficient length limit or support bound.

This checks only the first proof for `ge-order-peak` at `7dc259d7786f0365906407946d239a1175225214`. The default pin contains [peak.md](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/peak.md), [averaging.md](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/averaging.md), [gaps.md](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.md) and [gaps.py](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.py). I checked the four hashes and used those bytes. The two intermediate lemmas agree with their referenced revisions. Later refinements are outside this verdict.

**Exposure.** I reviewed the historical control, signed recursion, degree and communication claims, an earlier superpolynomial ordering lower bound and a pigeonhole bound. I knew the rank correction and common observation argument of the earlier ordering work. I did not recall a proof of the exponent here. The [review record](../../results/ge-check-seven.json) preserves the prior exposure and adverse test frozen before disclosure.

## Competing calculation and method

I first tried the balanced recursion as an upper bound. The [checked integer construction](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) has $n$ stars. For $`a=\lceil n/2\rceil`$, $`b'=\lfloor n/2\rfloor`$ its triangle count obeys

```math
T(n)=(2a+1)T(b')+b'T(a+1)+2a(b'-1).
```

There are two guarded copies per vertex on one side, one on the other and two orientations in each mixed correction. The signs have unit magnitude. Even following only the first summand down to constant size already gives logarithm at least $`L^2/2-O(L)`$ for this count, by summing $`L-j-O(1)`$ over the levels. Bounding both branches as in the checked recursion gives $`L^2/2+O(L)`$. This particular expansion leaves room for the claimed lower bound. A lower bound against tiny real coefficients must still control every refinement with one signed functional.

I checked the pinned construction in two ways. First, normalizing every successive-difference coefficient by factorials gives an entrywise bound on the associated multilinear form. This permits a proof **on each fixed block** and one summation for all matching sizes. Second, I audited the original averaging and sampling steps separately and tested their exact conditional probabilities.

## Ranks by a normalized recurrence

Use the parameters of the first proof,

```math
\begin{aligned}
k&=\lfloor L/2-4\sqrt L\rfloor,\quad R=\lceil\sqrt k\rceil,\quad
K=k+\lfloor k/R\rfloor,\\[0pt]
d&=K+\lceil\log_2(2K+1)\rceil,\quad m=2^d,\quad b_t=2^{d-t},\quad b=2(K+1).
\end{aligned}
```

In particular $`b_K\ge2K+1`$. On a block of $m$ vertices number ranks from zero, with earlier positions beating later ones. The $t$ marked positions divide the other $`p=m-t`$ positions into $`t+1`$ gaps, including the extremes. For $`0\le t\le K`$ let $`w_t(g)`$ be the weight of this gap vector. Write

```math
P_t(z)=\sum_g w_t(g) z^g,\qquad Q_t(y)=P_t(y_0,y_0+y_1,\ldots,\textstyle\sum_{i=0}^t y_i).
```

Start with $`P_0=z_0^m`$. For $`|\alpha|=p`$ let $`q_t(\alpha)`$ be the coefficient of $`y^\alpha`$ and define

```math
r_t(\alpha)=q_t(\alpha)\frac{\prod_{i=0}^t\alpha_i!}{m!}.
```

Put $`a_i=\alpha_i+1`$. At a position $`i\ge1`$ with $`a_i\le b_t`$, merge this part with its left neighbor or its right neighbor by addition and call the resulting previous values $U$ and $V$. Convert parts back to exponents by subtracting one. Use zero for a missing right merge. Then the prescription in the pin reads

```math
r_t(\alpha)=\frac{U-V}{a_i}.
\qquad (1)
```

If there is no such part, take zero. Indeed, for a split of the gap variable between $`z_{i-1}`$ and $`z_i`$, the divided difference is the difference of the two omissions, first omitting $`z_{i-1}`$, divided by $`y_i=z_i-z_{i-1}`$. Its two contributions to $`q_t`$ are the previous coefficients times $`\binom{\alpha_{i-1}+a_i}{a_i}`$ or $`-\binom{\alpha_{i+1}+a_i}{a_i}`$. At the right endpoint only the first occurs. Multiplying by the factorials gives precisely (1).

For separated short parts both choices give the same four terms divided by the product of the parts. Sending both to a shared neighbor commutes by associativity. For adjacent short parts $x,y$ the sum $`x+y\le2b_t=b_{t-1}`$ is short at the preceding level. Let $U,V,W$ denote the results of sending both left, one to each side, or both right, with absent right destinations worth zero. The two orders give

```math
\frac{(U-V)/y-(U-W)/(x+y)}{x}
=\frac{(U-W)/(x+y)-(V-W)/x}{y}.
```

This proves compatibility including zero prescriptions on overlaps. Integrality of the unnormalized coefficients follows from the binomial formula. If $`a_0\le b_t`$, every merge used has first part at most $`2b_t`$ and hence gives zero inductively. The base part at level zero is $`m+1`$. Thus $`y_0^{b_t}`$ divides $`Q_t`$ and $`z_0^{b_t}`$ divides $`P_t`$. A nonzero list cannot put a marked vertex first.

Induction from $`r_0=1`$ gives $`|r_t|\le 2^t`$. In particular the polynomial with absolute coefficients in the difference coordinates satisfies, for $`y_i\ge0`$,

```math
Q_t^\#(y)\le 2^t\frac{m!}{p!}\left(\sum_i y_i\right)^p.
\qquad (2)
```

This implies the pinned simplex estimate $`(6m)^t t!`$. Substitution of differences back into $`P_t`$ costs at most $`2^p`$ in absolute coefficient sum. On the all-ones input (2) then bounds the resulting sum by $`2^p (2m)^t(t+1)^p\le(2m)^m`$, sufficient for the pinned crude estimate.

### What is consistent across marked sets

For every split $i$, the polynomial $`P_t`$ equals the corresponding divided difference modulo $`(z_i-z_{i-1})^{b_t}`$ by (1). Splitting a power $`z^g`$ in the divided difference gives one copy of every split of $`g-1`$ into two gaps, and zero for $`g=0`$. Fix all other exponents. Differentiate in $`z_{i-1}`$ fewer than $`b_t`$ times and set the two variables equal. The total of the two exponents is fixed by homogeneity. This tests every falling factorial of the first split exponent up to degree $`b_t-1`$. Translating by the start of the gap and taking linear combinations yields, for each old list $S$, its full gap $I$ and $`\deg f\lt b_t`$,

```math
\sum_{x\in I} w_t(S\cup\{x\}) f(x)= w_{t-1}(S)\sum_{x\in I}f(x).
\qquad (3)
```

Here weights on lists mean weights on their gaps.

For a set $A$ of $t$ marked vertices give a permutation mass $`w_t(\mathrm{ranks}(A))/m!`$ using its sorted marked ranks. Read the induced transitive tournament and call the signed law $`\lambda_A`$. Suppose $A,A'$ of sizes at most $K$ both cover an edge set $F$. Every edge meets $`A\cap A'`$ or joins two members of $`H=A\cup A'`$. Delete marks outside the intersection singly. When deleting $v$, keep the ranks of the marks that remain, the allocation of all other labels to their gaps and the relative order of the members of $H$ within each gap. These data determine every comparison in $F$, even for members deleted earlier.

In the gap $`[l,u]`$ containing $v$, suppose $i$ of those ordered labels precede it and $j$ follow it. At position $x$ the number of completions is a constant times $`\binom{x-l}{i}\binom{u-x}{j}`$. The remaining free labels can be permuted in their gaps, giving the constant. The degree is at most $`2K\lt b_t`$. Equation (3) therefore preserves the group's signed sum. Both covers reduce to the same intersection. With empty observation this proves unit mass by reducing to the uniform order.

## A single law and its value on a fixed block

Fix the global orders on labels and pairs. For each edge set $F$ use the pinned membership procedure, with a positive answer meaning membership in $F$.

1. Scan edges between unmatched vertices in pair order, matching the endpoints on a positive answer. Reject at more than $k$ pairs. Start $Z$ with the matched endpoints. Every unread pair meets these endpoints.
2. Process those endpoints in label order. Read still unqueried incident edges to vertices outside the evolving $Z$ in pair order. Add a new vertex on each positive and stop the current scan at $R$ additions, marking that endpoint saturated.
3. Read the remaining pairs in $Z$. Reject if the positives have no cover of size at most $k$ there. Choose such a cover deterministically from the internal order, then adjoin every saturated endpoint to form $A$.

We have $`|Z|\le2k(1+R)`$. Each saturated vertex missing from the chosen cover consumes $R$ distinct new neighbors in it. The consumed sets are disjoint, so $`t=|A|\le K`$. All positives are inside $Z$. Every unread pair runs from a saturated endpoint to a vertex outside $Z$. Thus $A$ covers the positives and **every** completion of the unread pairs. For a graph covered by $k$ vertices neither rejection is possible, since its matching size is at most $k$ and its cover restricted to $Z$ suffices for the positives.

Write $`\chi_F`$ for the product of orientation signs over $F$. Give it moment zero on rejection and $`\lambda_A(\chi_F)`$ on acceptance. The signs are independent coordinates of the cube under the uniform law. Inverse character expansion therefore gives one signed measure $`\mu_B`$ on the block $B$ of size $m$, with precisely these moments. The empty moment is one. For an observation covered by at most $k$ vertices, every subset of its edges has the corresponding moment of the same covering law by (3). Hence the whole marginal agrees. Transitivity kills triangle refinements on these edges. A full star's center must belong to any such cover because $`m-1\gt k`$. The first-rank cutoff kills these star refinements.

### Bounding one conjunction without resampling any label

Fix a distinguished subset $D$ of $B$. Allow arbitrary requirements inside $D$ and require that all remaining specified comparisons go **from** a vertex of $D$ **to** a vertex outside it. For the resulting conjunction $G$ I get

```math
|\mu_B(G)|\le H_k b^{|D|},\qquad H_k=2^K K!\, b^{2k(1+R)} .
\qquad (4)
```

In particular the bound persists with any fixed admission multiplier in $`[0,1]`$ and after any average of such instances.

Expand $G$ by independently including its specified edges with probability one half, leaving unspecified edges absent. For each included edge multiply by the sign of its required orientation. The expected signed moment is exactly $`\mu_B(G)`$, by expanding each literal as half of one plus or minus its sign. Run the membership procedure, exposing only queried inclusion bits. Fix an accepted record. The signs for positive replies remain in the integrand against $`\lambda_A`$. Averaging each independently unread specified bit produces its exact edge indicator. Queried negatives contribute one inside the integral. Their probabilities are already counted in the record probability. Rejections contribute zero.

Fix also one order of $A$. All remaining factors are internal to $A$ or join a marked and an unmarked vertex, because $A$ covers all positives and unread pairs. The first factors have magnitude at most one. Each unmarked label $i$ has a vector $`f_i`$ of its factors indexed by the gap it occupies. An ordinary label outside $`D\cup Z`$ has no positive incident query. All its unread requirements are wins by marked predecessors, so its vector is nondecreasing with entries in $`[0,1]`$. The $`h=|(D\cup Z)\setminus A|`$ other vectors have entries in $`[-1,1]`$. In coordinates $`v_i=(f_i(0), f_i(1)-f_i(0),\ldots,f_i(t)-f_i(t-1))`$ their absolute sums are at most one for ordinary labels and at most $`2(t+1)`$ for exceptional ones.

For gap counts $g$ the $p$ unmarked labels fill the slots in $`p!`$ ways. Thus this marked order contributes $`p!/m!`$ times the symmetric multilinear form of $`P_t`$ on the $`f_i`$, apart from internal factors. By the linear substitution this is the form of $`Q_t`$ on the $`v_i`$ with the same multiplier. One can check the substitution by giving each argument a formal scalar and extracting the product of the scalars on both diagonals.

For a tuple $u$ assigning a difference coordinate to each unmarked label let $`\alpha(u)`$ count its coordinates. The monomial coefficient $`q_t(\alpha)`$ is shared equally by $`p!/\prod_j\alpha_j!`$ tuples. After including $`p!/m!`$ the coefficient of each tuple is **exactly** $`r_t(\alpha)`$. Therefore

```math
\left|\sum_u r_t(\alpha(u))\prod_i v_i(u_i)\right|
\le 2^t\prod_i\sum_{j=0}^t |v_i(j)|
\le 2^t [2(t+1)]^h .
```

Sum over $`t!`$ marked orders. Use $`h\le |D|+2k(1+R)`$ and $`t\le K`$. The probabilities of accepted records sum to at most one. This proves (4) without multiplying by the number of records or bounding an unrestricted block by a small absolute mass.

## Placement and arbitrary extensions

Delete tournaments with a winner from $`\mu_B`$, obtaining $`\nu_B`$. Winner events are disjoint and each has signed mass zero, so the remaining mass is one. This is deletion of atoms. For a refined event one must subtract the individual intersections with each winner star, which can have nonzero mass. A triangle refinement covered by at most $`k-1`$ vertices still vanishes, since adding a star costs at most one covering vertex.

Choose $B$ uniformly, place a uniform independent transitive order on its complement and direct all cross edges out of $B$. Average the resulting law to obtain a mass-one functional $Y$. It vanishes on every star column since there is no winner. Inconsistent requirements also vanish. A directed triangle must lie entirely in $B$.

For a consistent triangle refinement $W$ take a maximal matching of size $q$ in the **entire specified graph**, including all extra literals. Its $`2q`$ endpoints $P$ cover that graph. This matching is fixed before placing $B$. For each $`S\subseteq P`$, put $`a=|S|`$ and let $`Y_S`$ denote the contribution with $`P\cap B=S`$, including the probability of this exact intersection. The specified internal graph is covered by $S$. If $`a\lt k`$ the contribution is zero by the deletion argument.

For the other intersections, let $J$ be the labels outside $P$ required to beat some member of $S$. This set depends only on $S$ and the requirements. Every such label must be in $B$ by the cut. Write $`j=|J|`$. Exact intersection and compatibility imply inclusion of $`S\cup J`$, so the contributing blocks have total probability at most

```math
\frac{(m)_{a+j}}{(n)_{a+j}}\le(m/n)^{a+j},
```

with falling factorials and zero probability if the block is too small. For each fixed contributing block at least $`q-a`$ disjoint matching edges remain in the tail. Their comparisons in a uniform permutation are independent fair signs by separate swaps. The tail probability is at most $`2^{a-q}`$, also valid for $`a\gt q`$.

Take $`D=S\cup J`$ internally. There are no specified edges among vertices outside $P$. Every specified edge between $D$ and the rest of the block goes out of $D$, by the definition of $J$. For each star subtraction adjoin its center to $D$. Its new edges point outwards too. Thus (4) applies separately to all $`m+1`$ terms. With $`M=(m+1)H_k b`$ and $`x=bm/n`$, we have

```math
|Y_S|\le M\,2^{a-q} x^{a+j}\le M\,2^{-q}(2x)^a,
```

where $`8x\le1`$ is checked below. The factors for fixed blocks permit this conditioning even when the extra requirements involve both polarities and many common opponents.

Now $`(2x)^a=(8x)^a 4^{-a}\le(8x)^k 4^{-a}`$ on the surviving intersections. Consequently

```math
|Y(W)|\le M(8x)^k 2^{-q}\sum_{S\subseteq P}4^{-|S|}
=M(8x)^k 2^{-q}(5/4)^{2q}
\le M(8x)^k .
\qquad (5)
```

This handles every matching size, including the transition between the two regimes in the pin.

## Explicit loss in the exponent

For $`L\ge256`$ put $`s=\sqrt L`$ and $`\ell=\log_2 L`$. We have $`\ell+4\le s`$. For example $`s\ge16`$ and $`\log_2(s/16)\le 2(s/16-1)`$ by the tangent bound for the natural logarithm and $`\ln 2\ge1/2`$. The rounded parameters obey

```math
\begin{aligned}
2\le k,\quad L/2-5s &\le k\le L/2-4s,\quad R\le s+1,\\[0pt]
K&\le k+\sqrt k\le L/2-3s,\\[0pt]
d&\le K+\ell+1\le L/2-s,\qquad b\le2L,\\[0pt]
K+2k(1+R)+1&\le 3Ls.
\end{aligned}
```

Here $`2K+1\le L`$ and $`R\ge\sqrt k`$. These estimates give $`\log_2(8x)\le 4+\ell+d-L\le-L/2`$. Also $`m+1\le n`$ and $`2^K K!\le b^K`$. Thus

```math
\log_2 M\le L+3Ls(1+\ell)\le 7Ls\ell.
```

For $`B_0=\sum_W |c_W|`$, linearity gives $`1=Y(1)=\sum_W c_W Y(W)\le B_0 M(8x)^k`$. Therefore

```math
\log_2 B_0\ge k L/2-7Ls\ell
\ge L^2/4-10L^{3/2}\ell .
```

This uses no lower bound on nonzero coefficients, no symmetrization of a proposed identity and no conversion from a count of terms. The witness is rational. Integer rank weights divided by $`m!`$, inverse sign expansion, uniform block choice and the tail order give a common denominator dividing $`n!2^{\binom m2}`$. There is no claim of efficient construction of all its atoms.

## Audit of the original averaging argument

The derivation of (4) and (5) bypasses some of the original conditioning. I also checked those steps on their own terms.

**Gap estimate.** The split of adjacent factors with exponents $`u,v`$ distributes the new variable to either neighbor. The constant terms cancel before division. Termwise absolute values of the remaining binomial expansions are bounded by the two partial derivatives with that variable added to the corresponding neighbor. For a nonnegative coefficient polynomial $Q$ of degree at most $m$ homogeneous on the simplex, $`\partial_i Q(y)\le mQ(y+e_i/m)`$ by the linear term of the increment. Homogeneity costs at most $`(1+1/m)^m\le e`$. Charging both derivatives at each of $t$ positions gives the factor $`6mt`$, including an absent final neighbor as zero. The normalized recurrence independently implies this simplex bound.

**Marked orders and ordinary slots.** At fixed marked order the multiplier is $`p!/m!`$, since the remaining labels are ordered freely within their allocated gaps. In the original proof the ordinary mean difference vector has nonnegative entries and sum at most $`\rho`$. Each exceptional vector after absolute values is bounded coordinatewise by twice the all-ones vector. With $h$ exceptional arguments, the term using exactly $h$ of the corresponding uniform vectors at mixture weight $`h/p`$ has binomial probability at least $`1/(p+1)`$. Indeed the ratios of consecutive probabilities straddle one at $h$, and the endpoint cases are point masses. This bounds the mixed form by $`(p+1)(6m)^t t![2(t+1)]^h\rho^{p-h}`$. For zero mean a nonempty ordinary product vanishes, and an empty one costs one. We always have $`p\gt0`$.

**Why record probabilities factor.** With the positive replies fixed, replay all other queries negatively. In the first scan this fixes the times when the matched endpoints leave the search. In the second it fixes the additions to $Z$ and each stopping edge. The third scan is within $Z$. Fix also the slots of $`Z\setminus D`$ and their distinct names. For a remaining ordinary label, whether a specified edge is queried depends on its priority against those fixed times. A negative answer can delay the next step in a scan but cannot change the stopping edge. There are no requirements between two ordinary slots. All decisions inside $`D\cup Z`$ and the cover tie break are fixed. Repeated ordinary names cannot tie a positive edge once the reserved names are excluded. Distinct slot copies suffice for evaluating these inclusion coins.

Thus a record has a fixed draw and internal coin factor $`c_0`$ and one factor $`g(x)=2^{-j(x)}`$ for each ordinary name $x$, where $`j(x)`$ counts its queried specified edges. Give reserved names factor zero. On independent draws the record probability with that reservation is $`c_0(\mathbb E g)^{p-h}`$. The records are disjoint because their positives, occupied slots and names are recovered from the run. No factorial for possible records is needed.

**Where distinctness is removed.** Sampling without replacement is independent ordered draws conditioned on distinctness. The distinctness probability is at least $`1-\binom{m-|D|}{2}/N\ge1/2`$ for pool size $`N\ge m^2`$. Keep the distinctness indicator until after expanding in the difference coordinates and taking absolute values term by term. Each surviving ordinary difference is nonnegative, including the factor $`g(x)c(x)`$ for the record and admission. Dropping the exclusion of ordinary repeats now increases or preserves each majorant. Only here can the independent means be multiplied. This argument would be invalid for the raw signed average. A negative coin means omission of an edge from the character. It does not set the tournament orientation.

The $`t!`$ marked orders convert the factorial multiplier to $`1/\binom mt`$. Since $`m\ge2^K(2K+1)`$, a union bound for a repeated draw among $`t\le K`$ labels gives $`m^t/(m)_t\le2`$. Together with $`p+1\le m+1`$, $`h\le |D|+2k(1+R)`$ and the distinctness charge, this gives the pinned constant $`4(m+1)6^K(K!)^2 b^{2k(1+R)}`$ times $`b^{|D|}`$.

**Placement in the pin.** For $`q\ge n/8`$ every block leaves at least $`q-m`$ disjoint tail pairs. The bound $`(m+1)m^{6m}2^{m-q}`$ is at most $`2^{-n/16}`$ eventually since $`m\log m=o(n)`$. For $`q\lt n/8`$ the exposed tail permutation can be drawn on all labels independently of the block and then restricted. At exact intersection $S$, the necessary comparisons among fixed tail labels therefore cost at most $`2^{a-q}`$ before testing the completion.

For each star term condition on inclusion of its center separately. The conditional probabilities of inclusion sum to $m$, including the already fixed labels. The remaining pool is still uniform and contains no mutually constrained pair. For each fixed permutation, a label whose tail option fails must enter. The set of these labels is determined before completing the block. If it has size $j$, the inclusion cost is at most $`(2m/n)^j`$ since the pool has at least $`n-2q-1`$ labels. After forced inclusion the pool size is at least $`n-2q-1-m\ge m^2`$ eventually by the strict slack in $d$. Optional entrants have only incoming requirements from the distinguished set internally. Compatibility with fixed tail labels is a separate admission test. Thus the extra $`b^j`$ factor is paid by inclusion. Dependence of the forced set on the fixed permutation does not require multiplying dependent probabilities. Finally $`\binom{2q}{a}4^{-a}\le(5/4)^{2q}\le2^q`$ gives the pinned geometric estimate once $`8x\le1/2`$. I found no failed implication in either regime.

## Adverse tests and verification coverage

- [verify.py](verify.py) evaluates (1) with exact fractions, checks every overlap and converts to ordinary gaps. It tests (3) using the binomial basis through depths one to four and at $`m=64`$, $`k=R=2`$, $`K=3`$ in the first three levels. The latter give 50,464 insertion tests. I also ran the pinned script separately.
- At eight ranks, let three specified vertices all beat two others. Marking the three gives $`-1/2`$ and marking the two gives $`1/2`$. This smaller model violates the required moment depth. At 64 ranks the two values are both $`1/10`$. Counting slots in each gap also gives $`1/6!`$ for each order of six fixed labels for every possible marked pattern of size at most three among them.
- On the 64-label block before deletion, a winner star with up to 31 edges left free still has mass zero. With 32 left free the mass is $`1/32`$. Reversing the full star gives $`(1-\binom{63}{32})/64`$, a large negative number. The reverse case explains why incoming requirements cannot simply be treated as nondecreasing gap vectors. These are controls on the intermediate law.
- [records.py](records.py) uses the verified six-label marginal of each row law. It tests all 32,768 character queries there by inverse sign expansion, with 5,037 accepted records. Direct sums over atoms agree with the grouping by positive replies for the selected refinements, including disjoint edges, a total order and two linked triangles. Among 59,049 events on five labels it checks all 15,881 with a two-vertex cover against the transitive marginal, including 3,820 triangle events of mass zero. For one indicated cycle on three vertices, requiring two of its vertices to beat all three other labels gives zero. Requiring all three to do so gives $`3/4096`$. Local cancellation alone would miss this case.
- [sampling.py](sampling.py) takes a 64-label block with 61 distinguished labels, including 58 isolates, and three random slots from 4,096 names. Nine pool names have requirements. It enumerates inclusion coins, using powers and falling factorials for the isolated copies. All 133,103 accepted records with their reserved names match the product probabilities and the injective counts. Excluding ordinary repeats strictly reduces the weight of 935 records. This tests the sampling calculation independently of the signed bound.

[Split.lean](Split.lean) verifies the factorial rescaling, both overlap identities, the induction for a normalized recurrence with a zero state and the deterministic estimate on the multilinear sum. [Placement.lean](Placement.lean) checks the falling factorial inequality, the group bound given selection and tail estimates, summation over all matching sizes and the real mass implication. [Cost.lean](Cost.lean) proves the rounding and exponent calculation, including $`8x\le1`$ and the claimed lower bound given the resulting price inequality. All twelve printed declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust level zero. Construction of the laws, the identification of their coefficients and marginals, the query and placement arguments supplying these hypotheses and the audit of the original averaging remain hand proofs. The enumerations above are finite tests.

Run from the repository root with Python 3.10 or newer, Node and the sibling Lean 4.19.0 environment.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven
git show 7dc259d7786f0365906407946d239a1175225214:programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.py | python3 -B -
for name in verify records sampling
do
  python3 -B "$d/$name.py"
done
node graph/github_math.cjs "$d/review.md"
(
  work="$PWD/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for name in Split Placement Cost
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparison and disposition

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and [Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18), give the twin literals, the paid multiplier decompositions and exactly these violations. Evaluate on a Boolean tournament. Boolean and complement equations vanish. Expand each paid multiplier in any allowed decomposition, discard contradictions and combine equal columns. These steps cannot increase the absolute sum. The bound therefore applies after minimizing over all decompositions and all proofs, addressing the lower-bound side of [§4 question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13). Their Theorem 32 gives the upper comparison $`2^n-n`$ and [their preprint, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports real optimum 52 at six labels.

The [earlier reviewed lower bound](https://github.com/amcnamara/research-complexity/blob/d36fb85976e7a5dcac091332350019a07ee031f7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-five/review.md) gives $`(1-\epsilon)L\log_2 L`$ in the base-two logarithm for each fixed $`0\lt\epsilon\lt1`$. The first proof here raises that scale to quadratic in $L$. The balanced upper comparison still leaves a factor of two between the leading constants in these bounds.

I checked the program and historical indexes by lexical and semantic search, the citation ledger, local scholarly records and primary texts. The local S2AG computer science snapshot is dated 2026-11-10, the Crossref to arXiv coverage 2026-07 and arXiv metadata through 2026-12-25. I searched externally for subsequent ordering coefficient bounds. These comparisons establish no priority claim.

**Decision for the order obligation.** Accept the stated exponent on the pinned evidence. Reassess on a change to these files, the column family or the equality domain. The result concerns absolute real mass. It gives no corresponding lower bound on binary proof length or support and settles no simulation question by itself.
