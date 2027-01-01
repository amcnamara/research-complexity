# A stronger charge for distinct price vertices using binary label colors

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Keep exactly the [direct price, all contacts and one-way scope](contacts.md), [centered simplex faces](parity.md#the-test-faces) and [set of new vertices](boxes.md#result). At counting cost the bound on **distinct** new vertices improves from $`\Omega(N^{22/7}/(\log N)^{1/7})`$ to

```math
                        \Omega(N^{7/2}/\sqrt{\log N}).
```

The proof counts a vertex just once, even if it serves many different tests or lies on a tie. The same improvement holds on every [residual copy in a strict order](link.md#the-residual-copy). There is no bound on how many such vertices can arise per paid inequality.

## Statement

Fix **any** three disjoint banks of $`m=\lfloor N/3\rfloor`$ physical labels. Let $a$ bound the nonnegative rank of the pure negative deficits on these transversal triples and all vertices, for instance by a lift with that many inequalities. Write $`H=H(R)`$. Assume $`a,H=O(N^2\log N)`$. Put $`L=\lceil512\log_2 m\rceil`$ and keep exactly the earlier test faces, with at most $`\lfloor m/L\rfloor`$ far additions. For every distinct new vertex $v$ of a closed winning region lying on some test face, write $`A_v`$ for its unique support of $`k_v\ge2`$ triples. For any such support let $`r_v`$ be the rank over $`\mathbb F_2`$ of the singleton incidence vectors of its triples on the $`3m`$ labels.

Choose $`\rho=1/q`$ with $q$ a power of two so that

```math
      \max\{4\sqrt{H/m^3},m^{-1/2}\}\ \le\ \rho\space
          \lt\ 2\max\{4\sqrt{H/m^3},m^{-1/2}\}.
```

For all sufficiently large sizes,

```math
            \sum_v\rho^{r_v-1}\ \ge\ m^3/512,
     \qquad 2\le r_v\le k_v\le 1+\binom{r_v}2 .                    \qquad (1)
```

Thus the stated count follows even with arbitrary two-atom supports. If there are no two-atom supports in this count, the lower bound becomes $`\Omega(N^4/\log N)`$. Keep also the [earlier weight in the support size](boxes.md#result), which can be stronger at very large supports.

## Four retained triples

As in [the parity comparison](parity.md#which-centers-cannot-join-the-list), call a pair $`(e,y)`$ far if the triples disagree in all three positions. Let $`D_e(y)`$ be the three doubles formed from $e$ by adopting two positions from $y$, and $`S_e(y)`$ the three singles. Call the ordered pair favorable if the sum of pure support heights at $e$ and its doubles is at least that at $y$ and its singles. At least half of all ordered far pairs are favorable, by swapping. A common winner on the first four then wins on the other four too, by equality of the sums of their edge prices.

Give every physical label an independent uniform color in the binary vector space of size $q$. Retain a triple in $X$ when its three colors sum to zero. A prescribed support $`A_v`$ survives with probability $`\rho^{r_v}`$, since in each component the zero sums impose that many independent binary equations. Two different triples have rank two. Four triples consisting of a center and its three doubles have rank **three**. Their sum is zero and any three are independent since summing the first bank entries gives one at every triple. Thus each ordered favorable comparison has its needed four triples retained with probability $`\rho^3`$, without imposing any condition on the other four.

Write $`d=2\rho m`$. With probability $`1-o(\rho^3)`$ each color occurs at most $d$ times in each bank. For one count $Z$, $`\mathbb E2^Z\le\exp(\rho m)`$, so the union bound over $`3q`$ counts suffices since $`\rho m\ge\sqrt m`$. Call these colorings balanced. Let $`W_X`$ count favorable comparisons with their needed four triples in $X$. Then

```math
   \mathbb E[{\bf1}_{\rm balanced} W_X]
       \ \ge\ \rho^3 m^3(m-1)^3/2-o(\rho^3)m^6
       \ \ge\ \rho^3m^6/4 .                                         \qquad (2)
```

For $`e\in X`$, give each replacement value its color plus the old color in its bank, its *difference*. A single is retained just when its difference is zero. A double is retained just when the two differences are equal. Hence the four required triples survive just when all three differences agree. With balanced colors there are at most $`qd^3=8\rho^2m^3`$ possibilities for $y$ per center. Each of the other three slots also participates in at most that many comparisons at a given triple. Indeed interchange the chosen double and the center by flipping those two positions in the box, preserving the set of four, and ignore favorability for this upper bound. Deleting one triple therefore loses at most $`32\rho^2m^3`$ comparisons.

## Keeping the matching argument inside the color classes

Fix any balanced coloring and **any** $`U\subseteq X`$ containing no entire $`A_v`$. For $`e\in U`$ put $`Y_e=\{y:(e,y)\text{ favorable and }D_e(y)\subseteq U\}`$. With

```math
                  p=d^{-2/3}/100
```

at most $`8aL/p`$ such centers have $`|Y_e|\gt2H`$. This is the [strengthened choice argument](boxes.md#preserving-a-chosen-set-of-favorable-comparisons) with the following modification. We detail the probability step because taking an independent sample at the old rate and losing a further factor $`1/\rho`$ would be too expensive.

Include each member of $X$ in a new sample independently with probability $p$. For each retained center the sampled doubles have edges only between replacement values with equal differences. For each pair of banks and each difference, their number is at most $`8pd^2`$ with high probability simultaneously over all centers. Indeed the mean is at most $`pd^2`$ and the same exponential-moment bound as above gives failure at most $`\exp(-(8\log 2-1)pd^2)`$ per choice, against polynomially many choices. Here $`\log`$ denotes the natural logarithm. This estimate also bounds the old edges in every induced subgraph.

Fix a matching $I$ of $u\ge L$ triples in $X$, a center $`e\in I`$ and a proposed old matching $F$ far from $e$ with $`|F|+1\le u/L`$. Expose the singles on the selected values of $F$ and the sampled doubles between those values. Require the old matching to be admissible as in [the first proof](parity.md#a-sparse-set-permitting-simultaneous-choices), and the exposed sampled edges to obey the displayed block bounds. At least $`3u/4`$ candidates in $I$ remain outside $e$ and all selected values. For one candidate, failure has conditional probability at most

```math
                   3p+(24pd^2+6d)p^2\le 1/64 .                       \qquad (3)
```

Indeed each selected new single costs at most $p$. A spurious triangle with one new value would need two fresh edges, so the two old values must both have its difference. In their block there are at most $`8pd^2`$ sampled edges and at most $d$ intended matching edges. There are three choices of new position. With two new values the old one must have their common difference, costing at most $d$ choices in each of three positions, again with two fresh edges. Three new values give the intended triangle. The equal-difference requirement applies to sampled edges only. In particular no assumption on the colors at the ends of an intended edge has been used. Formula (3) follows from $`p^3d^2=10^{-6}`$, $`p^2d\le10^{-4}`$ and $`p\to0`$.

The fresh entries used by different candidates are disjoint. Fewer than $`u/4`$ valid choices requires at least $`u/2`$ failures and has probability at most $`2^{-2u}`$. Sum over at most $`m^{3u/L+1}`$ possible old matchings. The failure event at one center, intersected with its block bounds, has probability at most $`2^{-u}`$ and reads only sample entries sharing a position with the center. No conditioning on $I$ being sampled or on unseen block bounds is used. Each independent sample entry affects at most three such events in a matching. By [the read-three bound](boxes.md#formal-check-of-the-overlapping-events), summing $`2^{-uL/3}m^{3u}2^u`$ over $`u\ge L`$ suffices. Thus simultaneously in all matchings, fewer than $L$ centers fail the required choice property with high probability.

If more than $`8aL/p`$ centers had $`|Y_e|\gt2H`$, the sample can also include more than $`4aL`$ of them, by the variance bound. For $`a=0`$ every pure row wins everywhere, so the claim is automatic. In each nonnegative factor support restricted to sampled members of $U$, the centers isolated from their neighbors form a matching. Delete the fewer than $L$ exceptions per matching, or all if it is smaller. Charge the remaining centers the reciprocal matching size in each such matching. The total is at most $a$. There is a remaining sampled center $e$ with total charge at most $`1/L`$. As in [the original hit proof](parity.md#hitting-all-possible-lift-supports), its isolating matchings in increasing size have $`u_i\ge iL`$. Add a valid choice from each. Among the at least $`u_i/4`$ choices take one meeting at most $`12|Y_e|/u_i`$ of the favorable comparisons, possible since each comparison meets at most three members of that matching at its far endpoint. In total at most $`12|Y_e|/L`$ comparisons are lost. More than $H$ remain.

This produces a test simplex whose subface on $U$ contains every necessary support hit, including every sampled neighbor of $e$ in $U$, and every double of each surviving comparison. The subface is nonempty and has a common winner, since it contains no new price vertex by the assumption on $U$. At any common winning vertex nonnegativity forces zero deficit at $e$ by the hits. Hence all surviving far endpoints win there too, giving more than $H$ patterns with one positive bit per label. This proves the asserted bound on centers.

## Counting distinct supports with multiplicity only for distinct vertices

From each balanced $X$ remove at most one triple per fully retained $`A_v`$ to obtain an admissible $U$ as above. Even if all the same triples serve many tests, it is enough to process each **vertex** once. For the surviving comparisons use $`2H`$ per ordinary center and $`8\rho^2m^3`$ per exceptional one. For the losses use the bound per deletion. In expectation, $`\mathbb E|X|=\rho m^3`$ and the expected number of fully retained supports counted by vertex is $`\sum_v\rho^{r_v}`$. Thus (2) implies

```math
   \tfrac14\rho^3m^6\le
         2H\rho m^3+64\rho^2m^3aL/p
                         +32\rho^2m^3\sum_v\rho^{r_v}.
```

Divide by $`\rho^3m^6`$. The first term is at most $`1/8`$ and the second is $`O((\log m)^2/(\rho m)^{1/3})=o(1)`$, hence at most $`1/16`$ for large sizes. This gives the first assertion of (1).

For its rank assertion, the edge columns of the test face are independent also over $`\mathbb F_2`$. The center, singles and doubles have private pairs at doubles and then private singleton readings at singles, with singleton readings obtained by summing pairs to one other bank. The center is nonzero. The added far columns each have a distinct omitted single in their expansion by the parity identity, with unit coefficient in this field. A subset remains independent. On the singleton columns of the support all label readings are linear forms in $`r_v`$ coordinates. One coordinate can be taken constant one by summing a bank. Each pair reading is a product of two linear forms, hence in the span of the constant, the $`r_v-1`$ other coordinates and their distinct pair products, since squaring a bit fixes it. Thus $`k_v\le1+\binom{r_v}2`$. This also gives $`r_v\ge2`$.

## Transfer and checks

In [the residual calculation](link.md#the-residual-copy) take three banks of $b$ bits, $`b=\Theta(N)`$, after forming a generic positive tight face for any two-sided labeling. Use just those $`3b`$ representatives in (1), replacing $m$ by $b$, with the original upper bounds on cost and contacts. This applies to the entire affine copy with fixed singles inside one strict order. The binary rank is intrinsic to the unique support of each residual price, unchanged by orientation. Therefore the [signed incidence count](link.md#oriented-and-physical-incidence-charges) gives

```math
      \sum_{A\in\mathcal A}2^{-d(A)}\rho^{r(A)-1}\ge b^3/512
```

with $`d(A)`$ the number of incident bits minus the number of their components and $`r(A)`$ the binary rank of the support on those bits. For the physical incidence count with $`b=\lfloor N/6\rfloor`$, each assignment now needs at least $`b^3/(512\rho)`$ different full vertices. With $`\nu(z)`$ the largest number of disjoint atoms in a representation of full price $z$, the same slot estimate proves

```math
       \sum_{z\in\mathcal Z}4^{-\min(\nu(z),\lfloor N/12\rfloor)}
              =\Omega(N^{7/2}/\sqrt{\log N}).
```

[Colors.lean](Colors.lean) verifies the equal-difference condition, gives a bijection from three free colors to all retained six-label colorings, counts them and checks (3) and the last normalized inequality. Lean 4.19 at trust zero with warnings as errors reports `propext` alone for the first two identities and only `propext`, `Classical.choice` and `Quot.sound` for the other checks. [ReadThree.lean](ReadThree.lean) checks the overlap bound. [colors.py](colors.py) checks all 256 supports of a two-by-two-by-two box at color space sizes 2, 4 and 8 with exact frequencies, including the rank claim for the 255 edge-independent subsets. It also checks all 512 two-color assignments on three labels per bank for the deletion multiplicity and 512 local color compatibility cases for spurious triangles. Reproduce as in [contacts](contacts.md#evidence-and-scope). The probabilistic estimates, rank proof, geometry and applications remain hand arguments.

The comparison uses the sources and limitations of [the parity argument](parity.md#checks-priority-and-boundary-of-the-result). The binary incidence count is elementary. Additional local checks on the tripartite configuration and rank returned no matching result in the semantic shortlist and no exact title match for the combined Pasch configuration and rank terms in the partial snapshots. Priority remains open. The improvement lies in retaining whole comparisons more often while still allowing the simultaneous matching choices inside the retained set. The first missing implication remains a bound on reuse of lift inequalities across these changes of winner. No unrestricted lower bound for the joint cost follows here.
