# How much of an ordering identity can be repaired cheaply?

**PRIMAL candidate for independent review.** The bounded-interval construction extends to several larger domains. A very specific set of its remaining failures already carries the whole leading-exponent question. The unrestricted upper coefficient stays at $`1/2`$.

Take one bit per pair of $n$ labels. A column fixes an outgoing winner star or a directed triangle, together with any additional comparisons in either direction. Use a single finite signed list with value one pointwise on the specified tournaments. We count every fixed comparison in the degree, discard contradictions, merge identical columns and charge both support and absolute coefficient mass. There is no oracle for the promise, auxiliary variable, randomness in the list or error allowance. Write $`L=\log_2 n`$.

## Decision on mixed inputs

[Equations (20)–(22)](copies.md) give the strongest obstruction. Make two ordered blocks in the complement of the fixed exceptional set, using the same unknown winnerless tournament on $m$ labels in each. Replace every label in each block by a fixed transitive group of $`q=\lceil L\rceil`$ labels, keeping the comparisons between groups constant on group pairs. Use a transitive suffix to fill out the split in the proof. Here $`m=\Theta(n/L)`$. There are at least two cyclic components. Every cyclic component is nonregular and has minimum internal indegree at least $q$.

* On just these mixed inputs, the [earlier simultaneous list](exceptions.md) is zero. The least cost of supplying the missing value one there equals the optimum on winnerless tournaments of order $m$, even at a common degree cap. Every surviving term collapses to a single permitted term on the smaller tournament, regardless of how many blocks it reads. The reverse direction reads one representative from each group of the first block.
* Requiring the smaller identity on **all** tournaments increases either cost by at most a factor $`m+1`$ plus $m$ bare stars. This step can add $`m-1`$ comparisons per term. At unrestricted degree it gives equivalence of the leading $`L^2`$ exponent on these mixed inputs and on all inputs, for real, rational or integer lists. In particular even on this family the [checked lower bound](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` implies real mass at least $`2^{(1/4-o(1))L^2}`$. That estimate is a comparison. The equivalence is elementary.
* The first missing implication is a way to pay for these inputs below the direct insertion exponent. A test confined to regular tournaments misses the entire family.

## What can be paid for

1. [Arbitrary tails](coherent.md). For $`3\le K\le n`$ the earlier rational list already works if the leading strongly connected component has at most $K$ vertices, with no restriction below it. A fixed priority order followed by subset inversion gives an integer identity of degree $n$, support and mass at most $`n+3^K\binom nK`$. Equation (6) counts both signs, support and peak coefficient exactly. Its key hypothesis is that projecting away all labels below a winning set preserves the ordered seed list with its surviving triangles.
2. [Regular tournaments as well](joint.md). On odd $`n\ge2K+3`$ the same degree and asymptotic mass suffice on the preceding promise **or** any regular tournament. Use one rational list with common denominator $`(n^2-1)/8`$. Equation (11) also covers prescribed positive cycle counts under its minimum loss hypothesis. Different choices of the statistic are separate constructions.
3. [Exceptions and arbitrary cross comparisons](exceptions.md). Permit higher degree. In addition to the small leading component and regular cases one list covers small leading size on the complement of a fixed exceptional set, with no constraints on any edge incident to that set. It also handles an unknown vertex with few losses. By [the union construction](copies.md) we can further include **all** inputs where a prescribed $m$-set has no winner.
4. Specifically, for sufficiently large odd $n$, take $`K=3`$, the largest even $`b\le\sqrt n`$ fixed exceptions, a designated center among them, at most $`h=\lfloor L^{1/3}\rfloor`$ losses in the low-loss test, and $`m=\lfloor\sqrt n\rfloor`$ prescribed representatives outside the exceptions. The resulting union has a rational list of $`\log_2`$ mass and $`\log_2`$ support at most $`(1/8+o(1))L^2`$. Its degree is at most $`n+(n-b)+(2h+2)n+m-1`$ and its denominator divides $`(n^2-1)/8`$. This is a different scale of $m$ from the hard family. The corresponding integer construction omits the guarantee on regular tournaments.

**Failure even after this last enlargement.** Keep the prescribed $`\lfloor\sqrt n\rfloor`$ labels outside the exceptions but reserve them in the transitive suffix, just before the exceptional set. In the first test above take

```math
m=\left\lfloor\frac{n-b-\lfloor\sqrt n\rfloor}{2\lceil L\rceil}\right\rfloor .
```

The designated center still lies in the tail. Every tournament on the prescribed representatives is now transitive, so its local star sum is one and the new direct summand is zero. The enlarged list therefore still vanishes. Equations (20)–(21) apply with representatives of the hard family drawn instead from the first large block. The same change of size works since $`m=\Theta(n/L)`$. Reserving any fixed union of $`o(n)`$ labels in this way also defeats repeated uses of this local-winner test confined to that union.

## Two constraints on further corrections

[Regular inputs](regular.md) show that dense corrections are expensive even without the need to retain earlier successes. For odd $n$ and $`3\le d\le n`$, if every added term fixes **at least** $d$ comparisons, the optimal real mass to give one on all regular tournaments alone is

```math
\Theta\left(2^d\sqrt{\frac{n-d+1}{n}}\right).
```

This includes arbitrary longer refinements. A rational list attains the estimate. In particular the old lift, which is zero on regular inputs at $`n\ge2K-1`$, cannot be extended economically by adding only spanning terms. Some term of any correction competitive with direct insertion must fix at most $`(L^2+L)/2+O(1)`$ comparisons on these odd sizes.

[The minimum indegree test](loss.md) goes in the other direction. On **all** tournaments of minimum indegree at least $`q\ge1`$, $`n\ge2q+3`$, the least possible maximum degree is $`n-q+1`$. This holds even for real signs and is attained integrally. Any full direct correction of the small leading-component construction therefore needs some term fixing at least $`n-K+2`$ comparisons when $`n\ge2K+1`$. More generally suppose every added triangle uses at most $d$ literals multiplied by an arbitrary scalar function of old list values on subsets deleting at most $b$ labels. Equation (13) forces $`d+b\ge n-K+2`$ for $`n\ge 2(K-1+b)+3`$. This permits arbitrary global star refinements. The two tests constrain different ends of the degree range. They leave the mass of a correction using both ends open.

## Evidence and comparisons

* The assigned starting points are [the deletion inverse](../ge-primal-sharing/lift.md) at `f1a032d51733060ecfbd2f1223356a5cec79f05e` and [the limit of the path tests](../ge-primal-sharing/record.md) at `c28ee9f12b9e91440b1e98184f19d3a22a3a7fcf`. The latter's [transitive groups](../ge-primal-sharing/groups.md) use a signed law on group comparisons. The reduction here identifies multiple copies with one freely varying input. [ORDER's earlier chain construction](../ge-order-components/boundary.md) at `1d61a678586052fd2fa7397a4c2a6ac7db751883` already supplies equality on small leading components using potentially larger degrees. The new list keeps degree $n$ and gives the merged coefficients.
* The unrestricted upper used here is [direct insertion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937`, with signed unit coefficients, mass and support $`2^{(L^2+L)/2+O(1)}`$ at degree $n$. [The seed](../ge-primal/proof.md) is pinned at `bd69bae5f5b897701484e3b7e60b639450b4a55f`. [The sharper real lower estimate](../ge-order-peak/exact.md) at `23815365fee47d73d610e1388f72c4366eb44aac` and [the deletion bound](../../reports/2026-12-26-053558-truncated-mass.md) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` have separate proof obligations from the reviewed leading constant.
* [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, Theorem 32 and section 4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the original benchmark $`2^n-n`$. [The preprint, section 4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports 52 at six labels, below direct insertion's 56. All claims here concern pointwise literal lists. The promised upper bounds do not give a formal unrestricted Nullstellensatz proof at those costs.
* For the regular estimate see [McKay, Theorem 3.1](https://users.cecs.anu.edu.au/~bdm/papers/rt.pdf#page=4) for central enumeration, [Isaev, Iyer and McKay, Theorem 24](https://arxiv.org/pdf/1908.01309#page=21) for fixed Eulerian patterns, and [the later cumulant estimate, Theorem 1.1](https://arxiv.org/pdf/2309.15473#page=3) for Eulerian orientations. Our Fourier proof includes unbalanced prescribed directions, even when one row is nearly exhausted.
* The [previous search record](../ge-primal/record.md) at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe` includes the 25 December 2026 citation ledger with two citing records. This follow-up used shared semantic and lexical searches on leading components, deletion, transitive groups and regular orientations, plus targeted web searches. The papers and programs indices supported vectors. Several local indices used lexical fallback. The offline academic check used S2AG CS of 10 November 2026, July 2026 Crossref links and arXiv metadata through 25 December 2026. Both preprint and proceedings identifiers were checked for references and citations. S2AG still missed the ICALP DOI. For `1908.01309` and `10.37236/8929` the graph found two citing records and no references. These sources have limited coverage, especially outside computer science. Priority remains open.

## Reproduction

| Revision | Argument and tests |
|---|---|
| `dcdc4ca1fafe2fe039e70e810c5df4e4d4a64441` | [Projection and inversion](coherent.md), [Python](coherent.py), [Lean](Cut.lean) |
| `a32363223523b040510ede36255db9dafc2aa5db` | [Regular price](regular.md), [Python](regular.py) |
| `b0c24e24d24e1fa5e26c4edd87162ef965d2449e` | [Adding regular inputs](joint.md), [Python](joint.py) |
| `d0bde11740a06a8320203ca2878a1908036b56b1` | [Indegree and maximum degree](loss.md), [Python](loss.py), [Lean](Loss.lean) |
| `bb39943d5fd7ff5e8eb6d80fc38183e91f7e5e17` | [Split and low indegrees](exceptions.md), [Python](exceptions.py) |
| `ab9d526d1421cbd7f9c5d978572cb9adbc87afdf` | [Mixed reduction](copies.md), [Python](copies.py) |

From the repository root with the pinned Git objects, Python 3.14, Lean 4.19 and sibling Mathlib checkout available, run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-intervals
for name in coherent regular joint loss exceptions copies; do
  python3 -B "$d/$name.py"
done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Cut Loss; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

These are author tests. The finite checks include exact projected lists, signed merges, every regular tournament through seven, Hall obstructions through seven, all six-label inputs for both union tests, and all one-literal extensions of all violations in the 21-label projection test. The proofs specify the exact parameters. Lean checks subset inversion and truncation given locality, the Hall incidence inequality and the maximal-monomial argument on a supplied free cube. Each of the five `#print axioms` reports gives `propext`, `Classical.choice` and `Quot.sound`. The tournament projections, construction of the free cube, pricing formulas and Fourier bounds remain hand proofs.

**Next decision.** For review, attack the all-pattern regular estimate at an almost fixed row and the mixed projection with conflicting literals in different blocks. For a new upper argument the required test is an improvement on the prescribed copies at logarithmic group size, paying for all short and long corrections in a single list. Success on bounded leading components or regular inputs alone no longer addresses that test.
