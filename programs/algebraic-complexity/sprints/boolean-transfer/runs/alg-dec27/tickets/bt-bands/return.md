# Sparse grid parity with unrestricted dependence inside bands

**GRID · formal · candidate · 27 December 2026 UTC.** Deleting the local rank hypothesis still forces excess $`\Omega(\max\{d,kr\})`$ for polynomial total extension dimension and bounded band span. The unresolved case is an unbounded per-table cap $`k=O(r)`$ at linear excess. We found a limitation of the rank method even after testing every separated path placement. We do not know a circuit for that full promise.

## Exact scope and decision

Use [model (1)](gap.md) throughout. On the square of side $r$, let $`d=r^2`$, $`Q=q+2`$ and $`\log_2 q\ge d^3`$. We require parity of compatible assignments over $`\mathbb F_2`$ with at most $k$ enabled tuples per vertex, including blanks. The degree $`d+h`$ is that of the output after all cancellations. The binary arithmetic DAG has free affine leaves and reuse. In addition, on **all** Boolean inputs its function is a sum of projected products on horizontal or vertical bands of bounded span. A summand can mix orientations and has its own finite extension. Their dimensions sum to $`R\le Q^{O(1)}`$. The lower bounds allow arbitrary local functions, irrespective of their gate count. All constructions charge for them.

* **Excess on the actual grid.** The [gap argument (2)–(4)](gap.md) at `77edfeac6e63c1d4d8e74ac970d3f997bbd28b37` gives $`h=\Omega(kr)`$. Purely horizontal products can be tested by vertical paths. For mixed products the paths run together along a diagonal so that *both* orientations have limited variation in height. For each surviving choice of high filters an empty interval splits the two terminal groups, unless enough vertices pay the extra $k$ units of degree. This excludes linear excess whenever $`k/r`$ is unbounded.
* **The area term.** The same circuits agree on the at-most-one promise. Use (2) with cap one and the [short disjoint paths of the earlier proof](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#one-test-for-all-band-positions), giving $`m=\Omega(d)`$ paths for fixed span. Every high filter now expands into at most $`Q+2`$ settings, namely dense, blank and all singletons. At every common setting the terminal matrix has rank at most $R$. There are at most $h$ high tables in each term. Consequently

```math
 Q^m\le 2^{2d}R(Q+2)^h,\qquad
 h\ge\frac{m-\log_Q R-2d\log_Q 2}{\log_Q(Q+2)}=\Omega(d).
 \qquad (15)
```

This recovers the one-entry consequence of the earlier bound directly, with no preprint premise. Combining the two tests gives the claimed lower bound. It does not give a general Boolean circuit lower bound.

* **Locality restoring the larger cost.** In [equation (5)](gap.md#a-stronger-consequence-with-limited-access-to-terminals), count the distinct start terminals seen collectively by the factors containing one interior vertex. A constant bound suffices for $`h=\Omega(kd)`$, even with unrestricted rank against the other interior tables. Bounded span in both coordinates of each factor is one sufficient condition. A limit on occurrences alone permits a factor to see an entire row.
* **A control with highly uneven weights.** [Formula (11)](allpaths.md) gives polynomial size and degree $`O_a(d)`$ for every input with at most $ad$ enabled bits in total, for fixed integer $`a\ge1`$. This is the right order of excess by (15). A table can use far more than $a$ entries. Summing differences of local caps avoids selecting a profile from the input. The earlier [fixed-cap construction](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/circuit.md) still applies to every fixed $k$.

## Why the short-path proof stops

1. [Individual corrections (6)–(7)](selectors.md), at `a35beea1cae04877042d743ed448e4cc46943202`. A shared table can carry $k$ independent labels in its high-filter contribution. A circuit identically zero on the sparse domain has terms of rank $`Q^{\Omega(d)}`$ in the expansion, cancelling in pairs. One such circuit works simultaneously over a family of displacements and its transposes at polynomial gate cost. A separate control passes their summed tests but fails an exact one-hot input.
2. [Combined scalar rules (8)–(9)](moments.md). Even after reusing evaluations across terms, a rule symmetric in the labels of each table, normalized on singleton supports and killing every forbidden weight profile, needs more than $`Q^m`$ evaluations when $`k\le r`$, the number of internal vertices is at least $`m+1`$ and $`h\ge2(m+k)`$. Thus just summing the evaluation ranks cannot give the required contradiction there. An asymmetric rule is outside this argument.
3. [Every placement (10)–(14)](allpaths.md), at `779d420e95529ee7e6473f3bdb815ae38c4c00eb`. For $`2\le k\le r`$, one span-one horizontal circuit agrees on the entire bounded-total domain above and passes **all** the summed identities for vertex-disjoint simple paths of length at least two, including all separated placements and all labels. This uses the equal-label test with common default zero. The circuit can err when each table enables $`a+1`$ entries, for $`a+1`$ a power of two at most $k$. The construction pays for tables carrying several indices at a time, with at most $`p/k+r`$ such tables for $p$ internal vertices. Testing the rank of the final identity, even with arbitrary displacement, loses information about the original sparse coefficients. The [transfer calculation (16)–(18)](cost.md) also bounds the time to obtain the constants of all the path corrections by a polynomial in the alphabet size.

These controls do not claim that the wrong circuit is a cheap extension on every sparse input of the pinned paths. A distinct next test would retain the **individual** sparse subsets at internal vertices, or allow independent permutations of incoming and outgoing labels at each of them. The placement correction uses the same label twice and integrates each table separately. The first unresolved implication is from all sparse evaluations to a cost that survives joint dependence on entire rows.

## Source and verification status

The [parent at 69dc3e1d7](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/return.md) remains unchanged. Its local rank condition is absent here. The current hand arguments and controls have no external conjecture as a premise. Independent review and priority determination remain open.

* [Goldman, 2 December 2026 draft](https://zenodo.org/records/24754647), Lemma 4.1 and Theorems 4.2 and 8.1, supplies the subset interpolation and one-entry agreement comparisons. The source PDF matches the [program ledger](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/2026-12-27-search.md#version-checks-on-recent-deposits). [Cui and coauthors, Theorem 3.8](https://arxiv.org/pdf/1508.04644#page=10), use equal-label routing on disjoint paths. [Forbes, Kumar and Saptharishi](https://arxiv.org/abs/1605.04207) treat functional lower bounds under different restrictions.
* The mixed differences over a total cap in (11) use the familiar Smolyak summation pattern, as in [Chen and Schwab, equation (3.3)](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports2014/2014-36_fp.pdf#page=10). Here stabilization on a finite Boolean input gives an exact identity. The rank calculation in (8) uses the familiar moment matrix argument cited there. The proposed contributions are the geometric and locality estimates, the simultaneous displaced controls, the scalar filter obstruction and the application of stabilized cap differences with the correction for all placements.
* Searches included the program and historical indices, functional lower bounds, Boolean interpolation, matrix-valued polynomials, tensor network rank and sparse interpolation. Local historical vectors were stale. The academic index reported S2AG CS through 10 November, arXiv through 25 December and July Crossref links. Reference and citation lookups included the path result under preprint and journal identifiers and the Chen–Schwab journal record. The local index did not resolve the Goldman deposit's corpus identifier. These checks cannot establish priority.

[Gap.lean](Gap.lean) proves `BandGap.separator` and `BandGap.mixed` for finite height lists and two possible band directions. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [Average.lean](Average.lean) proves `BandAverage.recover`, the simplex sum of mixed differences under the zero-boundary and cap-stabilization hypotheses. Its reported axioms are `propext` and `Quot.sound`. Lean 4.19.0 with `Std` was used. The realization of the hypotheses by (10), grid geometry, filtering, rank arguments, gate accounting and simultaneous routing remain hand proofs.

Run from the repository root.

```sh
t=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands
for name in geometry selectors moments allpaths cost
do
    python3 -B "$t"/"$name".py
done
(cd lean && ~/.elan/bin/lean "../$t/Gap.lean" && ~/.elan/bin/lean "../$t/Average.lean")
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

* [Geometry](geometry.py) checks 1,199 horizontal and 4,598 mixed instances, a bypass on straight paths and 32 equality chains.
* [The selector replay](selectors.py) checks 152,832 joint table settings, 128 distinct terminal patterns, 512 isolated choices of shared pairs and 630 seeded displacements.
* [Moment tests](moments.py) cover 904 exhaustive small profile and threshold combinations, 45 seeded profiles and an asymmetric failure of the cancellation step.
* [The all-path replay](allpaths.py) checks 240 total-weight inputs, with 151 exceeding the corresponding local cap. It compares the two small-grid failures and the unary cancellations through weight 32. The filter checks use 46 three-by-two layouts including the empty one. With three labels no aggregate entries needed correction, while with four labels 216 of 1,440 did. The replay checks matching contributions, the signatures excluding other layouts, and 32 further class and regrouping products. The finite controls include parameters outside the asymptotic regime.
* [The transfer replay](cost.py) compares 924 local matrices with direct Boolean evaluations. Of 72 paired tests using different local orderings, 11 have a nonzero off-diagonal entry.
