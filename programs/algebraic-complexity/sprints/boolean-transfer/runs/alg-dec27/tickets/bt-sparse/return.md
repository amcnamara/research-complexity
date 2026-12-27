# How many entries can each grid table enable?

**GRID · formal · candidate · 27 December 2026 UTC.** Every fixed positive sparsity bound allows polynomial size at any fixed positive fractional excess degree. Unbounded sparsity rules out that combination for the strip computations specified below. The unrestricted arithmetic DAG question at linear excess remains open.

## Decision

Let the side $r$ grow, $`d=r^2`$, $`Q=q+2`$ and $`\log_2 q\ge d^3`$. Each vertex of the nearest-neighbor grid enables up to $k$ tuples of incident edge labels, possibly none. The output is the parity of all consistent choices. We count binary arithmetic gates over $`\mathbb F_2`$ with free affine leaves and reuse. The cap $`d+h`$ is on the final polynomial after cancellation. Both new bounds are deterministic and unconditional within their specified models.

* [Construction (1)–(3)](circuit.md), initially published at `a556c2e5637f4824733daf184330b70fe4208154`. At strip span $L$ with $`s\le d/L`$ shared vertices the degree is at most $`d+ks`$. A truncated Lagrange polynomial matches the two copies of each shared vertex on just its enabled tuples. The cost includes $`k^s`$ joint choices, $`Q^{O(L)}`$ work per choice up to polynomial factors, and binary simulation of finite-extension arithmetic. Every fixed $k$ therefore works at $`h=\lceil\epsilon d\rceil`$ for any constant $`\epsilon\gt0`$. The same degree estimate for slowly growing $k$ costs polynomial size at fixed $L$ when $`s\log k=O(\log Q)`$.
* [Obstruction (4)–(8)](barrier.md). Allow sums of products of horizontal or vertical band functions of span at most $L$, with arbitrary overlap and different partitions in different terms. Count total extension dimensions $R$ across summands. On disjoint paths group each product by the terminals its factors can see. At each interior table assume at least one grouped side has flattening rank at most $`Q^c`$ in that table against its other arguments. The decomposition must represent the circuit off the promise too. For $`r\ge8(L+1)`$ the necessary inequality is

```math
 \log_Q R + 2d\log_Q 2 + c\lfloor h/k\rfloor \ \ge\ \frac{d}{64(L+1)} .
```

For bounded $`L,c`$ and polynomial $R$ this requires $`h=\Omega(kd)`$. Conversely at $`h=O(d)`$ with $`k\to\infty`$ and fixed $`L,c`$, it forces $`R\ge Q^{\Omega(d)}`$. This covers the construction, including substitutions of other local vectors with polynomial length and bounded multilinear uses. The proof takes the degree bound **after** all cancellations, then charges ranks to individual terms only on the surviving sets of tables. The growth of $R$ alone is a bound on the representation. No step bounds that quantity in terms of unrestricted DAG size.

**Full cube.** Already $`k\ge Q`$ forces $`R\ge Q^m`$ for the $m$ disjoint paths of the obstruction, without any degree or table-rank restriction. For *arbitrary* circuits, if $`k\gt h`$ then summing over masks that blank any subset of tables extends the answer to the cube at the same degree and at most $`2^d(S+1)-1`$ gates for original size $S$. At $`k=h`$ a single extra monomial defeats this completion rule. A general lower bound at linear excess on the cube would need an additional argument.

## Relationship to earlier results

The [earlier threshold record and its premises](https://github.com/amcnamara/research-complexity/blob/9ef75adcdb7945b5d330f9afded7ff617e97d1de/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/return.md) stay unchanged. Its conditional superpolynomial cost at $`h=o(d)`$ applies to every $`k\ge1`$ by restriction to one-hot inputs. Together with (1) this gives the conditional linear-excess threshold for every fixed positive $k$. The present interface bound uses no varying-cut or Euclidean pricing assumption. Independent review of this extension is outstanding.

* [Goldman, 2 December draft](https://zenodo.org/records/24754647), Lemma 4.1 and Theorem 4.2, give the subset interpolation and set-multilinear extraction used here. Theorem 8.1 supplies easy grid agreement with at most one enabled tuple at degree $`d+|E|`$. Section 10 asks about the degree gap and the whole cube. Extending exact agreement to several entries and pricing the extra corrections address an intermediate domain.
* [Tickman, v1](https://zenodo.org/records/24810625), Theorem A(iii), gives easy at-most-one evaluation for a different family despite large balanced flattening ranks. These two source PDFs were checked again against the hashes in the [program search record](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/2026-12-27-search.md#version-checks-on-recent-deposits). [Forbes, Kumar and Saptharishi](https://arxiv.org/abs/1605.04207) study functional computation at restricted depth. Our hypothesis concerns how a table enters two groups, with no depth cap.
* [Cui, Freedman, Sattath, Stong and Minton](https://arxiv.org/pdf/1508.04644#page=10), Theorem 3.8, already route equal labels on disjoint paths to attain high rank. The path assignment, Lagrange interpolation, subset inversion and elementary rank bounds are standard. The proposed contribution is the degree tradeoff from combining sparse matching with the bounded expansion (8) and a single path placement for both band directions.
* Searches covered program and historical records, the local academic index and external sources under functional lower bounds, sparse interpolation, one-hot inputs, grid state sums and tensor network rank. The local index reported S2AG CS through 10 November 2026, arXiv through 25 December and July Crossref links. Citation and reference lookups under arXiv and DOI identifiers were partial, with no resolved S2AG identifiers for the December deposits. Priority remains open.

## Reproducibility and remaining proof work

[Lean checks](Filters.lean) use Lean 4.19.0 and `Std`. `SparseGrid.filterExpansion` proves the XOR expansion (8) for lists of interior monomial weights after exterior full-support filtering. `charge` proves the degree cost. For binary factors, `separate` proves that contracting a product with independent one-table linear functionals leaves a sum of separated products indexed by tuples of the provided row bases, allowing the chosen side to vary. `tupleCount` gives the product of basis sizes. `#print axioms` reports `propext` for the count and `propext` and `Quot.sound` for the other three. The connection from circuits to multilinear coefficients, choice of actual bases from ranks, field extensions, grid embedding and final rank comparison are hand arguments.

[Selector replay](selector.py) checks 18,944 active pairs at $`k=1,\ldots,8`$, three conflict patterns at multiplicities 1 through 24, and 9 adversarial plus 128 seeded three-by-three grids using a binary alphabet. The earlier product without matching failed on 18 seeded inputs. The new selector agreed on all, before projection to a single binary coordinate.

[Filter replay](filters.py) checks 11,440 prefix-selector and cancellation coefficients, 153 path packings and all 64 internal settings for two three-label paths. Two summands have a nonzero projection high in both tables which cancels in the sum. A further 96 tests on matrices of side 19 reach rank eight under three alternating binary basis choices. The whole-table completion check covers 256 cases at $`h=1`$, then exhibits failure at $`h=k=2`$. These finite tests support the proofs and use parameters outside the asymptotic regime.

Run from the repository root.

```sh
evidence=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse
python3 -B "$evidence/selector.py"
python3 -B "$evidence/filters.py"
(cd lean && ~/.elan/bin/lean "../$evidence/Filters.lean")
node graph/github_math.cjs "$evidence"/*.md
node --test graph/test_markdown_math.cjs
```

A distinct next test would relax the table-rank assumption (5) for products of overlapping bands. Small rank at each fixed interior input does not imply the needed bound on variation. A design that couples many interior tables before reaching either terminal group is the first case left out.
