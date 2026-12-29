# The first cap that needs more than three times the scale

**Candidate for [mass](../../../../../../OBLIGATIONS.md).** For every dyadic $`q\ge16`$ the first cap requiring more than $`3q`$ with even winding orders is **$`3q-1`$**. The minimum jumps from $`3q`$ to $`3q+2`$. **No cap realizes $`3q+1`$.** Knowing that the actual population is exactly $`3q-1`$ does give that intermediate value.

## Model and exact bounds

Use the [parent square and conventions](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/result.md#model). The split square has side $`9L`$, $`8\mid L`$, $`L\ge128n`$. The total winding is one. Write $`(A,B,E,F)=(R_+,L_-,L_+,R_-)`$ for the full triangle counts, $`k=A+E=B+F+1`$, $`D=A-F`$ and $`W=D-1+4q`$. After receiving one right negative face, with no seam reads or other inputs, choose a single deterministic binary expansion in

```math
 C_i(B)C_j(F)C_l(W),\qquad C_i(x)=\binom xi\bmod2,\qquad h\mid l.
```

Charge the maximum $`i+j+l`$ after cancellation. Take the least cost for each supply and then the worst supply. Require $`[D\gt0]`$ on every placement with $`k\le n`$ and $`3|2D-1|\ge2k-1`$. Off-promise values are free.

In fact for powers of two $`q\ge4`$ and $`2\le h\lt q`$ the answer is

| Cap | Minimum |
| --- | --- |
| $`2q+2\le n\le3q-h`$ | $`3q`$ |
| $`3q-h+1\le n\le3q`$ | $`3q+h`$ |

The [new construction](construction.md) proves the upper bound in the first interval, also at every smaller cap. The [parent construction](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/construction.md) and [eight rows](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/result.md#lower-bound-with-the-same-supplied-address) match in the second. The latter obstruction uses populations $`2q-h+1`$ and $`3q-h+1`$. It persists at larger caps. The new upper bound excludes any displacement of that obstruction below this threshold.

All lower tests here use the [independent positions](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound). Fix the very same first slot to a right negative, then place $`(A,B,E,F-1)`$ in the four pools of size $`2n`$ on the same square. Every row has $`F\ge1`$, $`A=F+W-4q+1\ge0`$ and $`E=B+4q-W\ge0`$. The parent construction realizes every choice of the required subsets. Thus no lower test combines responses selected for different supplies.

## Six rows for a right negative

Adapt the [six-row test](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#two-parity-tests) to this supply. Put $`k=2q+r+1`$ with $`1\le r\le q-2`$. For the following pairs $`(x,y)`$ take $`A=xq+r`$, $`B=yq`$, $`F=(2-y)q+r`$ and $`E=(2-x)q+1`$.

```math
 \text{Zero: } (0,0),(1,0),(0,1)
 \qquad
 \text{One: } (2,1),(1,2),(2,2).
```

Here $`D=(x+y-2)q`$ and $`2k-1\le6q-3`$, proving the margin. For each $`B=0,q,2q`$ in order, the two winding arguments are

```math
 (2q-1,3q-1),\qquad(3q-1,5q-1),\qquad(5q-1,6q-1).
```

Any column below order $`3q`$ sums to zero even without the restriction on $l$. For $`l\lt q`$ each pair cancels. For $`q\le l\lt2q`$ the middle pair cancels and the outer pairs agree in reverse order modulo $`2q`$, also in both counts. For $`l\ge2q`$ the count orders are below $q$ and the counts agree modulo $q$. The two interior windings each occur twice and the two extreme windings differ by $`4q`$. These cancellations follow from the binary digit test. The prescribed sum is one. This proves the first lower bound already at $`k=2q+2`$. [Six.lean](Six.lean) proves the claim for all finite sums.

## What happens if the population is known

Put $`k=3q-\delta`$, $`1\le\delta\le q-2`$. The exact order at this single population is $`3q`$ for $`\delta\ge2`$ and $`3q+h-1`$ for $`\delta=1`$. The earlier [terminal comparison](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/result.md#a-check-on-the-population-quantifier) gives $`2q`$ at $`\delta=0`$.

For the upper bound set $`a=\lceil\delta/3\rceil`$ and $`e=a`$ for $`\delta\ge2`$. For $`\delta=1`$ use $`e=C_h(W)`$. Take

```math
 C_{2q}(B+e)+C_q(B+e)(1+C_{2q}(W)).
```

The margin forces $`D-1\ge q-a`$ on ones and $`-D\ge q-a`$ on zeros, hence respectively $`B\ge q-a`$ or $`F\ge q-a`$. For $`\delta\ge2`$ use $`2a\le\delta`$ to see that $`B+e\lt q`$ forces zero and $`B+e\ge2q`$ forces one. At $`\delta=1`$ the only possible exceptions are a one at $`B=q-1`$ and a zero at $`B=2q-1`$. In the first case $`W=5q-1`$ forces $`e=1`$, and in the second $`W=3q`$ forces $`e=0`$. In the middle range $`q\le B+e\lt2q`$ both counts are below $`2q`$, so zeros have $`2q\le W\lt4q`$ and ones $`4q\le W\lt6q`$. This proves correctness. A constant shift preserves order by Vandermonde. For a bit shift use $`C_j(B+e)=C_j(B)+eC_{j-1}(B)`$, paying at most $`h-1`$ extra. The six rows give the lower bound for $`\delta\ge2`$.

For the remaining lower bound fix $`k=3q-1`$. Eliminate $`F=3q-2-B`$ by Vandermonde and $`C_j(-B)=(-1)^j C_j(B+j-1)`$ for $`j\ge1`$ using generalized binomials. This preserves total order and winding divisibility. Suppose the resulting $`P(B,W)`$ has order at most $`3q+h-2`$. Set

```math
 G(B,w)=P(B,w+2q)+P(B,w).
```

Since $`(1+X)^{2q}=1+X^{2q}`$ over the binary field, each winding order drops by $`2q`$ or vanishes. Directly from the promised pairs we have

```math
 \begin{aligned}
 G(B,3q-1)&=1 &&(q-1\le B\le2q-2),\\[0pt]
 G(B,3q)&=1 &&(q\le B\le2q-1),\\[0pt]
 G(B,3q)&=0 &&(0\le B\le h-2).
 \end{aligned}
```

In the first two lines the two windings are a zero and a one, with winning excess at least $`q-1`$. In the last line use the two zeros $`W=q+B+1`$ and $`W=3q`$. The former agrees with $q$ on all retained digits and with $`5q`$ on every allowed winding order since the budget is below $`4q`$. This uses no prescribed value outside the promise.

A binomial expansion of order at most $`s-2`$ in $B$ for a power of two $s$ has period $s$ and zero sum on each block of $s$ consecutive inputs. For the sum use Pascal telescoping and periodicity at orders through $`s-1`$. Thus agreement with a constant on $`s-1`$ consecutive inputs forces agreement everywhere.

Apply this with $`s=q`$ to $`G(B,3q-1)+G(B,3q)`$. A surviving term must have paid at least another $h$ in winding order, so the count order is at most $`q-2`$. The overlap forces zero and hence $`G(q-1,3q)=1`$. Next apply it with $`s=h`$ to $`G(B+q,3q)+G(B,3q)`$. The count shift costs $q$, leaving order at most $`h-2`$. The last two lines force one on $`0\le B\le h-2`$, yet at $`B=q-1`$ the sum is zero. This contradiction proves the fixed-population lower bound. [Fixed.lean](Fixed.lean) checks the order drops and contradiction given these three intervals after elimination.

## Scope and verification

The common expansions lift to labelled indicator polynomials by [coefficient extraction](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#the-polynomial). The [reverse projection](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#extracting-counts-without-averaging) preserves total order but does not impose winding divisibility. The extra cost proved here is specific to the stated basis. It gives no coefficient mass, shared gate or unrestricted decision bound. For $`p=\lceil\log_2(9L+1)\rceil`$ the parent grid uses $`O((n+p)p)`$ gates, $`O((n+p)p\log(n+p+1))`$ printed wiring bits and $`O(p)`$ supply bits. At polynomial $L$ the seam can be scanned in polynomial time. At $`L=4\cdot2^a`$ with $`n=\Theta(a)`$ it can be exponentially long even with $`O(a^2)`$ gates. Neither regime here grants access to the printed gates. The signed margin is separate from literal unanimity, where the supplied face suffices. Off-promise freedom yields no fully promised counting result.

I wrote the parent winding, interval and degree arguments. Before comparisons I predicted the direct jump at $`3q-1`$ and tested the competing possibility of an earlier obstruction or an intermediate step. At $`q=16`$ the common column span passed at cap 46 and failed at 47 through order 49. Dropping the top terms alone failed on 279 supplied quotient profiles at 46. The fixed-population comparison was motivated by separate small ranks and then checked at further scales. No proof uses these exploratory ranks.

Run `python3 -B products.py` and `sh check.sh` in this directory with the sibling math build. The construction check passed 176,295 boundary tests through scale 512, 1,225,542 rounded rows and 4,949,800 raw scale tests through $`q=64`$, including 44,806 direct expanded evaluations through sixteen. The separate fixed formula was checked on profiles through 64 during exploration. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the four modules individually with trust level zero and warnings as errors. The axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. [Transition.lean](Transition.lean) and [Extension.lean](Extension.lean) cover the new count arithmetic through both answers. The digit interpretation, polynomial expansion and cost, geometry, fixed upper formula, elimination and interpretation of the three fixed intervals are hand proofs. The replay driver combines the individual checks and was not rerun end to end during wind-down. No fresh grid replay or independent review was completed.

## Comparisons

The earlier [finer certificate](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/tables.md#certificates) reached $`11q/4`$ at cost $`3q`$. This result closes the interval using a sum of digit tests. [Schroeppel, HAKMEM item 128](https://w3.pppl.gov/~hammett/work/2009/AIM-239-ocr.pdf#page=63) gives alternating shifts for negabinary conversion. [Sun et al., ICALP 2020, Fact 2.10 and Theorem 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol168-icalp2020/LIPIcs.ICALP.2020.100/LIPIcs.ICALP.2020.100.pdf#page=6) give the binomial degree and digit background. [Plaza and Xiang, Theorem 8](https://arxiv.org/pdf/1612.08124#page=4) give the Bier basis for the earlier projection. The [signed endpoint correspondence, Section 4, Lemmas 4.3 and 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) is prior.

[Polynomial Representations of Symmetric Partial Boolean Functions, abstract](https://epubs.siam.org/doi/abs/10.1137/S0895480103433562) discusses prescribed Boolean levels. [Hegedus-type bounds, Lemmas 1.1 and 1.2](https://arxiv.org/pdf/2202.04982v4#page=3), [Srinivasan and Venkitesh, Theorem 1.6](https://arxiv.org/pdf/2111.05445#page=4) and [Xu et al., Theorem 5.1](https://arxiv.org/pdf/2611.38909#page=16) address weight-layer separation, symmetric vanishing or real degree enumeration. These statements do not specify this three-coordinate binary order with a winding restriction.

Lexical and semantic searches covered programs, history and papers on parity degree, signed thresholds, symmetric functions and digit conversion. The history index reported staleness. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) covered CS S2AG v2 of 10 November 2026, citing years from 2020 and abstracts from 2018, arXiv 316 through 25 December with additions, and July 2026 Crossref links. I checked up to four references and citations per direction for available preprint and publication identifiers, including both [conference](https://doi.org/10.1145/3357713.3384328) and [journal](https://doi.org/10.46298/theoretics.23.5) identifiers for the robust lemma. Several preprints had no local corpus ID and the Plaza and Xiang journal DOI was unresolved. The two older negabinary articles, geometry paper and symmetric partial functions paper had no local citation links. Separate editions and corrections remain incompletely covered. Priority is open.
