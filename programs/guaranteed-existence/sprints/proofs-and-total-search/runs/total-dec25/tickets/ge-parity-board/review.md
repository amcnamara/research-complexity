# Both board bounds replicate

**PARITY verdict.** I found no discrepancy in the two assigned lower bounds. This is a separate replication for the [surplus obligation](../../../../../../OBLIGATIONS.md), with no CHECK credit. The proofs share an exact count. The stronger degree bound needs information lost in the weighted inequality.

[Exposure and first adverse test](freeze.md) · [Independent derivation](derivation.md) · [Exhaustive checks](masks.py) · [Lean proofs and constants](formal.md) · [Replay](replay.py)

The source is `ge-surplus-degree` at `862fa2450a5757a409f13fe3e07500c0e1ce6c72`, specifically [width.md](https://github.com/amcnamara/research-complexity/blob/862fa2450a5757a409f13fe3e07500c0e1ce6c72/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-degree/width.md) and [padding.md](https://github.com/amcnamara/research-complexity/blob/862fa2450a5757a409f13fe3e07500c0e1ce6c72/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-degree/padding.md). The first checkpoint preceded the pin. I verified the revision on `origin/main` and the two blob IDs before viewing the proofs. The [disclosure and test](freeze.md) were published at `a4c1fff70d2bbcc71714bef9be581ecd2b4de0c9`. I recorded the independent derivation and test program by blob ID and published both at `e687fe5e2549db5823d9114cb135c691ede57748` before displaying either proof. The comparison here and all four Lean modules came later.

## Scope and verdicts

On an $`m\times n`$ Boolean board with $`m\gt n\ge1`$, take one finite real identity equal to one on every board. Each consistent term fixes cells of either sign and refines an empty row or a pair of marks sharing a row or a column. Merge identical masks. Use any one eligible label per term. Charge all fixed cells, including the source, and absolute mass after merging. The identity uses no auxiliary variables, input promise or approximation. Write $`d_W`$ for the fixed cell count, $D$ for the maximum over nonzero coefficients and $`M=\sum_W |c_W|`$.

1. **Weighted bound.** For all such boards and identities,

```math
n!\le\sum_{W\ \mathrm{labeled\ by\ an\ empty\ row}}
 |c_W|\left(\frac{d_W-n}{n}\right)^n.
```

2. **Degree bound.** If $`m=2n`$ and $`M\le Bn^k`$ for fixed $`B\ge1`$ and $`k\ge0`$ eventually, then $`D\ge n^2/2-O_{B,k}(n\log n)`$. The independent derivation gives a finite estimate in terms of $M$. The [formal proof](formal.md#keeping-distinct-rows) gives an explicit $`K(B,k)`$ for the loss $`K(B,k)n\log n`$ at every $`n\ge2`$ satisfying the mass cap. No uniform construction is required. A fixed power of the board area at twice as many rows is covered as well.

## Where the arguments separate

The functional in width (3) and in the independent derivation has the same factorial moments. On a positive matching of size $t$ it gives $`(n-t)!`$. A conflict has moment zero. A monomial times the indicator of an empty row pairs to zero unless it already hits every column exactly once outside that row, in distinct rows. This follows from $`(n-t)!=(n-t)(n-t-1)!`$ for $`t\lt n`$. For $`t=n`$ there is one unit and no extension. Both collision types vanish on every matching, including after arbitrary further literals.

For a chosen empty row delete its cells from the mask and let $P$ and $Z$ be the remaining ones and zeros. In width (5) the surviving matchings $Q$ satisfy $`P\subseteq Q\subseteq P\cup Z`$ and $`|Q|=n`$. Each corresponds to the single subset $`Q\setminus P`$ in the expansion of the zeros. Thus the signed response is $`(-1)^{n-|P|}J_W`$ for $`|P|\le n`$, where $`J_W`$ counts these injections. If $P$ conflicts or is too large the response vanishes. The value belongs to the mask itself, so competing labels do not cause double counting.

Applying the functional to the one identity gives the shared inequality

```math
n!\le\sum_{W\ \mathrm{labeled\ by\ an\ empty\ row}} |c_W| J_W.
```

* Width (6) allows independent choices of one cell per column and then applies AM–GM. The column sizes sum to $`d_W-n`$. This proves the weighted bound.
* Padding (17) retains distinct rows. For $`r=m-1`$ and $`s=D-n`$ let $H$ be the maximum injection count of any $s$-cell support on the remaining rows. All-negative extras attain the unrestricted count of each support. Requiring positive cells can only decrease it. Smaller supports can be enlarged. Thus $`M\ge Q_D=n!/H`$ whenever feasible. In particular $`D\ge 2n`$ is forced by the exact count. A width below $n$ off the row always misses some column.
* The weighted bound alone yields $`D\ge n+n(n!/M)^{1/n}`$. For polynomial mass the leading constant obtainable this way is $`1/e`$. As a test of that scalar inequality, one unit-weight entry with $`n\lceil2n/5\rceil`$ extra cells passes it for large $n$ and has leading degree $`2/5\lt1/2`$. This is numerical data only. A single such mask cannot equal one everywhere.

The Lean proof has the same split. Both paths use `signed`. The second uses `assignment`, `double_pad` and `square` directly, bypassing `count_le` and `board_bound`.

## Checking the pinned constant

The pinned proof deletes the source row, pads the $n$ real columns by $`r-n`$ unrestricted ones, and divides the resulting permanent by $`(r-n)!`$. The factor counts the orders of the unused rows for each real injection. At $`m=2n`$ it is $`(n-1)!`$. My independent proof keeps the source position in the rectangle and forbids its use in real injections. This gives $n$ dummy columns and a divisor $`n!`$. For example, with six rows and three columns a unique real injection gives two square completions after deletion and six with that row retained. Both yield one after division.

For the pinned rectangle, let $`a_j`$ denote the real column sizes. A zero size gives zero count. Otherwise the square estimate, after division by the extension count and by $`r!/(r-n)!`$, bounds the log fraction by

```math
\sum_j\phi(a_j)-n\phi(r),\qquad \phi(j)=\frac{\log(j!)}j .
```

The interpolation step in padding (18) is valid. Write $`\Delta_j=\phi(j+1)-\phi(j)`$. AM–GM on the first $j$ positive integers gives $`(j+1)\Delta_j\ge\log 2`$. Direct subtraction gives $`(j+2)\Delta_{j+1}=j\Delta_j+\log(1+1/(j+1))`$. The last term is at most $`1/(j+1)\lt 2\Delta_j`$. Thus linear interpolation is increasing and concave, and averaging the column sizes gives the upper side of (18).

For $`r=2n-1`$ put $`\alpha=s/(rn)`$. Uniformly for $`\alpha`$ bounded below by a positive constant, Stirling gives $`\phi(x)=\log x-1+(\log x)/(2x)+O(1/x)`$ also at interpolated arguments. For instance replacing a large $x$ by either adjacent integer changes the smooth terms by $`O(1/x)`$. Hence the log fraction is at most

```math
n\log\alpha+\frac{1/\alpha-1}{4}\log n+O(1).
```

The full injection count divided by $`n!`$ is $`\binom{2n-1}n=\binom{2n}n/2`$. Using this factor gives the lower side of padding (20),

```math
\log Q_D\ge -n\log(4\alpha)
+\left(\frac12-\frac{1/\alpha-1}{4}\right)\log n-O(1).
```

For fixed real $u$ take $`D_u=\lfloor n^2/2-u n\log n\rfloor`$. The source costs $n$, so

```math
4\alpha=1-\frac{2u\log n+3/2}{n}
+O_u\left(\frac{\log n}{n^2}\right).
```

This yields $`\log Q_{D_u}\ge(2u-1/4)\log n-O_u(1)`$. Choose any fixed $`u\gt k/2+1/8`$. Eventually $`Q_{D_u}\gt Bn^k`$. Every smaller feasible degree has at least this large a ratio by monotonicity. This argument covers arbitrarily sparse subsequences without using the fixed-density expansion at sparse degrees. It also makes the quantifiers explicit when the degree fluctuates across a family.

Only the upper estimate on the **maximum injection count** is needed for this lower bound on the mass. The reverse estimate in (18) explains the limit of this approach. At $`D=\lfloor n^2/2\rfloor`$ choose independent uniform column supports with sizes $`a_j`$ equal to either rounding of $`s/n`$ and totaling $s$. Each injection survives with probability $`\prod_j(a_j/r)`$. Its logarithm is $`n\log\alpha+O(1/n)`$ by Taylor expansion since rounding errors sum to zero. The maximum dominates the average count, giving $`Q_D=O(\sqrt n)`$ since $`(4\alpha)^{-n}=O(1)`$. This requires no fluctuation estimate from (19). A ceiling on a dual ratio does not construct an identity. The assigned lower bounds leave open the least leading degree constant supporting polynomial mass. A useful next decision is whether a different functional can force a strictly larger constant, or some construction can approach this one. Reoptimizing the same ratio alone cannot settle that question.

## Replay and limits

Run `python3 -B programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-board/replay.py` from the repository root. It needs the Git objects, Node and the [pinned Lean environment](formal.md#replay). It reads the two proof files and their four companions with `git show`, checks the Git tree and all six blob IDs, and uses separate temporary builds. It also compares the three pre-comparison files to their published bytes.

* **Independent checks.** On four rows and two columns, a bare empty row gives zero, and the two forbidden cells give zero in one column, one across distinct rows and columns, and zero in a single row. One required and one forbidden cell across distinct rows and columns give minus one. [All labels were checked](derivation.md#exhaustive-adverse-tests) on all 6,561 masks. In developing the check I corrected an assertion that conflated 175 complete assignments having an empty row with the 21 receiving nonzero weight. The larger run covered all 531,441 masks on four rows and three columns. A separate integer check covered all 32,768 supports on five remaining rows and three columns.
* **Pinned checks.** `width.py` obtained total weight two on 21 matching boards and checked 66 sorted trace classes on four rows and two columns. For six rows and three columns it found 229 matching boards and 9,139 classes. `padding.py` confirmed the extension factor two on all 32,768 five-by-three supports. With column sizes $`(2,2,2)`$ the possible counts are $`0,2,4,6`$. Equal size profiles need not have the same response.
* **Formal coverage.** `Degree.lean` verifies the alternating product for one injection and `Padding.lean` verifies the bijection and extension factor. The four modules here prove the two assigned conclusions from the original pointwise identities. Lean 4.19.0 with `--trust=0 -DwarningAsError=true` passed all six files. The five pinned and 18 independent axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The interpolation and Stirling comparison above is by hand. The formal second proof uses elementary logarithm bounds instead. There is no verdict here on sharpness, the limiting law of masks, support bounds, other constructions or the remaining contents of the source ticket.

## Prior work and scope of the consequence

[Potechin and Zhang, ICALP 2024](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf) give the coefficient conventions in Definitions 5–9 and Proposition 12, the empty-row product in Definition 13 and the surplus and functionality question in Section 4, item 1. The result here rules out a fixed linear degree cap at polynomial real mass even on allowing the within-row violations. Deleting those terms preserves this lower bound. This leaves the unrestricted coefficient questions separate.

The [functional assignment design in CslibFrontier](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/Nullstellensatz/FunctionalPigeonhole.html) uses factorial moments for assignment equations. Here the empty row is a literal product with its full cost. [Tripodo, Lemma 15, version 1](https://hexagonmath.org/pdf/2611.01187v1#page=6) gives a matching witness whose two signed weights sum to one on an untouched hole. The functional here gives zero on that hole. That cancellation enforces the need to hit every column.

The counting inputs have precedents. [Sra, Theorem 5.1, version 1](https://hexagonmath.org/pdf/2610.00731v1#page=10) has the rectangular padding and factorial division explicitly. [Radhakrishnan's proof of Brégman's theorem](https://www.sciencedirect.com/science/article/pii/S0097316596927272) uses random exposure. The [square mask report](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation) uses that count. The comparison stops before its loss estimate for missing cells. There is also a [PaperLib formalization of the permanent bound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Combinatorics/MatchingEnumeration/Bregman.lean#L398). The local modules do not import those developments.

I searched the program, public and library indexes and checked the local academic graph for pigeonhole Nullstellensatz work. The local history search had incomplete vector coverage. The graph uses S2AG CS dated 2026-11-10, Crossref to arXiv from July 2026, and arXiv metadata through 2026-12-25. Its CS links are filtered and dated updates are selective. In both citation directions [arXiv 2205.03577](https://arxiv.org/abs/2205.03577) gave 27 references and one citing record, while the [conference DOI](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) did not resolve to an S2AG identifier. The entropy paper had 18 citing records and no indexed references there. The two Hexagon comparisons concern the stated versions only. Priority remains open.
