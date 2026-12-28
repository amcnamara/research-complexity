# Local selection fails near balanced digit rows

CLOCK · Realization · [Floor examples](patches.py)

**A fixed local filter cannot select the floor witness uniquely on arbitrarily large squares.** In fact it must retain exponentially many arrays on those squares. This remains true if it selects any array sufficiently close in digit entries to rows with balanced interval sums. All replacements can keep the same indexed path, terminal fields, boundary data and even the multiplicities of the tested local patterns.

## Precise range

Take the original [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) and the [one-isolate path convention](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). The side is $w$. Index from zero. In each row $t$ the digit $`u_{t,i}`$ is between one and six, $`(p_t,q_t)`$ is either $`(2,1)`$ or $`(1,3)`$, and the two carries in a cell are $`C_{t,i},C_{t,i+1}\in\{-1,0,1,2\}`$. The interior equations are

```math
p_t u_{t,i}-q_t u_{t+1,i}=C_{t,i+1}-C_{t,i}.
\qquad (1)
```

The two ends need not agree. The final digits still enter (1) from the preceding row, while the last pair and carries are free. Include all fields in each local observation. A filter uses fixed tests of directed walks of bounded extent at cells, including prefixes and coincidences, with no extra tracks. Allow even a test of the histogram of these neighborhoods. Write $`R\ge1`$ for a fixed bound on coordinate excursions, large enough to include the original tests.

A digit row is **balanced** if sums on intervals of the same length differ by at most one. This is separate from the balance condition on successful vertices. Consecutive differences of $`\lfloor i x+\beta\rfloor`$ are balanced for any slope and intercept. In particular this covers the [original floor witness](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) even if a filter prescribes different phases or fixes every boundary carry. Forcing pointwise scaling without carries already fails on the slope $`4/3`$ followed by two doublings. A digit two would become eight.

**Claim.** There is $`\delta_R\gt0`$ such that for all sufficiently large sides, if a surviving legal array differs in fewer than $`\delta_R w^2`$ digit positions from a table with balanced rows, the same path has at least $`2^{\delta_R w^2}`$ surviving legal arrays. The comparison table need not satisfy (1). The exponent concerns the number of choices. It gives no lower bound on the time to compute that number.

## A recurring pair inside one box

Fix $`K=2R+2`$. In every sufficiently large square box with balanced digit rows and the original rules internally, there are two disjoint horizontally translated rectangles, in the same band of rows, with identical letters on their inner collars of thickness $K$ and different digits inside. Here letters include the pair and **both** carries. Only these auxiliary fields are considered for now. We can insist on an outside margin of one cell.

Suppose instead there were counterexamples of unbounded size. Center and extract a subsequence constant on each fixed window in turn. In the resulting plane the row conditions and interior rules hold. There is no such pair, since each instance lies in a finite window. This absence also holds in every limit of translates.

For each bi-infinite row there is a slope $`x_t\in[1,6]`$ such that a block of length $l$ and sum $S$ satisfies $`|S-lx_t|\le1`$. Indeed tile a long prefix with blocks of length $l$ and a short remainder. The lower and upper limits of the prefix averages lie between the minimum and maximum such block averages, at most $`1/l`$ apart. Let $l$ grow for existence, then use each fixed $l$ for the bound. This estimate also makes slopes continuous under convergence on finite windows.

Summing (1) and dividing by the length gives $`q_t x_{t+1}=p_t x_t`$. Modulo one, $`\log_6 x_t`$ advances by $`\log_6 2`$, irrational by unique prime factorization. Hence vertical translations have a limit with any chosen irrational central slope $`x\in(1,6)`$. Here and below we use density of irrational rotations, which follows by taking multiples with arbitrarily small nonzero displacement by pigeonholing, then iterating that small step. Pass to this limit. Every slope is now irrational, of the form $`x_t=r_t x`$ with rational $`1/6\le r_t\le6`$.

Take the integer prefixes $`P_t(i)`$ on the whole line with $`P_t(0)=0`$ and consecutive differences $`u_{t,i}`$. The errors $`P_t(i)-i x_t`$ have diameter at most one by the block estimate. Taking their supremum $`\beta_t`$ gives

```math
P_t(i)=\lfloor i x_t+\beta_t\rfloor,\qquad
C_{t,i}=p_tP_t(i)-q_tP_{t+1}(i)+\gamma_t.
\qquad (2)
```

The first equality can fail at one index per row, where the argument is integral and the error attains $`\beta_t-1`$. Two such indices would imply rational slope. The second equality always holds by (1), with $`\gamma_t=C_{t,0}`$.

Consider prefix rows $`-H\le t\le H`$. Let $`b_t`$ be the reduced denominator of $`r_t`$ and $M$ their least common multiple. Horizontal shifts $n$ give dense phases $`z=nx\bmod M`$. Up to adding a row constant, the shifted prefixes at offsets $s$ are

```math
\lfloor r_t z+s x_t+\beta_t\rfloor.
\qquad (3)
```

Indeed a lift of the phase differs from $nx$ by an integer multiple of $M$. The resulting additions cancel in all digit differences and in (2) since $`p_t r_t=q_t r_{t+1}`$. For any finite window we can avoid all exceptional indices by taking large shifts.

Move the phase across $`z_0=k-\beta_0`$, choosing $k$ among $`0,\ldots,M-1`$. The central prefix at offset zero jumps by one. In a given row, among **all** integer offsets and all choices of $k$, at most one offset can have an integral argument at the crossing. Subtraction for distinct offsets would make a nonzero integer multiple of $`x_t`$ rational. For that offset, a tie is possible only in a single residue class of $k$ modulo $`b_t`$.

The denominators grow exponentially in both directions. For $`t\gt0`$ write $`r_t=2^a/3^b`$ with $`a+b=t`$. Then $`b=t\log_6 2+O(1)`$ by boundedness of the ratio, and the denominator is $`3^b`$. For $`t\lt0`$ the ratio is $`3^b/2^a`$ with $`a+b=|t|`$, giving $`a=|t|\log_6 3+O(1)`$ and denominator $`2^a`$. Take $H$ so large that

```math
\sum_{H-K-2\le |t|\le H} 1/b_t\lt1.
```

Thus some $k$ has no ties throughout these outer rows. Choose $W$ exceeding the absolute values of all the remaining tie offsets by at least $`K+3`$. Use the cell rectangle $`-H\le t\lt H`$, $`-W\le s\lt W`$. Its prefixes include the extra endpoint row and column. For phases sufficiently close on each side of the crossing, the only changes are at ties. The collars therefore agree, including the carries. In the central row the digits at offsets minus one and zero change by opposite units. Density supplies two actual horizontal translates realizing the two sides, arbitrarily far apart and clear of exceptions. This contradicts absence of a pair and proves a finite box bound $L$ depending only on $R$.

## Swapping independently

Pack disjoint boxes of side $L$ in the region $`w/8\le t\lt w/4`$, $`w/2\le i\lt 3w/4`$. There are at least $`2\delta_R w^2`$ for a sufficiently small fixed $`\delta_R\gt0`$ and large $w$. Each mismatching digit spoils at most one box. Within every intact box all row intervals satisfy balance. All signs there are positive, cuts absent and tapes blank with no heads, since a head starts at zero and advances at most one per step. State and instruction tags can vary by row but agree across each horizontal translation.

Swap the two rectangles in any intact box. Every center whose window of radius $R$ can see a change has its whole window inside one rectangle. Such windows are exchanged in pairs and all others are unchanged. The same holds for directed walks and their equality tests, since these windows stay away from the cuts. The swaps can be made independently, each changes a digit, and they preserve the full neighborhood histogram. This proves the claim. In particular, neither prescribing terminal data nor increasing a fixed radius suffices for local selection of the floor construction.

## Checks and limits

Run `python3 -B patches.py` here. It builds exact rational floor rows from initial slope one, doubles at slopes at most three and divides by three otherwise. For radii one through four it verified pairs at sides 256, 1024, 2048 and 6400 respectively. Each pair agrees outside a central two-by-two block and changes four records, including digits. The script checks the copied windows for one direction of exchange. The compactness argument yields no effective bound from these examples.

Compare [Siefken, v2, pp. 5 and 8, equation (2) and Proposition 7](https://arxiv.org/pdf/1410.1572v2#page=5) for telescoping and the rotation attributed to Liousse, and [Durand, Gamard and Grandjean, v2, pp. 6–8, Theorem 5 and the following question](https://arxiv.org/pdf/1312.4126v2#page=6) for local replacements and positive entropy. The latter asks about forbidding finitely many patterns. A replacement legal for the original tiles could itself be forbidden. Here both alternatives already occur **in one accepted table** with collars thick enough for the filter. The alphabet, cuts and balanced-row hypothesis matter. This leaves open subrules supported only on substantially unbalanced rows and the cost of counting surviving arrays. It does not settle the finite-exclusion question for the Kari–Culik tileset.
