# One decision under either affine dimension bound

**Confirmed for the physical vertices.** For the fixed ordered split family the same circuit accepts every $U$ word and rejects every $`V\setminus Z`$ word, every negative with an empty list and every other negative with $`\min(E_+,E_-)\le\lfloor P/w\rfloor`$. It uses $`O(P^{7/2})`$ physical gates and at most $`\ell-\log_2 w+O(1)`$ NOTs. The constants are independent of $w$. I can take $c=1$ by giving the regional tests their own smaller window width while sharing the selector. This is a restricted guarantee. Negatives in $Y$ with both excesses large and nonempty lists remain unrestricted.

I reviewed the first physical case in [the parent statement](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/result.md#what-the-circuit-decides), with [excess codimension](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/deficit.md) and [excess dimension](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/dual.md), at `19bde25d69ca3e17ee773ff0bf6461c13b6c589d`. The pin covers sixteen files and [the result](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-hidden-slopes.json). I give no verdict on the socket, placement, bank or lower-bound claims. Earlier reviews exposed me to the projected outputs, affine feasibility, dimension counts, score and control arguments, selector constructions and related reports. I froze tests of mixed local dimensions, sublists, boundary conditions, both clipping endpoints and the cost of one physical output before opening this proof.

## What suffices

Keep the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including constants, labels, link trees, requests, matching and the charge at the first core vertex. Assume induced packing, Index lifting at $`q=2^{32784}`$ and connected rational Tseitin degree as stated. The construction uses the supplied graph and fixed catalogue. It draws no lower-bound inference from these premises.

Write $P=16v$, $`\ell=\log_2 P`$. At a vertex $u$ the four incident edge bits form a star. For a nonempty enabled list use its binary affine hull $`A_u=a_u+D_u`$ of dimension $`j_u`$. Write $H$ for feasibility of all these hulls on **one** assignment of edge bits, with any empty list giving zero.

A coherent row remains feasible under additions. A covering two-entry table on each edge is affine in its address bit. Its local charge equation therefore holds on the entire hull of any nonempty sublist. At a common assignment these equations sum to zero on the edges and one on the charges. Thus $H=1$ on $U$ and $H=0$ on $V$, even with correlated sublists.

For the [fixed regional pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#what-the-raw-ports-certify), $`H\Rightarrow F_+`$ by restriction. Also $`F_-\Rightarrow H`$. Choose one internal response per vertex, extend it by zero and sum them. At each vertex the sum adds directions to its own chosen point. Empty lists preclude that point. In particular $`F_-=0`$ on $V$, so $`F_+=0`$ on $`V\setminus Z`$.

For nonempty lists put $`M=\lfloor P/w\rfloor`$. I use two branches, each returning $H$ in its exact range and one otherwise. The ranges include respectively

```math
 E_+=\sum_u(3-j_u)_+\le M,\qquad
 E_-=\sum_u(j_u-1)_+\le M,
 \qquad z_+=\max(0,z).
```

AND the two answers with nonemptiness at every vertex and $`F_+`$. This one bit suffices. The parent's additional OR with $`F_-`$ is also safe by the same implications. No residual membership input or test of the promise is required.

## Identify the unresolved components

Use one construction twice. For the plus branch put $`C_u=D_u`$ and use enabled ports. For the minus branch put $`C_u=D_u^\perp`$ and work temporarily on absent ports. The conversion back to raw inputs is priced below. In either case use

```math
 e_u=(3-\dim C_u)_+,\qquad E=\sum_u e_u.
```

Thus $E$ equals the corresponding excess. A vertex is exceptional just when $`e_u\gt0`$. All membership tests in $`C_u`$ are increasing in the working ports. On the plus side take spans of pairwise differences. On the minus side a slope is legal when its parity is constant on the list. For a specified parity bit demand absence of all violating tuples. The two possible parity bits are exclusive for any legal slope on nonempty lists. All tables here have constant size. One may use zero directions for empty lists on the plus side and allow all slopes on the temporary minus side. A final positive nonemptiness test overrides the answers there.

Make one node per physical edge coordinate and a ground node. At each site join a coordinate to ground for a unit in $`C_u`$ and join two coordinates for their pair in $`C_u`$. Connectivity is increasing. On an ungrounded component every ordinary incidence at coordinate $i$ comes from a **unique** hyperplane

```math
 H_S=\{z:\sum_{j\in S}z_j=0\},\qquad i\in S.
```

Indeed full space grounds everything. For a hyperplane the coordinates outside its support are grounded and any two inside are joined. The nonempty support is unique over the binary field. This includes a support of size one.

At each endpoint $u$ of $i$ offer every support $`S\ni i`$ with $`H_S\subseteq C_u`$, an increasing test. On an ungrounded start there is exactly the preceding offer at an ordinary endpoint and no offer at an exception. Start all $`s_i`$ at one. A new bit is one if ground is reachable or **each** endpoint offers some support all of whose bits were one. This uses only positive gates. On ungrounded components after $n+1$ rounds a bit survives exactly when all endpoints at distance at most $n$ are ordinary. For the induction the unique offer lists precisely the coordinate itself and its neighbors at that endpoint. After as many rounds as coordinates, precisely the grounded components and those touching no exception survive. [Peeling.lean](Peeling.lean) proves monotonicity and this distance invariant from the offer and adjacency conditions.

Order the coordinates. Set $`b_i=s_i\lor\bigvee_{k\lt i}[k\sim i]`$, using ordinary connectivity. Each removed component has one zero bit at its least coordinate. Call that coordinate a representative. The number $t$ of such components is at most $4E$ since disjoint components require distinct exceptional incidences.

Take the $`b_i`$ and the three unary cuts of $`\min(3,\dim C_u)`$ per site. Their sum $N$ out of $B$ bits satisfies $`B-N=E+t`$. Let

```math
 K=5M,\qquad R=\max(0,K+1-(B-N)).
```

This has increasing lower cuts, with out-of-range thresholds hardwired. If $`E\le M`$ then $`R\ge1`$, **including equality at the cutoff**. At any positive rank the exact sum is $`N=B-K-1+R`$. For each unary bit, the threshold at $N$ on the sum omitting that bit returns its complement. Build the omitted threshold arrays once and use the rank flags to select entries. Thus both signs are available for exceptional status, exceptional dimensions and representative flags. High ranks that are impossible need no special case.

On each exception a candidate space of known dimension is certified by inclusion of all its points. This uniquely decodes $`C_u`$. On the plus side one also decodes the affine translate using membership in the enabled affine hull. On the minus side the legal slopes and their constant bits specify all affine equations. Mask these lookups by exception status, with a fixed inactive option. A unique true option supplies each complement by OR of the others. Similarly every coordinate has exactly one true flag among $`s_i`$ and connectivity to each flagged representative. This recovers both signs of component membership where required, without complementing all the reachability gates.

## Excess codimension

Choose one point of each hull and sum its embedded incidence vector over all sites. The sum $x$ records endpoint disagreements. A unit or pair move at its originating site stays in that hull. Their span is exactly the vectors with even sum on every ungrounded component. To check sufficiency, route each one to its component representative or ground. Interior occurrences cancel, the free ground coordinate disappears and the non-ground terminals have even multiplicity. Each move preserves the required parities. [Components.lean](Components.lean) proves this span criterion over $`\mathbb F_2`$ using the map summing coordinates at their terminals. Therefore $H$ holds exactly when the points can be chosen so all the required parities vanish.

At a full or hyperplane site every direction is a sum of these short moves. Outside a hyperplane support use units and inside it pair the ones. Thus the contribution to each ungrounded component is fixed for every local point. For a component with a remaining representative, its membership masks are already signed. For a component missing all exceptions, one more positive calculation is necessary.

For each target $j$ initialize $`N^0_{ij}=[i\ne j]`$. Retain a bit in the next round only if it is already one and both endpoints of $i$ offer a support whose bits for target $j$ are all one. From a start on an ungrounded component missing all exceptions this computes absence of a path of length at most the round number. Every offer there stays in the same component. This gives exact membership masks by combining the result after linearly many rounds with ordinary reachability. For each start require reachability of ground, reachability of a flagged representative, or even parity by these masks. The first two options protect all starts where the masks can be unreliable.

For a known component mask, enumerate at each ordinary vertex the enabled tuples and their parities on that mask. The two possible parity flags are complementary since the contribution is fixed and lists are nonempty. Add the contributions using both signs of XOR. At each exceptional vertex use **one common tuple of unknown bits**, imposing the decoded affine equations. For each representative require even total of these exceptional incidences and the fixed ordinary contributions. Pad unused variables and equations to the fixed graph. This single system and the preceding parity tests give exactly the span criterion.

**Adverse case.** On the complete graph on five vertices let the central list be $`\{0000,1111\}`$. Each neighbor constrains just its edge to the center, the four prescribed bits being $0,0,0,1$. Each component individually admits the required bit, but the central hull cannot supply all four together. Here $E_+=2$ and there are four representatives. Solving their equations independently would accept a failure.

## Excess dimension

I checked the signed calculation through actual edge values. On the temporary absent ports label every unit or pair edge by the constant bit of the corresponding equation. Ground has value zero. Lift every node to two copies and transport a bit across an edge by XOR with its label. Positive reachability between copies detects both possible path parities. Keep parallel edges. A path from either copy to its opposite is an odd closed walk and forces failure.

Otherwise choose ground as terminal of its component and the flagged representatives on the removed components. In the proof only, choose arbitrary terminals in other components. For every coordinate $i$ let $`r(i)`$ be its terminal and $`p_i`$ the path parity to it. Path reversal makes this parity unique. Every assignment satisfying the short equations has exactly the form

```math
 x_i=y_{r(i)}+p_i,\qquad y_{\rm ground}=0.
```

Conversely every choice of terminal bits with that ground value satisfies all short equations, by closing each edge with the two terminal paths. [Propagation.lean](Propagation.lean) proves this equivalence in the presence of arbitrary simultaneous extra constraints.

At an ordinary vertex the hull is a singleton or a line. A singleton fixes all coordinates. For two points, fix the coordinates they share. Once one differing coordinate is chosen, its parity equations with every other differing coordinate force the same point throughout. Thus the short equations already impose the whole ordinary hull, also proved in [Propagation.lean](Propagation.lean).

Only exceptional coordinates require terminal data in the circuit. Each reaches exactly one of ground and the flagged representatives. Both signs of its path parity are obtained by OR over these possible terminals on each sheet when there is no odd walk. For each exceptional site substitute the displayed expression into all its decoded affine equations, cancelling repeated terminal variables modulo two. Solve for one bit per free terminal in a single padded system. Components missing exceptions need no variables. On the temporary side return **failure** when there is an odd walk or that system is inconsistent. Any ambiguous computation in the odd case is harmless.

This also verifies the [pinned slope test](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/dual.md#decode-only-the-exceptional-sites). A combination of exceptional equations with cancelling terminal coefficients and adjusted right side one is exactly an inconsistency certificate for the substituted system. At a vertex these combinations range over all legal slopes, since their contributions are linear. The coefficients at ungrounded terminals give the even-incidence conditions. The adjustment to the right side is exactly the sum of the selected incidence path parities. This proves both implications by binary elimination, including when more than one incident coordinate reaches the same terminal.

**Sign test.** In the five-vertex graph let the center require even parity. Fix all other stars by singletons agreeing on their mutual edges and forcing exactly one incident one at the center. There is no odd short walk. The center's equation fails only after accounting for the path labels. Ignoring them returns the wrong bit.

## One selector and the full price

On enabled inputs use the plus rank $`R_+`$ directly. For the minus calculation the physical increasing rank is $`K+1-R_-`$, where $`R_-`$ is computed conceptually on absent bits. For physical lower cut $j$ take the De Morgan dual of temporary lower cut $`K+2-j`$. Swapping AND with OR and exchanging constants computes exactly this on the enabled wires. Dualize the temporary positive failure circuit as well. At its rank inputs provide the complements of the exact temporary rank flags by OR of the other flags, reversing the indices. At rank zero take temporary default zero and plus default one. Both physical answers then default to one. Raw complements are never supplied. Both signs of each internal Boolean calculation are propagated from the decoded signs by De Morgan, swapping wires for inversion.

The fixed [regional catalogue](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#cover-all-regions-without-determining-the-partition) has at most $`P^{5/4}`$ regions with at most $`H_0\ell`$ ports each. Use its original regions. The local feasibility test is increasing, and an ordinary circuit costs $`O((1+\ell)^3)`$ by listing local affine equations and eliminating. I checked the [regional implementation](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#paying-for-the-two-outputs-together) at the point where its rank is read.

Take a fixed $`0\lt\gamma\lt H_0/2`$ with $`\gamma\log_2(eH_0/\gamma)\lt1/2`$, and put $`b=\lfloor\gamma\ell\rfloor`$. For a local test $f$ on ports $I$ compute positive unary cuts of $`|x_I|+bf(x_I)`$. At cut $j$ and a set of $d$ cleared positions use the weight of the remaining positions. Return zero below $j-b$ and one at or above $j-d$. Between those bounds simulate $f$ on the cleared input with each live negative literal replaced by the result clearing that position too. At $d=b$ use just the lower threshold. On a true input in the interval, deleting an absent bit leaves a true child or reaches its upper guard. On a false input deleting a present bit preserves falsity and stays below the shortened upper guard. Thus the rails suffice in both directions by induction and monotonicity.

Share by cleared set. There are at most $`\sum_{d=0}^b\binom{\lceil H_0\ell\rceil}d\le P^{1/2}`$ sets eventually by the binomial estimate with strict slack. All local cuts cost $`O((1+\ell)^4 P^{1/2})`$ gates per test. Append exterior ports once each to that test's count. Updating each cut by OR with the AND of the next bit and the preceding lower cut costs $`O(P^2)`$ in total per test. The resulting count is $`|x|+bf(x_I)`$. At the exact raw rank $`R_0=\lfloor |x|/b\rfloor`$ its cut at $`(R_0+1)b`$ is exactly $f$.

Use the single increasing sum

```math
 S=R_0+R_++(K+1-R_-),\qquad
 S_{\max}=\lfloor P/b\rfloor+2(K+1).
```

Construct lower cuts of sums by OR over all splits of each threshold. A padded binary search uses one NOT per level. Mask each upper-half comparison by its parent flag and OR them. The unique active parent makes this the correct bit. Mask its value and its single shared complement by each parent to activate the children. At an exact sum flag for $i+j$, conjoin lower cuts at $i,j$ of the two children. Both lower bounds must be tight. OR by child index to recover its flags. Recurse down the two additions. All sum tables and decoders together cost $`O(P^2)`$. For $`1\le w\le\ell`$ the only NOT count is therefore

```math
 \lceil\log_2(S_{\max}+1)\rceil
 \le \ell-\log_2 w+O(1).
```

Connectivity on one or two sheets uses cubic Boolean transitive closure. The two positive iterations cost at most cubic size by bounded degree and linearly many rounds. Omission tables for linearly many flags, representative routing with both signs, and both parity calculations fit $`O(P^3)`$. Each padded system has $O(P)$ rows and columns. For example, cancel an incoming row against stored pivots in column order, storing it at the first unoccupied leading position. Each slot costs linear size for updates and routing, including the augmented column. Thus each elimination costs $`O(P^3)`$. Each branch builds just one such circuit across all ranks. The regional part fits $`O(P^{7/2})`$ even using $`P^{3/2}`$ local tests. This includes the conjunctions and final output. Count each physical binary AND, OR and unary NOT once. Constants, inputs, wires, fan-out and depth are free. The deterministic nonuniform construction fits $`P^8`$ eventually with zero error on all required words, uniformly also for slowly growing $w$.

## Verification and attribution

Run `python3 -B verify.py` in this directory. The [driver](verify.py) uses Lean 4.19.0 with `--trust=0` and warnings fatal, with sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It extracts the assigned checks from the pin. Once the result is present it also verifies all seventeen digests.

* The nine printed results in [Components.lean](Components.lean), [Peeling.lean](Peeling.lean) and [Propagation.lean](Propagation.lean) use at most `propext`, `Classical.choice` and `Quot.sound`. The same holds for the four printed results in the pinned [Selector.lean](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/Selector.lean), including the sum split, omission and nonreachability lemmas. The local identification of offers, decoding, combination with regional predicates and physical costs remain hand arguments.
* [Independent finite checks](check.py) compared both branch calculations with direct enumeration of edge assignments. They covered all 94,249 pairs of affine spaces on four shared bits, all 3,125 dimension profiles on the five-vertex complete graph with a sampled affine basis for each site, five targeted cases and 500 examples from each closure with a singleton charge. All agreed. On the parallel-edge instances, allowing separate local choices per parity check would give 11,472 false positives. Omitting the path signs changes 34,355 answers. The code also checks 4,860 selector triples, the clipped defaults and recovery of omitted bits. These are degree-four controls, with no claim to reproduce the large host geometrically.
* Replaying the physical trials of [deficit.py](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/deficit.py) gave 9,500 one-port changes, 18,878 nonempty words and 49 ungrounded starts without exceptions. This excludes the additional socket experiment in the parent's combined count. [dual.py](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/dual.py) gave 7,601 words, 4,215 odd-walk detections and 153 further inconsistencies. The independent terminal calculation checks the latter mechanism from the assignment side.

[Harary's balance criterion](https://doi.org/10.1307/mmj/1028989917), checked via [Zaslavsky, Theorem 2.1 and the proof in Section 2.2](https://arxiv.org/pdf/1303.2770#page=5), explains the two path parities and switching by vertex bits. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) treats intervals for monotone targets with a width-dependent cost. Here the regional width is paid on logarithmic supports. The new accounting to check was the positive detection of unresolved components and shared selection of the two oppositely oriented ranks with the raw bin. The signed graph theorem alone gives no such circuit price.

I checked the program and historical semantic indexes for affine dimensions, rank selection, shared inversion and parity reachability, including the [earlier cap review](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) and [sharing across matching decisions](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/branches/sharing-negations-across-promised-matching-decisions.md). I also searched external literature and the academic graph in both citation directions for [Markov](https://doi.org/10.1145/320941.320945), [Fischer](https://doi.org/10.1007/3-540-07407-4_9), Harary, and the preprint and DOI identifiers for Zaslavsky and Kardeş. Coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv through July, arXiv metadata through 25 December and selected OpenAlex additions through 26 December. The local index flagged stale entries. The older original texts were incompletely accessible, Harary lacked an identifier match and the two preprints lacked S2AG matches. Priority remains open.
