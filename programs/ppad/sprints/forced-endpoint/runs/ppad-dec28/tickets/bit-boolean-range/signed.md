# What ordinary signed weights can certify

**In the endpoint indicator basis, ordinary symmetric signed tests are sharp at order $`\sqrt n`$.** Even arbitrary nonsymmetric linear weights cannot prove the Boolean order $n$ by the same test. The [main proof](proof.md) gains the factor $`\Theta(\sqrt n)`$ by applying the weights to first **and second** moments. In the corresponding triangle basis the same separation holds. Requiring the exact positive signed threshold even in the presence of cancellation gives a different, exact price of $`2n-1-t`$ with $t$ supplied faces. These statements concern real polynomial degree. We do not lower-bound absolute coefficient mass on printed bits.

## One linear test versus the quadratic identity

A linear test consists of a signed weight on each realizable signature, independent of how a polynomial chooses the mixed answers. It annihilates every polynomial up to some degree and must give a strictly positive integral on every allowed completion, without a degree restriction on the latter. We can combine repeated descriptions of a signature before applying the test.

On a mixed signature of negative weight choose one, and on one of positive weight choose zero. This minimizes the integral over the entire interval of possible answers and attains it at a Boolean completion. Negating the test handles the maximum. Thus every such obstruction valid for Boolean completions is valid for interval completions too. This argument does not round a polynomial while preserving degree. It rounds an arbitrary value vector in the minimization. The [interval upper bound](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/range.md) rules out any improvement beyond order $`\sqrt n`$ this way.

Symmetric weights attain that order. Use the [older independent matching lists](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/matching.md) of $`n=\lfloor m/2\rfloor`$ positions. Write $`Q(k)`$ for the difference of the red-sink and blue-sink means on the uniform layer with $k$ sinks and $`k-1`$ blue nonzero sources. Choose $`a=\lfloor\sqrt n/2\rfloor`$. Use the Lagrange coefficients from [the finite estimate](checks.md#finite-proof-of-the-last-grid-estimate) at degree $a$. The signed test is

```math
Q(1)-\sum_{j=1}^{a} L_j(1) Q(4j^2).
```

All layers are actual graphs. The test vanishes on degree at most $a$ by interpolation and the common formal zero of the difference. On any interval completion $`Q(1)=1`$ and $`0\le Q(k)\le1`$, so the test gives at least $`1/(a+1)`$. Its weights are constant within each sampled layer. This calculation uses the same domain, allowed terms and cost in both directions.

If the **answers** were also symmetric within these layers, $Q$ would be a bit throughout the grid, and $`Q^2-Q`$ would have $`n+1`$ roots including zero. Since $Q$ is nonconstant, this gives $`2d\ge n+1`$. Label-dependent answers invalidate that argument. Instead the new test continues the vanishing of $`\mathbb E[F_1^2]-\mathbb E[F_1]`$ from the short layers of the larger pools. Nonnegative variance on the longer layers then gives the required range. The quadratic term is taken **before** averaging. This is the improvement over linear signed tests. The [unary accuracy comparison](https://github.com/amcnamara/research-complexity/blob/9f3ad14148821d84f471e571108702cde540d124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-accuracy/result.md#gain-over-symmetric-signed-weights) concerns another basis and cost. We claim no change to that affine or literal mass bound.

## If the only statistic is the signed count

There is another symmetry restriction one can impose. Write $D$ for the number of red sinks minus red sources. If the expression itself is an ordinary univariate polynomial in $D$, its input takes all $2n$ integers from $`1-n`$ through $n$ on the old matchings. Use blue sources with red sinks for the positive integers, then red sources with blue sinks for the others. The values at zero and one must be zero and one respectively. Arbitrary real extension costs degree one. Any Boolean extension has degree at least $n$ by counting the roots of the Boolean defect. The particular extension $`[D\gt0]`$ costs exactly $`2n-1`$ by interpolation and the nonzero alternating coefficient below, with the integer argument shifted up by $`n-1`$.

These are degrees before substituting indicators. Even after arbitrary redesign in labelled endpoint indicators, that particular threshold on graphs costs **at least $n$**. Indeed $`Q(k)=1`$ on every positive size through $n$, while $`Q(0)=0`$. The nonzero polynomial $`Q-1`$ then has $n$ roots. Fixing this extension is a stronger requirement than the original freedom on mixed rows.

## Transfer to fixed full triangles

Use a square grid with the diagonal from upper left to lower right in every cell. Call a triangle full if it has the three distinct colours. Its sign is positive for a cyclic order of $0,1,2$ in counterclockwise traversal, negative for the reverse. Give every triangle its own positive and negative indicator. The vertical midline splits the grid into left and right halves. Our exterior has colour one on the left edge up to height three, zero above it, and two on the rest of the boundary excluding those left corners. The exterior oriented $01$ count is one. With $k$ positive faces there are $`k-1`$ negative faces, by cancellation of interior oriented edge counts. We cap $k$ by $n$. The polynomial sees the signed face indicators alone.

The broad correspondence is prior work. [Kontogiannis, Panageas, Pollatos and Yan, v3, Section 4.1, Lemma 4.3, and Section 4.2, Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=20) give the staircase, switches, colouring, exact list of full triangles and their offsets. We use their **discrete** construction. The offsets depend on the directions incident to the endpoints, which can reveal information even if the original name is fixed. Also their unmodified square of side $`32L`$ places the whole routing to the left of its midpoint. Both issues need attention here.

Take the graph on $`2^p`$ names with the usual distinguished source. Delete loops. Set $`L=4\cdot 2^p`$. Replace zero by rank zero and each nonzero name $x$ by $`u(x)=3L/8+x`$. For every edge $`x\to y`$ replace it by

```math
u(x)\longrightarrow 3L/4+x\longrightarrow 1+y\longrightarrow u(y),
\qquad u(0)=0.
```

The three rank ranges are disjoint, and the two new interior vertices of an edge cannot be used on any other edge. Unused ranks are isolated. Missing proposals can point to self. All departures from original vertices go to larger ranks, and all arrivals at original vertices come from smaller ranks. In particular both incident direction parameters of the cited construction, whenever defined at endpoints, are positive. The crossing switches preserve the directions there even when they change partners.

Crop the square to side $`9L`$. The routes stay between $3$ and $`9L-6`$ in both coordinates by the cited construction, and the boundary patch is retained. Swap the names of colours zero and one everywhere to obtain the sign convention above. For $`a=9u(x)+3`$ the full triangle is in the cell with lower left corner $`(a-1,a)`$.

| Endpoint | Original colours in order $0,1,2$ have offsets from $`(a,a)`$ | Triangle after the colour swap |
|---|---|---|
| Nonzero source | $`(0,0),(-1,1),(-1,0)`$ | lower left, negative |
| Sink | $`(0,0),(-1,1),(0,1)`$ | upper right, positive |

The canonical source yields none. There are no further full triangles. At the central cut $`9L/2`$ every vertex of every listed triangle lies strictly in the half prescribed by the original first bit. This holds for **all** answers, with no path or partner supplied. The address and sign are fixed functions of the name and orientation. Pulling a polynomial back to endpoint indicators therefore does not increase its degree. Even the individual colour placements on each listed triangle are fixed.

There are two useful scales.

* At $`p=m`$, apply this map to the entire locality-two domain. A constant number of original proposal evaluations and mutuality tests suffice for each new local graph query, including at the new interior ranks. The cited colouring uses a constant number of such queries, comparisons, additions, shifts and divisions by fixed small integers on $`O(p)`$ bits. Constant divisors use a fixed set of remainders and a scan of the bits. Distance comparisons for the palette are local. Thus $`O(m)`$ bounded fan-in gates suffice, with fixed wiring for each input description and $`O(m\log(m+1))`$ printed bits including wiring. The side length is exponential in $m$.
* For a polynomial side take $`2^p`$ the least power of two at least $`4n^2`$. In **each** original half reserve $`n^2`$ sink names and $`n^2-1`$ nonzero source names. The left half also contains the root. Select any $`k\le n`$ sinks and $`k-1`$ nonzero sources, with $`k\ge1`$, and use a matching including zero. A list of at most $n$ edges gives the original proposals by parallel comparisons and selection with $`O(n\log(n+1))`$ gates. The entire label circuit has this order, with $`O(n\log^2(n+1))`$ printed bits. The side length is $`\Theta(n^2)`$. Padding the lists to a common capacity is harmless.

For the common-side promise all full faces lie in one half, and the answer is the bit of that half. The displayed constructions transfer the Boolean lower bound to both scales. At polynomial scale the larger pools are directly available with $`r=n`$ in the [long-grid proof](proof.md#the-long-grid). The upper bounds use only count balance. Thus Boolean and interval degree have orders $n$ and $`\sqrt n`$ respectively with no witness. One supplied full face makes this agreement question degree zero in the remaining indicators.

## Exact signed counting with cancellations

Let $`D=R_+-R_-`$ be the total sign on the right, using subscripts for signs. This symmetric linear expression already answers common-side agreement. On the full capped domain require instead **exactly** $`[D\gt0]`$, including mixed rows. Give the polynomial the addresses and signs of any $t$ distinct full faces for free. Its coefficients may depend on the supplied list. Require correctness for every legal list and set $`0\le t\le 2n-1`$. The worst-case minimum degree in remaining indicators is

```math
2n-1-t.
```

If the list includes $a$ positive and $b$ negative faces, the residual right sum lies between $`-(n-1-b)`$ and $`n-a`$. Interpolate the desired threshold, shifted by the known contribution, on those $`2n-t`$ integers. This also covers a completely supplied list.

For the converse take $n$ positive and $`n-1`$ negative faces with one independent choice of side for each. Use two reserved names for each choice, one in each half, and fixed pairs of slots in the matching. The ordered subdivision ensures every indicator is a literal or a constant on this cube. In the succinct setting we may use these same sparse matching circuits on the larger universe. This last test only needs $`2n-1`$ available nonzero names in each half. The matching lookup there takes $`O(nm)`$ gates. We do not require a locality-two implementation of this particular threshold cube.

A positive face votes one on the right. A negative face votes one on the left. The number of one votes is $`D+n-1`$. Fix $t$ of the slots, of which $`\lfloor t/2\rfloor`$ vote one, and supply their fixed addresses and signs. With $`B=2n-1-t\gt0`$ free votes the required function is a threshold at $`h=n-\lfloor t/2\rfloor`$, where $`1\le h\le B`$. Its full multilinear coefficient, by inclusion-exclusion counted by the number of zero votes, is

```math
\sum_{i=0}^{B-h}(-1)^i\binom Bi
=(-1)^{B-h}\binom{B-1}{B-h}\ne0.
```

Pascal's identity cancels the adjacent terms. This proves the lower bound even with position-dependent coefficients. No assertion about extracting the sign from an arbitrary circuit follows.

Two controls separate the roles of the boundary and cancellation. The exterior stays identical throughout the cube. The full signed seam sum, if supplied, determines $D$ by negation. With raw label access the seam has $`9L`$ unit edges, so direct evaluation costs $`O(L)`$ label calls, each costing at most a circuit evaluation. This is polynomial at the first small-grid scale and exponential in the address length at the succinct scale. It is an upper bound only. If neither half has both signs, all votes agree with the threshold as in [the relative boundary calculation](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works). On that restriction the symmetric linear form $`R_+-L_-`$ is exactly the threshold, and one supplied face already decides it. The exact degree formula above allows unrestricted cancellation. The [succinct seam result](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md) concerns printed complexity and different box promises.

## Checks and scope

[Signed.lean](Signed.lean) proves the linear extremum statement and the nonzero alternating coefficient. Both checked with the [same Lean environment](checks.md#coverage) and report only `propext`, `Classical.choice` and `Quot.sound`. [test_signed.py](test_signed.py) replays the discrete colouring and checks every potential full face, the signed seam identity, both half choices and changed pairings on 82 small grids with 624 crossing switches. It checks 4,096 coefficient cases through $`n=64`$. Reproduce from the checkout root with

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range
python3 -B "$d/test_signed.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Signed.lean")
```

The [v3 primary statement and proof](https://arxiv.org/pdf/2609.23879v3#page=28) are the source for the endpoint correspondence. The academic graph described in [the comparison record](checks.md#search-limits-and-next-decision) returned no citation or reference links under either the arXiv identifier or its DOI. The address normalization, transfer of degree and supplied-face tradeoff are deductions here. Priority is open. A distinct next test is to replace supplied full faces by selected seam labels and determine the tradeoff when the signed sum itself is unavailable.
