# Tournament selection and exact signed lists

**CHECK verdict. Confirmed for the assigned comparison.** On $n$ labeled vertices put $`N=\binom{n}{2}`$ and $`L=\log_2 n`$. Each of the $N$ coordinates specifies one comparison. Every tournament is allowed. An answer names either a vertex beating every other vertex or a directed triangle with its orientation.

| Exact deterministic implementation | Gate cost $K$ |
| --- | --- |
| An injective binary code for one answer | $`\Theta(n^2)`$ |
| One bit per answer, exactly one true | $`\Theta(n^3)`$ |
| Full unfolding of that one-hot DAG, before simplification | $`\Theta(n^5)`$ |

For **every** exact static list on the same bits, write $T$ for its nonzero support after merging equal indicators and $M$ for the sum of absolute coefficients after merging. I get, for sufficiently large $n$,

```math
\begin{aligned}
\log_2 T &\ge L^2/4-O(L^{3/2}),\\[0pt]
\log_2 M &\ge L^2/4-10L^{3/2}\log_2 L.
\end{aligned}
```

Both hold on the same list. Consequently $`\min(T,M)\le BK`$ implies $`\log_2 B\ge (1/4-o(1))L^2`$ for any of the three prices. The mass estimate is imported. The support proof below uses only a local cancellation property from the same source.

**Record and exposure.** This checks [selection](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md#finding-the-answer) and [the exact transfer](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md#models-and-resulting-loss) of `neg-share-proof` at the [supervisor's recorded revision](https://github.com/amcnamara/research-complexity/blob/fc6cb3d241e44843ce4e99409f71c15058569e6d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#L72) `3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5`. The [record](../../results/neg-check-tournament.json) includes the eleven hashes and the statement-first test frozen on 26 December 2026 at 08:47:55 UTC. I disclosed fourteen prior reviews, surrounding reports and allocation titles, including mention of a conditional proof-table transfer. I knew sharing, formula accounting, signed sums and restrictions and did not recall the full estimates. This was a continuing session.

I tried cancellation with large coefficients and redundant comparisons, tested an ordinary transitive order and a signed functional, and checked whether unfolding could absorb the loss. My last-record selector, checkpointed before opening the parent, coincides with its choice rule. The independent support calculation charges each oriented matching edge separately. The [reuse obligation](../../../../../../OBLIGATIONS.md) for one-output decisions stays open. There is no verdict here on other gate measures, approximate identities or priority.

## A selector and three ways of paying for it

Use labels $`1,\ldots,n`$ and write $`x_{it}=1`$ for $t$ beating $i$ when $`i\lt t`$. Say that $t$ is a record if it beats every smaller label. Vertex one is a record. Choose the last record $j$. If $j$ loses to no later label it is a winner. Otherwise let $h$ be the first later label beating $j$. Since $h$ is not a record there is a first $`k\lt h`$ beating $h$. This $k$ differs from $j$. If $`k\lt j`$, use the record condition at $j$. If $`j\lt k\lt h`$, use the first choice of $h$. In both cases $j$ beats $k$.

Thus the triangle is $`h\to j\to k\to h`$. Its largest label $h$ and the edge leaving $h$ in the triangle determine $(j,h,k)$ uniquely. Both orientations are represented. A winner, if present, is the last record since it beats every later vertex. This also proves that a direct winner star and a triangle flag cannot both fire.

Use the following Boolean tests, with empty AND true and empty OR false.

```math
\begin{aligned}
P_t&=\bigwedge_{i\lt t}x_{it},&
J_j&=P_j\land \bigwedge_{t\gt j}\neg P_t,\\[0pt]
U_{jh}&=x_{jh}\land\bigwedge_{j\lt t\lt h}\neg x_{jt},&
V_{kh}&=\neg x_{kh}\land\bigwedge_{i\lt k}x_{ih},\\[0pt]
H_h&=\bigvee_{j\lt h}(J_j\land U_{jh}),&
D_k&=\bigvee_{h\gt k}(H_h\land V_{kh}).
\end{aligned}
```

**Binary.** Encode each of $J,H,D$ by ORing the positions having a one at each digit. The three fields have $`\lceil\log_2(n+1)\rceil`$ bits each and encode $(j,0,0)$ or $(j,h,k)$. The decoder reads only the code. The most significant bit of $D$ at a power of two has an empty OR because $`k\lt n`$.

**One-hot.** Use the $n$ winner stars and $`J_j\land U_{jh}\land V_{kh}`$ for $`j,k\lt h`$, $`j\ne k`$. This gives $`n+2\binom{n}{3}`$ bits. Each flag is attainable on its own. Put the desired winner above a transitive remainder, or put the desired directed triangle above a transitive remainder. In the latter case there is no winner and no other directed triangle. Multiple violations on other inputs cause no ambiguity in the first and last choices.

**Distinct gate counts.** Each binary AND or OR and each unary NOT costs one, including a NOT on an input. Wires, constants and fan-out are free. There is no depth bound. Use the column prefixes of positive literals for $P,V$, row prefixes of opposite literals for $U$ and the stars, and the suffix conjunctions of $`\neg P_t`$ for $J$. Share literal complements, including $`\neg P_2=\neg x_{12}`$. All $N$ literal inversions and $`n-2`$ further inversions are used in each of the displayed DAGs.

Here is my count for the implementations in [gates.py](gates.py), with $`n\ge3`$ and $`A=\binom{n-1}{2}`$. Count only ancestors of outputs. Elide identity constants and unary conjunctions or disjunctions. Keep distinct binary operations even if logically redundant.

| Part | Binary | One-hot |
| --- | ---: | ---: |
| Input NOTs | $N$ | $N$ |
| Internal NOTs, suffix ANDs, joins with $P$ | $`3(n-2)`$ | $`3(n-2)`$ |
| Column prefixes, forming $V$, forming $U$ | $`3A`$ | $`3A`$ |
| Row prefixes | $`\binom{n-2}{2}`$ | $A$ |
| $`J_j\land U_{jh}`$ | $N$ | $`N-1`$ |
| Two OR reductions for $H,D$ and products of $H,V$ | $`2A+N`$ | $0$ |
| Finish stars and triangles | $0$ | $`n-2+2\binom{n}{3}`$ |

The binary rows can omit the final prefix used in winner flags. The one-hot triangle list has no use for the product with $h=2$. Binary digit ORs add $`O(n\log n)`$ gates. The resulting sizes are quadratic and $`6N-5+2\binom{n}{3}`$ respectively. The quadratic lower order also follows by exchanging the first two labels of a transitive order. This can make any chosen edge the only bit changed and changes the sole permitted answer. With $b$ output wires, $`N\le2K+b`$ by counting first uses of essential inputs. Here $`b=O(\log n)`$.

**Unfolding.** Copy every gate at every occurrence in every one-hot output. A star at $j$ costs $`n-2+n-j`$. For $`j\lt h`$ the copy of $`J_j`$ costs

```math
a_j=\max(0,j-2)+\sum_{t=j+1}^n(t-1)+(n-j-1)+[1\lt j\lt n].
```

Each later column uses $`t-2`$ ANDs and one NOT. Each full triangle then uses $`a_j+2(h-j-1)+k+2`$ gates, counting the prefix of opposite literals, the test $`V_{kh}`$ and two joins. Here the bracket in the formula for $`a_j`$ charges one AND when both factors of $`J_j`$ are present. For $j$ in the first third, $k$ in the middle third and $h$ in the last third there are cubically many distinct flags each with $`a_j=\Omega(n^2)`$. This matches the upper order from the same count. The fifth power refers to the formula forest obtained by this expansion. No lower bound against arbitrary formula redesign is needed.

## The exact list and the two imported facts

A cube $W$ fixes a winner star or all three comparisons of an oriented cycle, and possibly any further comparisons of either sign. Every partial specification can be completed arbitrarily on free pairs. Thus a cube forcing a given answer must fix all its required comparisons. Remove inconsistent cubes, suppress repeated literals, merge identical indicators even under different labels, and remove zero sums. Keeping inconsistent terms could only raise the charges. For the resulting finite set $`\mathcal C`$ and nonzero real coefficients use

```math
\sum_{W\in\mathcal C} c_W W(x)=1\quad\text{for every tournament }x,\qquad
T=|\mathcal C|,\qquad M=\sum_{W\in\mathcal C}|c_W|.
```

There is no cap on degree, support, precision or absolute coefficient size. Internal circuit values are unavailable as extra coordinates. There is no error tolerance, promise or requirement to match the circuit's choice. If the list were required to match the chosen answer individually, summing the correct answer indicators would still be necessary. I use only the displayed identity.

My first functional, a uniform random total order, kills all triangles but gives a star probability $1/n$. Every transitive tournament has a winner, so even a signed law of total mass one supported there cannot make all stars vanish. The supplied ordering comparison uses two different facts about signed weights on tournaments.

**Full-domain mass input.** The [review of the ordering estimate](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md) at `499b4c7c01a23efe920cc08283def77f3d4a9c78` states the same mass inequality for $`L\ge256`$. Its vertices, stars, cycles, extra literals and arbitrary finite real identity match exactly. Reversing the bit convention for a comparison merely permutes the cube and exchanges two literals. The [placement bound](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#placement-and-arbitrary-extensions) supplies one functional $Y$ with $Y(1)=1$ and a simultaneous bound $`|Y(W)|\le\delta`$ on every permitted refinement. Thus

```math
1=\left|\sum_W c_W Y(W)\right|\le M\delta.
```

For clarity, the input uses

```math
\begin{aligned}
k&=\lfloor L/2-4\sqrt L\rfloor,\qquad R=\lceil\sqrt k\rceil,\qquad K_0=k+\lfloor k/R\rfloor,\\[0pt]
d&=K_0+\lceil\log_2(2K_0+1)\rceil,\qquad m=2^d,\qquad b=2(K_0+1).
\end{aligned}
```

Here $`K_0`$ counts marked vertices, independently of the circuit charge $K$. Put $`Q=(m+1)2^{K_0} K_0!\,b^{2k(1+R)+1}`$. The cap from the review is $`\delta=Q(8bm/n)^k`$. Its [rounded estimates](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#explicit-loss-in-the-exponent) give $`\log_2 Q\le7L^{3/2}\log_2 L`$, $`\log_2(8bm/n)\le-L/2`$, $`k\ge L/2-5\sqrt L`$ and $`d\le L/2-\sqrt L`$. Hence

```math
\log_2 M\ge kL/2-7L^{3/2}\log_2 L
\ge L^2/4-10L^{3/2}\log_2 L.
```

The cap, including its control of arbitrary incoming comparisons, is an imported estimate. Bounding bare violations alone would be insufficient.

**Local input for support.** On any $m$-set use only the [single signed law before deletion](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#a-single-law-and-its-value-on-a-fixed-block). It has total mass one. On comparisons covered by at most $k$ vertices its marginal agrees with a law on transitive orders, excluding first rank for the marked vertices. The [moment condition](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md#what-is-consistent-across-marked-sets) is on polynomials of a gap position of degree less than $`b_t=2^{d-t}`$. For $`t\le K_0`$, consistency uses degree at most $`2K_0`$, strictly below $`b_t\ge2K_0+1`$. The law uses one common character expansion. Every subset of a covered observation is still covered, giving the entire marginal. A covering row can contain up to $`m-1`$ comparisons. A bound on this gap degree imposes no limit on the original column width. The cover test concerns all specified pairs still internal after restriction.

Let $`\mu`$ be this block law. A triangle refinement on a covered edge set has value zero by transitivity. A star $`S_v`$ is covered by its center and has value zero by the first-rank exclusion. Delete atoms with a winner. Since distinct winner events are disjoint, the remaining signed law $`\nu`$ satisfies

```math
\nu(W)=\mu(W)-\sum_v\mu(W S_v).
```

It has mass one and kills every star refinement, however many edges it fixes. For a triangle refinement whose entire graph of fixed pairs has vertex cover size at most $`k-1`$, adding $`S_v`$ increases the required cover by at most one. Every term on the right vanishes, including intersections that are identically zero. This is the only cancellation input used below. It requires no estimate on the absolute mass of $`\nu`$.

## Independent support calculation

Take a uniform $m$-element block $A$ and let it beat the outside vertices. Give those vertices an independent uniform transitive order. Leave all edges inside $A$ free. For **every** block and tail order the restricted identity is still exact. Only centers in $A$ can win. A directed triangle cannot cross the cut or lie in the tail. Surviving cubes are therefore legal block columns, with all internally specified comparisons retained.

Apply the same $`\nu`$ to that whole identity. At least one original nonzero term survives with nonzero evaluation. It must force a triangle inside the block and its specified internal pairs must need at least $k$ covering vertices. This conclusion tolerates duplication or further cancellation after restriction. No unsigned union bound has been applied to signed weights.

Fix an original term before choosing $A$. Greedily take a maximal matching in the graph of **all** its specified pairs, recording each edge as winner $x$ and loser $y$ according to the term. The endpoints cover the graph since an edge missing them could be added. If $h$ endpoints lie in $A$, they cover all specified internal edges. Hence a term of the required kind has $`h\ge k`$.

The [earlier restriction argument](https://github.com/amcnamara/research-complexity/blob/2f928da38e59c1289fb452411836b2be567077dc/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-052058-hour-one.md#a-large-term-in-each-restriction) and [parent calculation](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md#how-the-support-bound-follows-on-the-identical-domain) use a matching to control the multiplicity of possible intersections. Here is my check using orientation and a product. Set $`p=m/n`$, $`z=1/(8p)\ge1`$. Conditional on $A$, use the following weight per matched comparison.

| $x$ inside | $y$ inside | Probability of passing the already fixed edges | Weight including the endpoint factor |
| --- | --- | ---: | ---: |
| No | No | $1/2$ | $1/2$ |
| Yes | No | $1$ | $z$ |
| No | Yes | $0$ | $0$ |
| Yes | Yes | $1$ | $`z^2`$ |

The last row leaves an internal comparison free. In the first row, swapping the two endpoints of each exterior matched pair independently gives equal numbers of orders for every orientation pattern. Thus the product of the weights equals $`z^h`$ times the probability of passing the matching given $A$. Additional requirements can only reduce survival.

Write $`I_x`$ for membership in $A$. Bound each factor above by $`1/2+zI_x+z^2 I_x I_y`$. The expanded product has nonnegative coefficients. Disjoint pairs ensure that vertices in each monomial are distinct. The probability that $s$ specified labels lie in $A$ is at most $`p^s`$ by sampling without replacement, including zero when $`s\gt m`$. Consequently for $q$ matched pairs the expected product is bounded by

```math
(1/2+zp+z^2p^2)^q=(41/64)^q\le1.
```

On $`h\ge k`$ the weight multiplier is at least $`z^k`$. Each term therefore has probability at most $`z^{-k}`$ of meeting the necessary conditions. Ordinary sampling probabilities over the block and the exterior order give $`1\le T z^{-k}`$ by the union bound. Using the earlier bounds on $d,k$,

```math
\log_2 T\ge k(L-d-3)\ge kL/2
\ge L^2/4-(5/2)L^{3/2}.
```

This uses the pinned block size and sacrifices one covering vertex at deletion. It does not need the different block size or the stronger row threshold in the earlier report.

## Consequence for a gate-to-list guarantee

The support and mass bounds are simultaneous and are uniform over choices of the finite list. The weaker of their two logarithmic bounds is still $`(1/4-o(1))L^2`$ because $`\log_2 L/\sqrt L\to0`$. For every displayed implementation $`\log_2 K\le5L+O(1)`$. If either cost is at most $BK$ then

```math
\log_2 B\ge \min(\log_2 T,\log_2 M)-\log_2 K
\ge (1/4-o(1))L^2.
```

This even allows the cheaper resource to depend on the list and on $n$. Counting repeated gates at their full unfolded price leaves this leading term unchanged.

## Adverse tests and verification boundaries

[Gate replay](gates.py) builds row and column tests independently, propagates output multiplicities backwards through the DAG and checks the preceding gate counts. For $`3\le n\le6`$ it compares all 33,864 tournaments with the pinned [selector replay](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/replay.py), using only its first selector. It verifies the actual oriented edges, one-hot output, injective codes and charges. At $n=6$ the respective totals are 128, 125 and 995 gates. Further count checks used $`n=7,8,15,16,31,32,64`$.

[Signed tests](lists.py) generated exact lists on three through five vertices by inclusion-exclusion. For a star $S$ and a free comparison $x$ I added the identity $`a(S-Sx-S(1-x))=0`$ at $`a=2^7/3`$ and $`a=2^{257}/3`$. The two perturbed lists have equal support after merging in each experiment (7, 34 and 721 terms respectively), with a mass ratio above $`2^{240}`$. An absolute mass lower bound alone cannot be divided by an assumed coefficient limit here.

On four vertices, assign total weight two uniformly to winner-free tournaments with one directed triangle and total weight minus one uniformly to those with two. Every bare violation has value zero. For the cycle $`0\to1\to2\to0`$ the refinements by $`0\to3`$ and $`3\to0`$ have respective values $1/8$ and $-1/8$. This tests the danger of silently extending bare cancellation to all columns. The script also checked 12 restricted identities, 41,067 orders of matched endpoints, 1,542 survival inequalities across 180 block and matching sizes, and 814 choices of integral $L$ for rounding.

| Lean source | Coverage |
| --- | --- |
| [Choice.lean](Choice.lean) | `select`, `unique`, `correct` and `fields` give a unique valid flag and the three binary field predicates for an arbitrary orientation on a finite nonempty linearly ordered set. |
| [Signed.lean](Signed.lean) | `delete`, `normalized`, `star_refinement` and `triangle_refinement` check deletion under the disjointness and moment hypotheses. `mass` deduces the price from one cap and pointwise equality. |
| [Matching.lean](Matching.lean) | `signed` and `conditional` give the conditional union inequality from the signed cancellation and exterior probability hypotheses. `peel`, `tilt`, `weighted` and `support` prove the product estimate and support price given disjoint pairs and the inclusion bound. `exponent` checks the final support arithmetic given the rounded inequalities. |

I reran the imported [Split.lean](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/Split.lean), [Placement.lean](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/Placement.lean) and [Cost.lean](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/Cost.lean) and the three Python controls from that same revision. Those Lean results check parts of the rank recurrence, sampling and placement estimates, and the rounded real exponent under explicit hypotheses. The construction and consistency of the signed laws, their relation to the character queries and the complete column cap include hand arguments in the imported source. Here the translation from tournaments to the finite hypotheses, the disjoint-pair swaps, the physical circuit and gate counts, and the asymptotic conclusion are hand deductions.

All 16 local and 12 imported axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No end-to-end formalization is claimed. The parent's formal checks on other transfers do not supply premises for this verdict.

**Replay.** From the repository root run the following with Python 3.10 or later and elan with Lean 4.19.0 installed. [check.py](check.py) verifies the parent digests, runs the finite controls and checks the six Lean sources at trust zero with warnings as errors. It defaults to a built project at `../math` with Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATHLIB_PROJECT` to use a different project with the same dependency.

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/check.py
```
