# Representations avoiding the scheduled sides

Supporting proof and verification for [the tolerance comparison](tolerance.md). All area sums in this note allow repetition. Zero terms from signed representations are dropped before building any graph.

## Available areas

Let $`P=\{W_j:j\ge1\}`$ be the entire schedule, including the slots that actually accept. It consists of odd numbers, $`W_1\ge3^p`$, and $`W_j\ge j^p`$ with $`p\ge15`$. Every positive side outside $P$ is available irrespective of the encoded language. We give uniform estimates avoiding **all** of $P$. Only the three-square assertion uses an ineffective constant.

Write $`r_d(v)`$ for the number of ordered signed representations of a nonnegative integer $v$ by $d$ integer squares, allowing zeros.

### Four summands suffice for every positive integer

For $`1\le v\le K`$ we have $`r_2(v)\le16K^{1/3}`$. Indeed, on the circle of radius $`R=\sqrt v`$, take $`\lceil 2\pi R^{2/3}\rceil`$ equal arcs. Three distinct integer points in one arc would have triangle area at least one half by the determinant formula. Yet the product of the three sides is at most $R$ since each chord is at most $`R^{1/3}`$. That product equals four times the area times the circumradius $R$, a contradiction. This is the classical short-arc argument, also given in [Rudnick's notes, p. 5](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/points%20on%20circles.pdf#page=5). At $v=0$ the same upper bound holds for $`K\ge1`$ since there is one pair. Fixing the first coordinate in a triple gives $`r_3(v)\le48K^{5/6}`$ throughout $`0\le v\le K`$.

[Jacobi's formula, Hirschhorn (1982), p. 61](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16D26E2474EC41A84BD6B9986662A6D3/S144678870002440Xa.pdf/div-class-title-a-simple-proof-of-jacobi-s-four-square-theorem-div.pdf#page=1) gives

```math
r_4(K)=8\sum_{d\mid K,\ 4\nmid d} d .
```

If $`4\mid K`$, represent $K/4$ by four squares and double each coordinate. All nonzero absolute values are even, hence available. Otherwise $`r_4(K)\ge8K`$. Exclude the representations with some absolute coordinate in $P$. There are at most $`K^{1/(2p)}`$ forbidden positive choices up to $`\sqrt K`$. Allowing for the position, its sign and all remaining coordinates, at most

```math
8\cdot48 K^{5/6+1/(2p)}
```

representations are excluded. There are none to exclude for $`K\lt W_1^2`$. Otherwise

```math
K^{1/6-1/(2p)}\ge3^{(p-3)/3}\ge81\gt48 .
```

Thus the count excluded is strictly below $8K$. This proves the four-square claim without an unknown cutoff.

### Exactly the requested number of positive summands

Fix $`a\ge7`$ and $`M\ge a+69`$. Reserve three copies of $25$ and $a-7$ copies of $1$. The remaining positive area is $M-a-68$. Use one through four nonscheduled squares for it, say $l$ of them. Split $4-l$ of the reserved copies by $25=9+16$. All these small sides are available. The sum has exactly $a$ positive terms. For $`K\ge 2h+71`$ this works with $M=K+1$ simultaneously as an existence statement for each $`7\le a\le2h+3`$. A particular graph uses one chosen value of $a$.

### Three summands and the finite exception

The classical three-square theorem allows a signed triple precisely when removing factors of four does not leave seven modulo eight. For $`4\mid K`$ all entries of any such representation are even by reduction modulo four. For $`4\nmid K`$ and $`K\not\equiv7\pmod8`$, use the unrestricted lower bound

```math
r_3(K)\gg_\varepsilon K^{1/2-\varepsilon}\qquad(\varepsilon\gt0).
```

See [Kurlberg and Rosenzweig, Section 2.2, pp. 12–13, equation (16)](https://people.kth.se/~kurlberg/eprints/arithmeticscars.pdf#page=13), [their preprint v1 (2015), p. 11, equation (15)](https://arxiv.org/pdf/1508.02978v1#page=11), [journal record](https://doi.org/10.1007/s00220-016-2749-x) and [Sums of squares, Theorem 5.1 and Section 5.0.3](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/SPE-Chap1.pdf#page=16). The latter explicitly discusses the nonsquarefree case. The hypotheses exclude residues zero, four and seven modulo eight. The ineffective constant comes from Siegel's theorem. No equidistribution assertion or unproved hypothesis is needed.

At most $`6\cdot16 K^{1/3+1/(2p)}`$ triples have a scheduled coordinate in absolute value. The exponent is at most $11/30$. Use $`\varepsilon=1/10`$ in the lower bound to obtain exponent $2/5$. This leaves a triple avoiding the schedule for all sufficiently large admissible $K$. Necessity of the residue test is unaffected by restricting sides. A positive $K$ representable by one or two squares is also covered by padding with zeros in the arithmetic argument.

The lower bound does not give an explicit list of possible exceptions. The elementary multiple-of-four argument matters here. An estimate requiring a large reduced part alone would allow infinitely many powers of four times a small exceptional part.

## Cost, prior comparisons and status

The four-square and three-square inputs are established results. Avoidance here follows by deleting coordinates, with the elementary circle argument written out above. [Sun, v10 (2019)](https://arxiv.org/abs/1701.05868v10) imposes restrictions on combinations of the summands. We need simultaneous avoidance of a sparse set of individual absolute coordinates. Neither a usual four-square representation nor choosing each coordinate separately guarantees that property.

[Chen, Müller and Yokoyama, v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) compare exact parameterized halting with the exponential classes. Our computation uses a fixed language and an explicit schedule. The previously [reviewed square compiler](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and its [multi-square predecessor](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) supply the parsers and clocks. No prior independent verdict on this choice of machine or the tolerances is assumed.

The comparison with [inclusive slack and small minorities](paths.md#what-the-earlier-results-control) fixes the size convention. The evaluations in ordinary counting spectra and repeated evaluations with a moving singleton are distinct. Compare [Benedikt, Kostylev and Tan, v2 (2024)](https://arxiv.org/abs/2006.01193v2) on ultimately periodic counting and [Analysis of Logics with Arithmetic, CSL 2026](https://doi.org/10.4230/LIPIcs.CSL.2026.27) on arithmetic constraints. A count of vertices satisfying a unary formula would require that the root could be retained during the whole original two-name evaluation. The [sprint triangle example](../../../../CONTROL.md) tests this substitution. The results here neither eliminate the mark nor give a decision method for arbitrary sentences.

I compared the programs and history index, semantic results, academic titles and source texts under bounded-degree spectra, two-variable counting, prescribed size, slack, sublinear minority, sums of squares and restricted representations. Search used the arXiv release 316 with local updates through 25 December 2026, S2AG CS v2 dated 10 November 2026 with citing records from 2020, and July 2026 Crossref links. The local preprint and publisher queries for Dawar–Kopczyński and Kopczyński–Tan returned two and six citing S2AG records respectively with no local S2AG references. Both editions of the three-square comparison and the Jacobi proof DOI lacked resolved S2AG links here. The historical and DOI vectors were stale. These incomplete comparisons leave priority open.

## Reproduction

[Threshold.lean](Threshold.lean) proves the two constructions, the unique residue requiring three squares, and eventual coverage from the shortfall criterion and the specified supply bounds. Its `Can` is the integer condition with $x=n/2$. Apply necessity only in the proved small-deficit range. For larger tolerances use monotonicity of actual witnesses. Lean 4.19.0 printed `propext` and `Quot.sound`. The theorem `transition` discharges the positive summand supply using `fill`, given the four-square assertion, closure under addition, a unit and both representations of $25$. The representation estimates, timer implementation, graph equivalence and machine-cost arguments are hand proofs.

[bands.py](bands.py) simulated both relays and physical stopping intervals at degrees one through three, indices one through nine and both stored bits. It checked 68,337 allowed sides in 54 tests, plus larger arithmetic examples. These small degrees test timing alone. The proof chooses a degree large enough for the source language and at least fifteen.

The arithmetic test generated clean counts directly from accepted areas and leftovers. It checked 5,620,008 even sizes counted across fixtures at both upper allowances, plus shifted and aligned tests. It used $`h\in\{5,9,49,97\}`$ and $`K\le6000`$. These are count parameters, without asserting the smaller parameters come from the graph compiler. Two adverse schedules suppress some or all sides congruent to three modulo eighteen starting at 21. Their available triples missed $883,1555,1891,3427$ despite passing the ordinary three-square test. I retained these failed comparisons. These denser surrogate schedules are outside the large-index estimate and give no exception for the actual machine.

From the repository root run

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance
python3 -B "$here/bands.py"
(cd lean && ~/.elan/bin/lean -t0 -j1 -DwarningAsError=true "../$here/Threshold.lean")
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
