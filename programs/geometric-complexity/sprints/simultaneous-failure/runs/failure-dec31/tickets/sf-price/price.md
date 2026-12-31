# A lower bound for intersecting translated copies at new prices

**PRICE · [Pinning](../../../../../../OBLIGATIONS.md) · [Decision](../../../../SPRINT.md)**

The unrestricted cubic bound remains **open**. A strategy for proving it would take several translates of the positive body, tie their outputs by equations, add an auxiliary lift, then use the *actual* support on this intersection. Even if no copy has the right support on its own, the intersection might. This is a real issue in the [two-translate example](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch/cost.md). I prove an obstruction to that strategy on the present columns.

For the existing signed pair comparisons, even granting the positive bodies for free, a bounded-shift table requires **more than $`D^{3/2}`$ copies or more than $`D^{3/2}`$ additional inequalities** in the common-translation case. The proof allows arbitrary prices, arbitrary linear conditions on the visible outputs, arbitrary auxiliary variables and fresh optima. It also applies after simultaneous tightening whenever a specified family of segments survives *at just the empty column*. There is a second version with different translations at each column and a charge on the negative side.

The earlier [raw-loss proof](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/pairs.md) compares original supports on two specified rows. Individual components here need not have either prescribed slack level, nor even optimize at any selected column. The relevant obstruction concerns the **sum** of arbitrarily many differently priced components and an arbitrary nonnegative remainder. I use the [earlier entropy bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md) on that remainder only. All earlier repository references are pinned at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`.

## 1. A statement on the table

Work first on $k$ labels with all subsets as columns $B$ and all nonempty subsets as rows $A$. The empty column is $`B=\varnothing`$, which has selector one in the sprint. The extra origin is unnecessary. For each $A$ the required entries of the nonnegative table $T$ are

```math
 T(A,B)=
 \begin{cases}
 1+\delta_A & \lvert A\cap B\rvert=0,\\[0pt]
 \delta_A & \lvert A\cap B\rvert=1,
 \end{cases}
 \qquad 0\le\delta_A\le1.
```

Suppose there is a splitting

```math
 T(A,B)=W(A,B)+\sum_{\ell=1}^L g_{\ell A}(B),
 \qquad W\ge0,\qquad \mathrm{rank}_+(W)\le r.                       \qquad (1)
```

Each $`g=g_{\ell A}`$ is nonnegative on the cube and quadratic in its indicators, with coefficient $`v_{ij}=v_{ji}`$ at the pair $ij$. Constants, linear terms and all coefficients can change freely with the row. Attach nonnegative charges $`a_{\ell A}`$ with $`\sum_\ell a_{\ell A}\le2`$ for each $A$. We require one condition on the pair coefficients.

For each copy $\ell$ and each center $i$, fix a tournament on the other labels. Write $`h\succ_i j`$ if $h$ beats $j$ in this tournament, suppressing $\ell$. Require

```math
 \frac12\sum_i\sum_{h\succ_i j}
           (v_{ij}-v_{ih})_+\le a_{\ell A}.                         \qquad (2)
```

There is one orientation per comparison for **all** rows of that copy. No transitivity is assumed. In particular this does not force any row to use the prescribed signs or magnitudes of the final price.

**Claim.** For sufficiently large $k$, if $`L\le 2^{k/16}`$ then

```math
 \ln r\ \ge\ \frac{49}{1000} k-O(\sqrt{k})
 \quad\text{and hence}\quad r\gt 2^{k/16}.                         \qquad (3)
```

Here $\ln$ is natural. With $`k=\lceil24\log_2 D\rceil`$ both alternatives cross the desired threshold. On $`m=4k`$ labels, it suffices to have the entries for $`(2^m-1)/D`$ successful rows and columns of size at most $k$. The [sprint shattering argument](../../../../SPRINT.md#2-a-sparse-set-of-compatible-columns-would-suffice) gives a $k$-set with every trace. Keep a row for each nonempty trace and just the columns supported on that set. Restriction preserves (1) and drops nonnegative summands in (2). Different groups can be included by zero extension on absent rows and concatenation, provided the total numbers of copies and products are used. All counts refer to the table actually supplied, with no charge for incidences within it.

## 2. Why this applies to reoptimization

Use variables $`y_\ell\in K_\ell`$ in any real polytopes. Impose arbitrary affine equations and $t$ more linear inequalities on these variables and any auxiliary variables. Use any affine output. The prescribed columns must have **one feasible tuple each**. Assume finite supports at the proposed final prices and the stated levels after positive scaling. At each price, separately, take an optimal LP dual, using full descriptions and affine hulls for the $`K_\ell`$. Equivalently one may eliminate any private lift variables first. Each block of its multipliers gives an affine nonnegative function on $`K_\ell`$. It vanishes at a joint maximizer by zero duality gap, so it is the support slack for some price $`w_\ell`$ on $`K_\ell`$. Each extra inequality gives one nonnegative product of the multiplier and its slack on the selected tuples. Equations give zero. This proves the additive decomposition into block slacks and at most $t$ products even for unbounded auxiliary fibers. All terms include the row scaling. The $`w_\ell`$ can differ between blocks, change with the row and be zero. No norm or nondegeneracy condition is imposed.

### A comparison through one point

For one block let its column values have the form

```math
 y_B=y_\varnothing+\sum_{i\in B}u_i+\sum_{\{i,j\}\subseteq B}d_{ij}.
```

Suppose $K$ contains a translate of the Minkowski sum of the following segments **through** $`y_\varnothing`$. For every center $i$ and unordered pair of other labels $`\{j,h\}`$ use

```math
 M_{ijh}[-d_{ij},-d_{ih}],\qquad M_{ijh}\ge1.                      \qquad (4)
```

Fix one decomposition of $`y_\varnothing`$ in this translate. Orient the comparison toward the endpoint with fraction at least half, breaking ties once. For $`g(B)=h_K(w)-w\cdot y_B`$ the pair coefficient is $`v_{ij}=-w\cdot d_{ij}`$. If $`h\succ_i j`$, moving that segment to the better endpoint gains at least $`(v_{ij}-v_{ih})_+/2`$. The movements can all be made simultaneously. This gives (2) with charge $`g(\varnothing)`$. These charges sum to at most $`T(A,\varnothing)\le2`$. Zero directions after projection are allowed.

Thus $`r=t`$ suffices in (1). In particular this covers any intersection of independently translated copies with shared translated outputs. It also covers equations coupling different projections, repeated exposures imposed by equations and any auxiliary lift on those outputs. The $`K_\ell`$ can have completely different presentations, each of arbitrary size. Any change of presentation preserving their **actual sets** preserves this result.

### Moving translations

Alternatively let a block be a whole sum $`K=C+Q`$ and its columns $`c_B+q_B`$, with $`q_B\in Q`$ arbitrary and fixed across rows. Let $`c_B`$ have the quadratic form above with differences $`d_{ij}`$. Assume (4) in $Q$ through $`q_\varnothing`$. At the block price split its support slack exactly into

```math
 g(B)=h_C(w)-w\cdot c_B,\qquad S(B)=h_Q(w)-w\cdot q_B.
```

Use $`S(\varnothing)`$ as the charge in (2), since the same price acts on the comparison segments. Put all of $S$ in $W$. By support duality on $Q$, its width is at most $`\mathrm{xc}(Q)`$ with a fixed preimage per column. Thus in this version take

```math
 r=t+\sum_{\ell\ \mathrm{moving}}\mathrm{xc}(Q_\ell).              \qquad (5)
```

One can use any actual common nonnegative factorization of the residual instead. Formula (5) is a sufficient allowance for separate blocks. It never asserts that multiple uses require different physical inequalities. The two types of blocks may occur together.

### The adverse cases from the previous run

* In a signed coordinate embedding, possibly complemented and with other bits fixed, $`d_{ij}`$ before projection is a signed unit vector on the physical pair. The [signed permutahedron, (1)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/pairs.md#choices-and-costs) contains all comparisons as independent summands. Indeed the diamond with vertices $`\pm d_{ij},\pm d_{ih}`$ is $`[-d_{ij},-d_{ih}]+[0,d_{ij}+d_{ih}]`$. Each pair of incident edges has a unique center. Every point therefore has (4). A primary price constant on the retained columns annihilates each $`d_{ij}`$ by the four-column difference. All these segments survive in the corresponding exposed summand and their images survive projection. A common further addition, including padding, keeps them.
* For simultaneous tightening use the [supplied coupled lift](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual/result.md#2-forcing-all-the-pair-comparisons) with amplitude at least one. In each copy, retain the physical singles as there, choose any common translation and arbitrary preimages and tighten the actual inequalities on the whole chosen list. Each free single still ranges by one on the empty and singleton columns. Since the added part has zero singles, the same range holds on the actual base preimages. The [survival lemma, Sections 2–3](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual/survival.md#2-padding-for-simultaneous-tightening) gives (4) simultaneously through the empty column of the **tightened** body, including after the stated common exposure. It only needs the range, so sparse columns suffice. One can now use different tightened bodies and jointly reoptimize subject to all the conditions above. This use of the earlier author lemma is separate from the table proof.

These two historical obstructions cost $`O(D\log D)`$ extra inequalities in the cited comparisons. For a hypothetical $`a+b=o(D^{3/2})`$, that overhead, or prior padding at $`a+2b`$, preserves the order. For a fixed number of whole copies with $`t=o(D^{3/2})`$, even (5) would be subcubic. The result rules out a universal proof that obtains the required table from this operation on every such presentation without first excluding those pairs by another argument. It supplies no cheap base pair.

## 3. Few rows allow a large decrease in one quadratic part

Take independent row bits of probability $`1/4`$, write $`s=|A|`$ and consider $`s\ge k/5`$. For that row let $B$ include each label outside $A$ independently with probability $`1/3`$, and none in $A$. Use

```math
 D_A f=\mathbb E f(B),\qquad
 H_A f=\frac1s\sum_{i\in A}\mathbb E f(B\cup\{i\}).
```

**Estimate.** For each fixed set of tournaments, the probability that there exists *any* nonnegative quadratic $g$ satisfying (2) with charge $a\ge0$ and

```math
 D_A g-H_A g\gt \frac25 D_A g+\frac{a}{100}                         \qquad (6)
```

on such a row is at most $`2^{-k/10+o(k)}`$. The error is uniform in the tournaments, coefficients and charges.

Assume (6). It forces $`D_A g\gt0`$. Divide both $g$ and $a$ by this mean. Now $`D_A g=1`$ and $`a\lt100`$. Write

```math
 u_i=1-\mathbb E g(B\cup\{i\})\quad(i\in A),
 \qquad I=\{i\in A:u_i\ge 1/8\}.
```

We have $`u_i\le1`$, $`\sum_{i\in A}u_i\gt 2s/5`$ and therefore $`|I|\gt 11s/35`$. Every $`S\subseteq I`$ satisfies

```math
 0\le\mathbb E g(B\cup S)
 =1-\sum_{i\in S}u_i+\sum_{\{i,j\}\subseteq S}v_{ij}.               \qquad (7)
```

Call an edge strong if $`v_{ij}\ge\gamma=1/400`$. Each nine labels in $I$ contain a strong edge, since $`1-9/8+36/400\lt0`$.

### Coefficients leading outside the row

For $`i\in I`$ the function $`F_i(B)=g(B\cup\{i\})-g(B)`$ is affine on the outside bits. Its first absolute moment is at most $`2-u_i\le2`$ by nonnegativity. Its linear coefficients there are exactly $`v_{ih}`$.

Here is a short moment estimate to avoid any bound on the other coefficients. For centered, variance-one Bernoulli coordinates $\chi$ of parameter $`1/3`$, the third moment $c$ has $`c^2=1/2`$ and the fourth is $`3/2`$. Thus for constants $u,v$,

```math
 \mathbb E(u+\chi v)^4
 =u^4+6u^2v^2+4cuv^3+\tfrac32 v^4
 \le (u^2+4v^2)^2.
```

Condition on all but the last bit of an affine $F=u+\chi v$, where $v$ is constant. The triangle inequality in $`L^2`$ gives $`\|F\|_4^2\le\|u\|_4^2+4v^2`$. Induction gives $`\|F\|_4\le2\|F\|_2`$. Hölder's inequality gives $`\|F\|_2^3\le\|F\|_1\|F\|_4^2`$, hence $`\|F_i\|_2\le8`$. Independence yields

```math
 \frac29\sum_{h\notin A} v_{ih}^2
 =\mathrm{Var}(F_i)\le64.                                          \qquad (8)
```

Consequently each $`i\in I`$ has at most $`1152/\gamma^2`$ outside neighbors with $`v_{ih}\ge\gamma/2`$. This bound is absolute. By (2) there are fewer than $`400/\gamma`$ comparisons *in total* in which $`v_{ij}\ge\gamma`$, $`v_{ih}\lt\gamma/2`$ and $`h\succ_i j`$. Each costs at least $`\gamma/4`$.

In particular, for a strong $ij$ with $`i,j\in I`$, the fixed set

```math
 N_{ij}=\{j\}\cup\{h:h\succ_i j\}
```

contains at most $`C=1152/\gamma^2+400/\gamma`$ labels outside $A$. Its definition uses only the tournaments.

### A short list of sets determined before the row

Some union of at most $400$ of these sets contains at least $`s/4`$ labels of $A$ and at most $`400C`$ others. Indeed, while fewer than $`s/4`$ labels of $I$ are covered, the remaining subset $J$ of $I$ has size greater than $`s/20`$. The strong graph on $J$ has independence number at most eight by (7). Its maximum degree $\Delta$ satisfies $`|J|\le 8(\Delta+1)`$ by covering with the closed neighborhoods of a maximal independent set. Pick a center $i$ of maximum degree. Among its $\Delta$ strong neighbors in $J$, some $j$ is beaten by at least $`(\Delta-1)/2`$ others in the tournament at $i$, by counting pairs. Then $`N_{ij}`$ covers at least $`(\Delta+1)/2\gt s/320`$ new labels of $I$. This proves the assertion within the stated number of sets.

There are at most $`(1+k^2)^{400}`$ candidate unions. For any one of size at least $`k/20`$, the chance of missing at most $`400C`$ of its labels is at most

```math
 \sum_{j=0}^{\lfloor400C\rfloor}\binom{k}{j}4^{-k/20+j}
 \le 2^{-k/10+O(\log k)}.
```

The polynomial number of choices proves the estimate. In particular the selection of coefficients after observing the row and both bodies is harmless. No common optimizing price is being assumed.

## 4. The charge on the remainder

With $`L\le2^{k/16}`$, the union bound in Section 3 and concentration of the row size leave a set of row probability $`1-o(1)`$ with $`s\ge k/5`$ on which (6) fails for every part. Write $`m_A=D_A W(A,\cdot)`$, $`h_A=H_A W(A,\cdot)`$. The disjoint and single-hit levels in (1) give

```math
 \begin{aligned}
 m_A-h_A
 &\ge 1-\tfrac25(1+\delta_A-m_A)-\tfrac{2}{100}
 \ge \tfrac{9}{50}+\tfrac25m_A,\\[0pt]
 \tfrac{3}{10}&\le m_A\le2,\qquad
 m_A-h_A\ge \tfrac{49}{100}m_A.                                    \qquad (9)
 \end{aligned}
```

Here $`h_A\ge0`$ and $`m_A\le2`$ since $`0\le W\le T`$. The factor $`1/100`$ in (6) allowed **one** aggregate error of $`2/100`$, even when one component spends all of its charge on one column.

Apply [equations (1)–(2) of the row bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md#result) to $W$ restricted to these rows, with $`P_A`$ the disjoint law above and $`\nu_A`$ its reweighting by $`W(A,B)/m_A`$. That result gives

```math
 r\ge\sum_{A\ \mathrm{retained}}\Pr(A)\exp\left(
 \frac{s}{2}(1-h_A/m_A)
 +\frac34\left(\mathbb E_{\nu_A}|B|-\frac{k-s}{3}\right)
 -D_{\mathrm{KL}}(\nu_A\Vert P_A)\right).                            \qquad (10)
```

For clarity, this use allows arbitrary values at multiple hits and variation among the disjoint entries. The disjoint density is at most $`20/3`$ by (9), so the relative entropy is at most $`\ln(20/3)`$. The absolute deviation of the displayed expectation from $`(k-s)/3`$ is at most $`(20/3)\sqrt{2(k-s)/9}`$ by Cauchy–Schwarz under $`P_A`$. The first term in the exponent is at least $`49k/1000`$. This gives (3), since $`(\ln 2)/16\lt49/1000`$.

## 5. Scope of the obstruction

On the panel in the sprint, a strategy establishing success on the required fraction by the operation of Section 2 would pay the copy costs plus the extra inequalities. For $L$ separately paid positive copies of size $b$ this is $`Lb+t`$, with any independently used negative lifts also charged. The lower bound above concerns even *free* positive copies, given the stated restrictions. With moving columns, a large sum in (5) can leave the bound vacuous. For one fixed copy or constantly many, the negative charge from a hypothetical subcubic pair is still $`o(D^{3/2})`$. Nothing here counts a repeated multiplier as a new physical inequality.

The obstruction persists under unrelated additions, separate factors for the two bodies and any redesign preserving the sets used as intact blocks. In particular if a body contains a Minkowski summand with (4), scaling it up or padding by the positive body preserves comparisons at every point of the relevant sum. A point addition alone has no such comparison premise. No claim is made that a small pair forces that premise.

**The first missing implication** is a way of controlling access to the hidden variables of a fresh lift *before* the blocks are fixed. Simultaneous tightening in the [equal-cost replacement](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual/result.md#3-opposite-prices-through-one-common-winner) can erase the entire comparison family. Also, in a projection losing the relevant singles, the supplied coupled lift need not have the range used above. Arbitrary new columns with unrelated mixed differences can lose (4). Subtracting a support drop from each block's old slacks need not leave nonnegative summands in (1). Thus (3) cannot be applied to an arbitrary reoptimized replacement by citing its old supports. A new lower argument would need to charge that loss of structure using the two original inequality counts.

## Checks and comparison

The [Lean file](Price.lean) checks the fourth-moment inequality, the simultaneous comparison cost given feasibility of the endpoint move, (7) on nine active indices and the aggregation in (9). I also replayed [Corner.lean](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/Corner.lean) for the local entropy charges used in (10). All seven axiom reports with Lean 4.19.0, zero trust and fatal warnings listed only `propext`, `Classical.choice` and `Quot.sound`. The geometric reduction, tournament counting, probability bounds, entropy argument and asymptotic conclusions are hand proofs. No independent review of this ticket is claimed.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-price
u=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Price.lean" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$u/ud-entropy/Corner.lean")
node graph/github_math.cjs "$d/price.md"
node --test graph/test_markdown_math.cjs
```

[Big-picture comparison](../../../../../../PROBES.md#sparse-observations-and-the-price-of-cancellation) uses a sufficient covering condition for intersecting translates. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) compare nested polyhedra with slack rank. [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) give the shifted unique disjointness bound for the specified full levels. Neither of these statements charges just the remainder after removing the blocks in (2). The nonconstant disjoint entries of that remainder are why (10) matters. [Goemans, pp. 2–3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2) is background for the prior permutahedron examples. The new step here is the Section 3 estimate for arbitrary component prices and its use under reoptimization in (1).

I checked the program records, cumulative lexical and semantic search, the offline academic index and a web search on translated intersections, virtual extension complexity and nonnegative rank. The local history index reported staleness, so I read the relevant earlier proofs directly. The academic snapshot covered arXiv release 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 and July 2026 Crossref links with selected updates. Citation and reference checks used `arxiv:1204.0957`, `10.1287/moor.2014.0694`, `10.1007/s00453-016-0132-0` and `10.1109/FOCS.2013.79`. The last had no local match. Older outgoing coverage was sparse and I did not reconcile all editions. Priority is open.
