# SHARE result on one-output signed certificates

**Candidate exclusion of a method.** For [transfer](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/negation-lower-bounds/OBLIGATIONS.md) keep the lower budget unchanged. A circuit can use linear size and zero NOTs while having strictly higher signed certificate costs than K3 at the same length and exact accepting count. This defeats universal lower bounds nondecreasing in those costs. The stronger comparison that keeps K3's exact essential coordinates has one exception, unrestricted support with arbitrary coefficient magnitudes.

* [Single output, equations (1)–(4)](projection.md). K3 and native HALF-CLIQUE each contain non-disjointness on linearly many pairs of bits. The same restriction works inside an increasing decision version of the tournament test. Both colors require exponential support and absolute mass despite arbitrary cancellations. Charging the two binary gate types separately forces linearly many of each at logarithmic NOT caps. This conclusion allows any circuit redesign.
* [Shared gates and controls, equations (5)–(8)](barrier.md). A literal term can additionally test arbitrary gate values costing $p$ distinct binary gates including ancestors. A disjoint expansion costs at most $`2^p`$, sharply. For every fixed $`\delta\gt0`$ the exclusion covers $`p\le(5/16-\delta)n`$ for both costs on both colors, with or without local soundness. The control costs at most $`2n`$ gates. At fixed essential set of size $r$ the range is $`p\le(1/12-\delta)r`$ for both sound costs and unrestricted mass. Even support without soundness is covered there under the additional merged coefficient cap in the proof.
* **Next decision.** Check the two comparisons independently, particularly whether the same gate budget is being counted on both sides and the count selection leaves every designated bit essential. Park attempts to infer superpolynomial size solely from these prices. A distinct test would have to exploit information missing from the comparison, for example a constraint linking the legal terms across many restrictions of one common circuit. A requirement to preserve a particular continuation would need separate justification.

## Scope and prior work

The [first checkpoint](https://github.com/amcnamara/research-complexity/tree/5f67738590db128e58fcefaa53751cd0b3dd916c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share) contains the graph and gate arguments. See [sources and checks](checks.md) for the published tournament antecedents, including the later half leading exponent for log mass, the precise paper locators, the search coverage and the limits of formalization. The shared-gate proof here uses a partition by first failed requirement. Compare [Kothari, Racicot-Desloges and Santha, 2015, section 2.2](https://arxiv.org/pdf/1504.01339#page=5) on the query measure charging the number of fixed variables in a cell. Here the expansion charges the number of cells produced by constraints on shared gates, allowing arbitrary widths. The comparisons are deductions for these decision functions. Literature priority and independent verification are open.

The assigned counterexample test was decisive before the protection deadline. The test of equal accepting counts began after the pair restriction was known. The reserved slice construction replaced the initial idea of two adjacent partial thresholds. It permits any positive predicate on the surviving bits. There is no external hardness premise in either exclusion.

## Further checks from the repository root

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share"
python3 -B "$ev/controls.py"
node graph/github_math.cjs "$ev/"*.md
node --test graph/test_markdown_math.cjs
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for name in Density Sharing
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$name.lean"
  done
)
```

[controls.py](controls.py) checks every numeric cutoff through nine bits. For the pair and switched threshold constructions it tests 1,068 and 390 choices respectively of length, reserved block size and target count. It checks the count, monotonicity, essential inputs and recovery on the indicated slice. It also checks the minterm counts and alternating sums for small block products, the two opposite slices, and disjointness and coverage of the paid partitions for every budget through five pairs.

[Density.lean](Density.lean) proves existence of a cutoff for any injective integer code on a finite set, the resulting exact count under the two capacity bounds, monotonicity given monotone predicates and code, and recovery. [Sharing.lean](Sharing.lean) models arbitrary families of simultaneous wire constraints. It checks reuse, flipping, extension by a binary AND and expansion into a list of length at most $`2^p`$ whose multiplicity at each point equals the required indicator. The family of all input cubes starts closed under adding either polarity of each input, with negative literals allowed and the empty set included for contradictions. OR is implemented there by complementing the two inputs and flipping the AND. The formal price counts binary gates only. The correspondence of DAGs to the inductive presentation, implementation of the integer threshold, sizes, sharp example, combinatorial bounds on K3 and the final asymptotic comparisons are hand arguments. Both files passed Lean 4.19.0 with warnings as errors. The eight printed theorems together use only `propext`, `Classical.choice` and `Quot.sound`.
