# Integer symmetry with twice as many rows as holes

**Candidate for the [surplus question](../../../../../../OBLIGATIONS.md).** A single integer list invariant under all independent permutations of the rows and holes on the full $`2n\times n`$ Boolean board achieves

```math
J\le M\le 3^{n^2}2^{O(n\log(n+1))}, \qquad D=2n^2.
```

Here $J$ counts distinct nonzero masks after merging, $M$ sums their absolute integer coefficients and $D$ is the largest number of cells fixed by any one mask. This saves an exponential factor in the area over the $`4^{n^2}`$ point expansion. **The unrestricted factorial-scale question remains open.** The new obstruction below applies to a class of constructions. Neither the support nor the mass minimum is identified.

Each mask fixes an empty row, two marks in the same hole on different rows, or two marks in the same row on different holes. It may impose any further positive or negative literals. Equal masks merge even across sources. One coefficient vector must sum to one pointwise, with no promise, approximation, auxiliary variables or uncharged refinements. The upper bound works even without the third type of violation.

## What changes

[Coset sums](cover.md) at `674259a29868cb3746ba2ce016d282c7da73615e` give an integer normalization without dividing the target. For each prime through $n$, use a row rule with cyclic blocks of that prime size. Take the common rule across all rows before summing over translates on the holes. The indices have gcd one. [Cyclic descents](limit.md) at `d83a42eb9ce1ed9483182c3d6a0f237150e7bdc1` improve the rule on odd blocks. Inclusion-exclusion needs only sets of nonadjacent descents and the all-one case. The bound counts even unmerged unit copies, including the cost of the integer combination. The term fixing every cell zero survives, so this construction pays full degree.

The [projection argument](limit.md) proves a limitation even with arbitrary integer cancellations. Suppose an integer list for the product of row hits is invariant under the hole permutations and forces a positive in every row of every term. Modulo two, retain masks fixed by all flips within canonical pairs of holes, identify partners in each row and set a leftover hole to zero. If the retained coefficients respect independent permutations of the pairs **separately on each row**, put $`a=\lfloor n/2\rfloor`$ and $`k=\lfloor a/3\rfloor`$. Then

```math
M\ge J\ge \left(\binom{a}{k}\right)^{2n}=2^{\Omega(n^2)}.
```

Every combination of the indicated coset sums with individually invariant row rules has this property. Of the cosets for the prime two, only the canonical pairing survives. Contributions from odd primes vanish. A tensor product of line functionals forces one large orbit simultaneously across all rows. Empty-row inclusion-exclusion leaves it intact. Global symmetry alone permits masks requiring one common pair across all rows, whose folded orbit violates the extra independent action. General lists can also use masks missing positives on some rows.

## Baselines and adverse controls

At `cff7bea3d3714981dc8170dc927aec94b071d14f` the [coupled rotation](../ge-primal-actions/action.md) gives, for powers of two $`2\le t\le n/2`$,

```math
M\ge J\ge\binom{n}{t}\frac{(2t)!}{2^t}.
```

A fixed active refinement has to preserve all the forced paired marks, including when it contains other violations. Taking the largest such power gives $`2^{\Omega(n\log n)}`$. The [degree test](../ge-primal-actions/blocks.md) forces degree above $`n^2`$ and full degree for $n$ a power of two. A [single axis](../ge-primal-actions/single.md) permits integer support and mass $`2^{O(n)}`$. The [joint rational list](../ge-primal-actions/rational.md) has support $`2^{O(n)}`$, linear denominator bit cost and functional mass $`(3\sqrt{\pi}/2+o(1))n^{5/2}`$, with the unrestricted real price checked [separately](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`. Even for the product of hits, first marks in a named order cost $`n^{2n}`$ under row permutations. Rational averaging over orders keeps this mass with at most $`n!\,n^{2n}`$ terms.

I wrote the parent and predicted at the opening checkpoint from `46ef0b54e2c0cf2b16b4e1cefa9488bddd1cac0b` that prime subgroups and integer recombination might achieve factorial cost. The normalization works. The extra symmetry of the product rules defeats that prediction for this construction. A next test is to couple choices across rows and measure whether the folded list still needs a large orbit when only simultaneous pair permutations are required.

## Prior art and status

[Potechin and Zhang, ICALP 2024, Definitions 5–9, Proposition 12 and Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=17) provide the cost framework and a plain pigeonhole construction. The induction uses a split of named holes and an initial segment of rows. [Tripodo, v1, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) supplies the line-count method in the real comparison. The new charge here is for an explicit invariant **integer** vector after all refinements and merging. Neither selecting an order nor averaging over orders gives that guarantee at the same cost.

[Dawar, Grädel, Kullmann and Pago, MFCS 2025, Example 6 and Section 6.3, Theorem 20](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.40/LIPIcs.MFCS.2025.40.html) and [Zhou, v2, Theorem 1](https://hexagonmath.org/pdf/2612.06604v2#page=2) address symmetric linear IPS, with row-sum equations and formal axiom inputs. Gate counts for rational circuits leave the integer expansion cost here unresolved.

**Priority open.** I searched the program, paper and local indexes for pigeonhole, symmetry, integer Nullstellensatz, orbit arguments and coefficient size. Local history vectors were stale. Academic coverage included the S2AG computer science snapshot of 10 November 2026, Crossref links from July 2026, arXiv metadata through 25 December and selected OpenAlex updates. Both citation directions were checked for arXiv 2205.03577 and 2504.16820 and the ICALP and MFCS identifiers. The latter two lacked resolved S2AG keys. Citation coverage and recent manuscript coverage are incomplete.

## Replay and review boundary

Run from the repository root with Python 3.14 and Lean 4.19.0.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-joint
python3 -B "$d/orbits.py"
python3 -B "$d/fold.py"
PYTHONPATH="$d" python3 -B - <<'PY'
import orbits
original = orbits.line
def with_descents(n, p):
    assert n == 3
    if p == 2:
        return original(n, p)
    assert p == 3
    return {(1,1,1): 1, (1,0,2): 1, (2,1,0): 1, (0,2,1): 1}
orbits.line = with_descents
orbits.exact(3)
PY
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Cyclic.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[orbits.py](orbits.py) checks the first construction on all inputs and adjacent axis swaps at two and three holes, line lists through twelve, selected cyclic partitions through seventeen and index arithmetic through one hundred. At three holes the first construction uses mass 478,573, exceeding the point expansion of 262,144. [fold.py](fold.py) separately checks the improved cycle lists at lengths 3, 5, 7 and 11, fixed cosets through eight holes and binary ranks through line width eleven. The inline replay replaces the three-cycle list by the all-one word and three disjoint descents, where the digit 2 denotes a free cell. The same full-board check of the improved rule at six rows and three holes gives support 20,539, mass 28,735, peak 4 and degree 18. [Cyclic.lean](Cyclic.lean) checks descent existence, the adjacent conflict and recombination given the scalar relation and targets. The three declarations use at most `propext`, `Classical.choice` and `Quot.sound`.

**Review requested.** The subgroup counts, signed price, fixed-mask projection, simultaneous tensor argument and full assembly are hand proofs by the author. Check in particular the projection *after merging* and the independent permutations it inherits from the chosen bases. A general lower bound would have to survive the common-pair control and terms that need only one violation.
