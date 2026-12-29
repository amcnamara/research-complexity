# Independent check of affine decisions on rank windows

**Confirmed in all four assigned scopes.** Write $`D=\sum_i d_i`$, $`1\le d_i\le d`$, $`R=\sum_i\dim S_i`$ on nonempty lists, and $`H=\lceil\log_2 P\rceil`$. Here $`S_i`$ is the binary affine hull of the flagged points at group $i$. The decision asks whether there is a tuple in the product of these $N$ hulls satisfying the fixed binary affine equations. An empty list always forces rejection.

| Scope | Physical size | Unary NOTs |
|---|---|---|
| Any fixed $g+1$ consecutive ranks, fixed $g\ge5$ | $`O_{d,g}(N^g)`$ | Zero |
| All ranks, same fixed parameters | $`O_{d,g}(N^g)`$ | At most $`\lceil\log_2\lceil(D+1)/(g+1)\rceil\rceil`$ |
| Fixed ordered split host, all sufficiently large orders | $`O(P^6)\le P^8`$ | At most $H-17$ |
| Same host, sufficiently large orders with $`2^{j-1}\lt v\le (75/128)2^j`$ | $`O(P^7)\le P^8`$ | At most $H-18$ |

The circuits are exact, deterministic and nonuniform. Count binary AND, binary OR and unary NOT once per physical gate, including input complements. Inputs, constants, fan-out, wires and depth are free. The host conclusions use the given 64-cycle grouping. None of the four conclusions asserts a growing saving at one fixed exponent.

**Pin and independence.** After the pair and score checks I knew the earlier rank recursion, selector, split bounds, the brief and related literature. I disclosed this and froze tests of coupled one-bit lists, rank jumps and cost at $g=5$ before opening the window evidence. The [supervisor's slot report](https://github.com/amcnamara/research-complexity/blob/00d6803926627c28b915eab8b6b64123d3484e2b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-234629-edges.md) links the window proof for this review through `13a3c2ebf4a7c4fe1b80fbc5ae70bfaefd21949a`. I resolved the link to [the sole parent publication through that snapshot](https://github.com/amcnamara/research-complexity/tree/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`. Both snapshots have the same complete `l3-window` tree `506052e426884450127db1d55d4d47aad9782e15` and no result file. I checked all four pinned files by Git object. The later parent handback at `40cdfd0e51d172679391ac8538b1ddabe8a2018e` added three files without changing these four. The additions and their claims are outside this verdict.

## Why one set of exterior data works

Let $r(U)$ sum the ranks in a union $U$. Fix an anchor $a$. At index $t$ the data for $U$ are trusted only if $`r(\bar U)+t=a`$. Their meaning is the projection of the global relation onto $U$ after requiring just the exterior hull memberships. Imposing the active hulls too then tests full feasibility $F$. Fixed global equations can be reduced in advance to a basis of augmented rows, including a contradiction if present. This bounds even a redundant original system by $D+1$ rows.

Suppose $V$ drops bin $B$ from $U$. There are two possible sources of an error here, the choice of parent and the choice of index.

- **Parent.** Intersecting the parent projection with the hull requirements on $B$ and forgetting $B$ yields exactly the child projection. A witness for the parent projection extends to a global tuple already correct outside $U$. It preserves the newly required coordinates. Conversely any child witness supplies a parent witness by restriction. Thus even a child used by many different parents needs its data from only one incoming edge.
- **Index.** Write $`o=r(\bar U)`$ and $w=r(B)$. For a child index $t$, try all $`0\le j\le D_B`$, where $`D_B`$ counts the bin coordinates. The guard is $`[o+t+j\ge a]\land[w\ge j]`$. Its OR over guesses gives the next exterior threshold everywhere. If $o+w+t=a$, the only passing choice is $j=w$, and $t+w$ is a matched parent index. Every index $t+j$ fits the parent table. Gating each rail separately prevents an arbitrary unmatched value from leaking into a matched projection. No equality wire is needed.

At $j=w$ the complement of a local test for a point outside a hyperplane is available without a new NOT. Require a nonempty intersection of the hull with that hyperplane and sum its dimension with the remaining ranks in $B$. This sum reaches $j$ exactly if the hull was contained. An empty intersection must fail even at rank zero. A nonempty proper intersection loses dimension. Both tests are monotone by enumerating constant-size witnesses for hull membership and affine independence. All containing hyperplanes together cut out the hull, including the full space when none contain it.

### Direct gate check for the projection

After selecting the parent rows and local equations, place the dropped columns first and the right side last. Use zero rows for disabled equations and empty pivot slots. At slot $i$ let $x$ be the incoming augmented row and $b$ the stored row. Use old values on the right throughout the following simultaneous update.

```math
 u=x_i\land\neg b_i,\qquad v=x_i\land b_i,\qquad
 b'_j=b_j\lor(u\land x_j),\qquad
 x'_j=\neg u\land\big(x_j\oplus(v\land b_j)\big).
```

An absent pivot stores the row and stops it. An occupied pivot cancels the leading one. A zero incoming bit passes the row unchanged. Every stored row starts at its own pivot, so after elimination every satisfying assignment of the remaining rows extends by back substitution in the dropped pivots. The augmented pivot retains $0=1$.

Maintain both polarities. Complementation swaps existing wires, each AND or OR uses two gates and XOR uses six. For $M$ augmented positions, a row at one slot costs $4+14M$ binary gates. With $O_d(M)$ incoming rows and $M$ slots this is cubic. The statement allows the compact projection to depend on the chosen parent, since only the represented relation must agree. At a terminal at most $gd$ coordinates remain. Enumerate their assignments and conjoin satisfaction of the projected rows with positive hull memberships.

## Why arbitrary wrong answers cannot change the decision

For matched $U,t$ require acceptance for $F=1$ at $r(U)=t$ and rejection for $F=0$ at $r(U)=t+e$ with $0\le e\le g$. At an internal node take its $g+1$ bins. A bin of rank $w$ can contribute $j+1$ if $0\le j\le\min(w,t)$ and the child omitting this bin accepts index $t-j$. Take the maximum available contribution or zero, then test whether their sum reaches $t+g+1$.

On a required true input, the choice $j=w$ works in every bin. On a required false input, give the adversary every other child answer for free. If $w\gt t$ the contribution is at most $t+1\le w$. Otherwise $j=w$ calls a matched child with exactly the same surplus $e$, hence fails. All smaller guesses contribute at most $w$. Thus even this adversary can reach only $t+e$, strictly below threshold. This also covers $w=0$. The proof uses no assumptions about intermediates at unmatched exterior ranks.

For a window starting at $L$, run anchors $a=L$ through $L+g$. Mask each root answer by $R\ge a$. A feasible word uses $a=R$. On an infeasible word every unmasked answer must reject. Ignore anchors outside $[0,D]$ and AND with the nonempty-list tests. For $N\le g$ direct enumeration has bounded cost for fixed $d,g$.

## Recounting the shared gates

Start with $g$ balanced bins, then halve a largest bin at each step, rounding to integers. At a stage with $b$ bins only $`\binom{b-1}{g-1}`$ unions split. Every union of $g$ new bins containing one half comes from restoring the split bin. One containing both halves comes from merging them and adding any outside old bin, which exists since $b\ge g$. Unaffected unions persist. Once split, a union contains more than $g$ whole bins forever. Hence there is no repeated charge for a persistent union and there are $`\binom Ng`$ terminals. Wire all projections down first and all answers back up afterwards.

For one split let $M$ be one plus its number of coordinates. For each of $g+1$ children there are $O(M)$ indices. Per index selecting both signs of $`O(M^2)`$ parent bits across $O(M)$ guesses costs $`O(M^3)`$. In the dropped bin, build unary counts of the other groups for each omitted group with a quadratic table per group. Intersections use constant-size local tests, and matching each guess to the remaining count thresholds fits the same cubic allowance. Projection is cubic per index. Upward maxima use suffix ORs and the sum of their unary bits uses a quadratic threshold table per index. All told a split costs $`O_{d,g}(M^4)`$.

Here is a bound that includes the borderline exponent directly. The largest bin has size at most twice the smallest plus one, initially and after halving a largest bin. Thus its size is at most $3N/b$. Take the maximum $M$ at each stage, giving $bM\le(1+3dg)N$. Then

```math
 \binom{b-1}{g-1} M^4
 \le b^{g-5}(bM)^4
 \le (1+3dg)^4 N^{g-1}.
```

There are at most $N$ stages. At $g=5$ the first factor is exactly one. Terminal enumeration, the initial rank table and all $g+1$ offsets together still cost $`O_{d,g}(N^g)`$.

For the full decision put $`K=\lceil(D+1)/(g+1)\rceil`$ and pad to $`Q=2^{\lceil\log_2 K\rceil}`$ leaves on the right. At each depth AND each active flag with its split threshold, OR the products, invert the aggregate once and generate both child flags. Exactly one parent is active. At a depth with $h$ parents this costs $h+(h-1)+1+2h=4h$ gates. Thus the selector costs $4(Q-1)$ including the stated NOT count, even for $K=1$. For each offset form the root thresholds by prefix ORs of the window flags. Read the corresponding root indices gated by flags and rank lower tests. The downward recursion uses the selected anchor throughout. An offset beyond the last rank has no output term. This charges $O_g(D+1)$ additional gates without replicating the computation per window. A fixed window supplies constant flags.

## Application with the graph fixed

Use the [reviewed 64-cycle grouping](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) with $1200(D+1)\le v$, $P=16v$. Keep the prescribed constants, graph, split trees, request order, matching and singleton charge at the first core vertex. Bounded groups give bounded coordinates per list. OR over internal extensions, ANDing the indicated ports, in $O(P)$ total gates. A group with no boundary needs just the nonempty check. Crossing equalities are fixed equations.

Every superset of a coherent word keeps the witness. For a subset of a negative column, sum its vertex equations within each group. Internal terms cancel twice. Each binary table is affine, so the resulting equation holds on the full hull. A common crossing assignment would cancel every remaining contribution in pairs against odd total charge. Thus both closures have zero error.

- **Width seven.** The number of windows is at most $`\lceil v/8400\rceil\le 2^{H-17}`$ since $`2^{H-17}\ge v/8192`$ and the right side is an integer eventually.
- **Width eight.** For $`2^{j-1}\lt v\le (75/128)2^j`$ we have $H=j+4$ and $`v/9600\le 2^{j-14}`$ exactly, with equality possible on the right. Rounding up still gives at most $`2^{H-18}`$ windows. The strict lower endpoint matters because $H$ changes there.

Since $N\le v$, the two respective size bounds are $`O(P^6)`$ and $`O(P^7)`$. Both fit the literal eighth power eventually with all constants fixed.

## Reproduction and boundaries

[Sharing.lean](Sharing.lean) proves the semantic transfer through any chosen parent at the matched index, and the cost sum assuming the stage bound on $bM$. [Ceilings.lean](Ceilings.lean) proves both integer comparisons from the supplied cut. The four printed theorems use `propext`, `Classical.choice` and `Quot.sound`. The pinned Lean file also passed, covering the contribution inequalities, guard arithmetic, an abstract dimension comparison and a different width-eight comparison. The full circuit and graph reasoning are hand proofs.

The pinned Python replay passed 245,760 input evaluations using full truth tables for small projections. [audit.py](audit.py) separately checked the signed row gates against direct existential projection for every prefix of 66,064 augmented systems on one through three variables. This includes dependent equations, empty projections and contradictions. It also passed 18,330 signed hyperplane cases, 109,146 one-bit decisions with extreme unmatched answers and 135 refinement counts. Finite testing supplies no asymptotic bound.

Run from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
R=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28
D=$R/tickets/l3-review-windows
T=$R/tickets/l3-window
REV=eeb35dde75116c6810c5b5b0054146a5b5e6c319
git show "$REV:$T/replay.py" | python3 -B -
python3 -B "$D/audit.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
git show "$REV:$T/Window.lean" | (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Sharing.lean")
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Ceilings.lean")
```

**Comparison.** The [earlier rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) gave exponent $g+3$ for width $g+1$. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give a monotone Hamming interval computation and fixed savings in polynomial size. [SparseWindow](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.html) shares restrictions via masks with a condition on distance to an endpoint. Here the relevant checks are reuse at all scales, the exponent for arbitrary affine constraints and the physical cap on the supplied host.

I searched the program, local, semantic and academic indexes for weight windows, affine projection and monotone slices, and inspected the primary preprint. I checked both citation directions for the Kardeş arXiv and DOI spellings and [On the Complexity of Slice Functions](https://doi.org/10.1016/0304-3975(85)90209-9). S2AG CS v2 (2026-11-10) covers citing years from 2020, Crossref-to-arXiv is from July 2026, arXiv changes through 2026-12-25 and the selected Kardeş OpenAlex update from December 26. The historical index warned of staleness. [TR26-213](https://eccc.weizmann.ac.il/report/2026/213/) was unavailable for primary inspection. Priority remains open.

The next distinct issue is whether a growing width can avoid the cost of the terminal unions. This verdict gives a fixed-width upper bound and no lower bound on other implementations.
