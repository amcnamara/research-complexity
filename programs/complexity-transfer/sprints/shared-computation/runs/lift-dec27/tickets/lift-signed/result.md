# Signed costs and a reusable proof on the same four-occurrence inputs

**Candidate for the signed obligation.** Two answers to the same cost question are useful. The complete three-component example separates mass from the number of shared states as soon as Index has two addresses. Its pyramid component alone separates even the number of arbitrary field terms at four addresses. In each row below both sides receive exactly the same formula, full inputs and clause labels. Changing rows changes which answers are available.

| Exact cost | Full formula $`F_n`$ | Isolated regular pyramid $`P_n^*`$ |
|---|---|---|
| Variables $N$ | $`\Theta(n^3)`$ | $`\Theta(n^2)`$ |
| Resolution width and number of inferences | $`\le6`$, $`O(n^2)`$ | $`\le6`$, $`O(n^2)`$ |
| Base degree $`d_K`$ | $`\le15`$ | $`\Theta(n)`$ |
| Base support $`S_K`$ | $`O(n^3)`$ | $`2^{\Theta(n)}`$ |
| Base real mass and integer units | $`2^{\Theta(n)}`$ each | $`2^{\Theta(n)}`$ each |
| Lifted field count $`\chi_K`$ | $`O(n^3m^{15})`$ | $`m^{\Theta(n)}`$ for $`m\ge4`$ |
| Lifted real mass $`R_m`$ and integer units $`U_m`$ | $`2^{\Theta(n+\log m)}`$ each | $`m^{\Theta(n)}`$ each |
| Covering rectangle DAG, including sinks | $`O(n^2m^7)`$ | $`O(n^2m^7)`$ |

Use $`n\ge512`$ with growth rates as $`n\to\infty`$, $`m\ge2`$ unless specified, and **any field** $K$. Constants in the growth rates can be taken independent of field and alphabet. At $`m=2,3`$ the field count on $`P_n^*`$ is open here. Even over the reals a bound on absolute mass alone says nothing about the number of terms with unrestricted entries.

## Resources and inputs

* In the base model take a finite identity $`\sum_i c_i 1_{W_i}=1`$ on all assignments. A subcube $`W_i`$ fixes a violation of one named clause and may add literals of either sign on any formula variables. There are no new variables. Remove conflicts and repetitions, collect identical cubes and retain one eligible label. Minimize maximum width $`d_K`$ and nonzero support $`S_K`$ separately over $K$. For real or integer coefficients minimize $`\sum_i |c_i|`$ to define $`L_{\mathbb R}`$ or $`L_{\mathbb Z}`$. The latter counts signed units. Writing the magnitude in binary pays only its bit length.
* Alice has $`a\in[m]^N`$ and Bob has $`b\in(\{0,1\}^m)^N`$, with no restrictions or public coins. Their input lengths with separate address fields are $`N\lceil\log_2 m\rceil`$ and $`Nm`$ bits. A valid output is the index of **any** clause falsified by $`z_i=b_i[a_i]`$. No consistency promise applies to helper coordinates. No addresses accompany the answer.
* A field partition is a pointwise sum of rank-one matrices $`u(a)v(b)`$ equal to one, with a fixed legal answer throughout the support of each term. Minimize their number $`\chi_K`$, permitting overlaps and cancellation. Over the reals $`R_m`$ is the infimum of the sum of maximum absolute entries. For $`U_m`$ use only signed unit indicators of rectangles and minimize their count. Thus $`R_m\le U_m`$ and $`\chi_K\le U_m`$ by mapping the integers into $K$. Both are bounded above by the size of a disjoint monochromatic rectangle partition, itself at most the leaf count of a deterministic protocol tree.
* A binary covering DAG has the entire product at the root, two children whose union covers each internal rectangle, and one valid label on each sink rectangle. Count every distinct node once. The children can overlap or include additional pairs. No additive equality is required.

At $`m=1`$ Bob can select the first violated clause. The sets on which he selects each label give at most $`4N/3`$ disjoint rectangles and a binary tree with at most twice as many nodes.

## One narrow proof on both formulas

Use the [simultaneous construction](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/simultaneous.md) with the exact [split](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/split.md) and [occurrence transformation](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/four.md), as specified and counted in the [regular review](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md). The disjoint count chain, optional link and interval pyramid give $`F_n`$. Take just the last block, including **all** of its private coordinates and clauses, for $`P_n^*`$. In both cases the $`4N/3`$ distinct clauses have three distinct variables each and every variable has four occurrences.

On the pyramid the raw bits represent intervals of $`[1,n]`$. Singletons must be true, each pair of immediate subintervals being true forces the parent true, and the apex must be false. This is the triangle of [the path calculation](paths.md), with intervals decreasing in length down the layers. Use two parity representatives for each raw bit. Forbid each word on pairs giving a raw violation. A two-position word uses both values of a fresh pad. For a six-position word the four blocks have sizes $`2,1,1,2`$. With switches $`s_0=1,s_4=0`$ and three fresh internal switches, the triple at block $j$ fails precisely at a matching block with $`s_{j-1}=1,s_j=0`$.

Each occurrence of a parity coordinate uses a fresh leaf $`p_j`$ in place of its representative $`r_0`$. The construction requires implications around $`r_{j-1}\to p_j\to r_j\to r_{j-1}`$ using a new relay $`r_j`$. Each directed edge uses an enforcer of seven triples on its endpoints and five private variables. Positive fillers complete all occurrences. See the pinned review for the literal lists. For the pyramid write $`H=n(n+1)`$ for the representative count, $`U=n+1`$ for the raw units, $`J=n(n-1)/2`$ for the raw triples, $`Z=2U+24J`$ for pads and switches, and $`D=8U+48J`$ for leaves. The resulting size and number of inferences in the [fixed trace](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/resolution.py) are

```math
N_P=21H+11Z+37D,\qquad T=23D-2H+2U+42J+3. \qquad (1)
```

For clarity, in this trace each edge takes five resolutions on its enforcer to force the private truth bit and one more for the implication. Each triangle takes those eighteen resolutions and four joins to keep both directions to the representative for the leaf and relay, saving two joins on the first triangle per representative. One resolution replaces each leaf in a split clause by its representative. Eliminate a pad once per padded word and three switches per long word. This costs $`2U+24J`$. For each of two forbidden parent pairs per internal rule, eliminate one child pair twice and the other once. Each pair takes three resolutions using the previously forced parity, adding $`18J`$. The apex contradiction takes three more. The largest restored word has six literals, the inferences never exceed this width, and no weakening is used. This proof applies irrespective of any inconsistent copies, switches, enforcers or fillers. The other components need no inspection.

Now apply the [opening simulation](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/BASELINE.md) on the full product. The pruned binary proof has at most $`T+1`$ used axioms by counting edges of its connected underlying graph. At each clause keep one entry per address tuple on its variables. The rectangle fixes these addresses and their falsifying table bits. Start at the empty clause. For a resolution, split the pivot address by $`m-1`$ binary Alice nodes and test its selected bit at one Bob node per address. These $`2m-1`$ nodes **include** the entry. The zero branch enters the premise containing the positive pivot, the one branch its opposite. Forget all data outside that premise. Every pair arriving there falsifies it and so does every extra pair in its full entry rectangle. Reuse this entry from every incoming edge. The proof order is acyclic and every used axiom entry labels a genuine violated triple. Thus on either input the total cost is at most

```math
(T+1)m^3+(2m-1)T m^6. \qquad (2)
```

This gives an actual routing graph. Just listing one rectangle per clause and triple of addresses would cover all inputs in $`4Nm^3/3`$ rectangles and leave the routing problem untouched.

## Why the full formula still has small support

The [regular review](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) gives one integer identity using the chain, of degree at most 15, with $`O(n^3)`$ terms and magnitudes at most $`2^n`$ before collecting. The binary proof takes $`O(n^4)`$ bits including names and side terms. Its telescoping copy corrections and partition by the first switch zero handle arbitrary helper values. Apply the unit homomorphism into any field. Vanishing coefficients may be deleted. Split each cube by the addresses of its fixed positions and put the corresponding bit tests on Bob's side. At most $`m^{15}`$ rectangles per term suffice. Each can be specified by the label, at most 15 positions, bits and addresses and the original signed integer. This gives

```math
\chi_K(F_n)\le O(n^3m^{15}),\quad U_m(F_n)\le O(n^3m^{15}2^n),\quad O(n^3m^{15}(n+\log m))\ \text{bits for the binary list}. \qquad (3)
```

The [later real review](https://github.com/amcnamara/research-complexity/blob/9be732e5f333c13f0c58b59e65ed0907d9ecb39b/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-sixteen/review.md) proves $`L_{\mathbb R}(F_n)=2^{\Theta(n)}`$ with no support or degree condition. For $`m\ge6`$ the [general real comparison](descent.md) gives $`R_m(F_n)\ge m^3 L_{\mathbb R}(F_n)`$. For the whole range $`m\ge2`$ the [two-address proof](binary.md) gives $`R_m(F_n)\ge(m/2)^3\exp(\Omega(n))`$ via the raw marginals in the real review and a new choice of switch distribution. This includes the cutoff analysis for terms involving many auxiliary coordinates. Together with (3) these prove the stated rates for $`F_n`$. A polynomial number of real terms at polynomial $m$ requires some entry of exponential magnitude.

Ignoring the first two blocks extends any identity, partition or graph for $`P_n^*`$ to $`F_n`$ without raising cost. Hence the **mass lower bounds** for $`F_n`$ carry over to $`P_n^*`$. The reverse inference for support would be false by (3).

## A literal projection through every helper on the isolated block

The following restriction of $`P_n^*`$ to the raw pyramid preserves each surviving label at **the same alphabet size**. Start with copies and relays equal to the representative, and enforcers and fillers all one. Every edge and filler clause holds. For each parity pair independently choose one of its two positions uniformly to pin, give it a fair bit $c$ and set the other to $`x\oplus c`$ for the corresponding raw truth bit $x$. Pin each pad independently and fairly. For a padded violation the pullback is empty or exactly the raw violation.

For each six-position forbidden word, if a pinned position misses, place a single switch fall at a block with that miss. Prefer the first block, then the last, then the middle pinned position. No triple for this word fails. Otherwise let $`j\in\{2,3\}`$ be the block containing the free middle bit, and let $`A,D'`$ be the indicators of agreement at the first and last blocks. They are literals since the pins match. Put

```math
s_i=A\quad(1\le i\lt j),\qquad s_i=1-D'\quad(j\le i\le3).
```

A fall at either end can only occur at a mismatch. The only possible failure is the triple at $j$. It requires both endpoint matches and the remaining middle match, exactly the raw violation. Every regular coordinate is now constant or one literal in a raw bit.

Thus a base cube pulls back to zero or a cube of no greater width. A surviving label always supplies the corresponding raw rule. On full Index inputs a literal copies its raw address for Alice and copies or complements its whole table for Bob. A constant uses a fixed address and a constant table. These are separate maps and cannot increase rank-one count or maximum entry. The raw degree lower bound $n$ and the field count lower bound of [the path proof](paths.md) therefore hold for $`P_n^*`$. For $`m\ge256`$ the latter is at least $`m^{(n+1)/10-1}/4`$ by the contour bound. The site estimate covers the remaining finite range $`4\le m\lt256`$.

### Support without a degree restriction

First apply just the copy and enforcer restriction, so all cubes are on distinct split positions after collapsing repetitions. A representative depends on the random choices of its single raw name. Assign each switch or pad the raw names of its word, of size at most three. A raw name appears in at most $`2+3\cdot8\cdot3=74`$ such sets, counting the two representatives, at most three rules, at most eight words per rule and at most three switches or one pad per word. Pad coins are private.

Every split position has probability at least $`1/4`$ of being forced to **each** value as a constant. For switches the first pinned endpoint misses with probability $`1/2`$, forcing all zero. The first agrees and the last misses with probability $`1/4`$, forcing all one. This is why the priority of endpoint misses matters. For representatives and pads the assertion follows from their pins. Events for positions with disjoint raw sets are independent. In a width-$`t`$ cube choose a maximal subfamily with disjoint sets, containing at least $`t/222`$ positions. Survival has probability at most $`(3/4)^{t/222}`$, even before checking if remaining literals conflict.

Every projection must leave some term of width at least $n$ by the raw degree witness. A union bound over the pre-projection cubes gives

```math
S_K(P_n^*)\ \ge\ (4/3)^{n/222}. \qquad (4)
```

This adapts the [random pin test](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/split.md) to a one-literal map. No arithmetic with positive probabilities is performed inside $K$.

### The price of high degree over the reals

Take the raw polynomial $P$ of [the path proof, (1)](paths.md) on the $`B=n(n+1)/2`$ false bits. Write $`[B]Q`$ for the coefficient of the full monomial after Boolean multilinear reduction. For a cube $W$ of width $t$ refining a violation,

```math
[B](P1_W)=0\ \text{if }t\lt n,\qquad \left|[B](P1_W)\right|\le 2^t. \qquad (5)
```

Indeed, use $P$ restricted to the violated rule, which has degree at most $`B-n`$ or is zero. For the second estimate fix all the cube positions in $P$ first. The full coefficient equals, up to the sign of the fixed zeros, the coefficient on all free variables in this restriction. Only monomials containing every free variable can contribute, at most $`2^t`$ choices with original coefficients of absolute value at most one.

Now use the lower minimization in [the weighted comparison, (1)](descent.md) for $`P_n^*`$. Apply a fixed literal projection to any minimizing identity. If $t$ denotes its **original** cube widths, (5) and $`[B]P=1`$ imply $`1\le\sum_{t\ge n}|c|2^t`$ with the sum over terms. Thus for $`\rho=\sqrt{(m-1)\lfloor m/2\rfloor\lceil m/2\rceil}/m\ge2`$,

```math
R_m(P_n^*)\ge m^3\rho^{-3}(\rho/2)^n. \qquad (6)
```

For $`m\ge256`$ we have $`\rho/2\ge\sqrt m/5\ge m^{1/5}`$. For the remaining finite range $`2\le m\lt256`$ the lower bound inherited from $`F_n`$ suffices. The same proof on the raw pyramid without projection gives $`R_m(\mathrm{Pyr}_n)\ge(\rho/2)^n`$ for $`\rho\ge2`$, since the price $`m^w\rho^{-w}`$ of a width-$`w`$ label is at least one.

### Upper bounds on arbitrary helpers

Read both representatives per queried raw site in the path descent. This uses at most $`2(2n-1)`$ queries. Once a raw violation is found, read its actual pad or its matching word's switches to select a fall. On representative values the selected triple fails. If it holds on its actual leaves, a leaf differs from its representative. Read its triangles up to this leaf, a constant number since every representative has at most 336 copies. Some directed edge has tail one and head zero. Its private seven clauses cannot all hold, so reading those private bits yields an actual violated input clause. Fillers never need to be assumed correct. The resulting $`O(n)`$ queries give disjoint cubes and, by revealing each queried address and its selected bit, $`(2m)^{O(n)}`$ disjoint rectangles. This proves the claimed upper rates.

## Which conversions fail

At fixed $`m\ge2`$, even allowing a polynomial in the full input length as well as the number of distinct nodes in (2), there is no general conversion to a polynomial bound on base real mass, base signed units, lifted real mass, signed unit rectangles, disjoint rectangle partitions or deterministic tree leaf count. The **same** $`F_n`$ has exponential costs in all those models. This rules out charging a bounded or polynomial amount of these resources per reusable state even after optimizing the target representation. Binary weights and arbitrary field terms escape this example.

On $`P_n^*`$ one cannot even control base field support or $`2^{d_K}`$ by such a polynomial, nor the lifted field count at any fixed $`m\ge4`$. The [grouped comparisons](groups.md) extend the field count obstruction to $`m=2`$ on other bounded-arity families, including a new four-occurrence example. No statement about the binary field count on $`P_n^*`$ follows from that change of formula.

The failures concern polynomial control of the specified **costs**. A bound on their logarithms by a polynomial in graph size, a charge per path, or a theorem with an independent large resolution-width hypothesis remains possible. Nothing here gives a lower bound on unrestricted circuits. See [the comparison and replay](comparison.md) for the field-sensitive theorem, fixed-label directed endpoint protocols, priority limits and verification coverage.
