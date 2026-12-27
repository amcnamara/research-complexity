# Verification and disposition

**Candidate for locality.** Starting revision `ad952deec61800cf42b1e1d460dd3049651d8718`. The [first calculation](selector.md) reached main at `0ea94556b5ac65a774a9bbe8beac82199403d9b4`. It uses exact decision at $`s=n^2`$ with every bypass needed for sufficiency included. It remains valid with a computed complement bit, even when the physical gates of different cones overlap. The [larger live radius](ports.md) gives the strongest bound here.

| Test | Result | Boundary |
|---|---|---|
| [Joint injection only](joint.md) | Lower bounds $`(2-o(1))B`$ for charged De Morgan and $`(7/4-o(1))B`$ for full binary | $`D=o(B)`$, $`\log B=o(t)`$, $`t=o(B)`$ |
| [One copy of a shared map](joint.md#a-shared-upper-example-in-the-full-binary-basis) | Full binary cost at most $`5B/2`$ for even $B$ | Some sublinear width, XOR at unit cost, no per-pattern singleton guarantee |
| [Decision with stopped cones](ports.md#tolerance-of-several-ports) | $`3N-300D-O(N(1+\bar c)\log n/n^2)`$ ordinary gates | Packed blocks, total width $D$, mean complement port count $`\bar c`$, Zhang v1 face argument |
| [Matched oracle](selector.md#matched-local-oracles) | $`O(N/n^2)`$ one-bit calls, arity $`O(n^4\log n)`$, path $`O(n/\log n)`$, $`O(Nn^2\log n)`$ wires | Arbitrary queries can read the whole local operation. Binary incoming-edge charge fails |
| [Avoidance by redesign](ports.md#does-every-exact-dag-expose-such-messages) | Add $`o(N)`$ gates to avoid **every** such stopped interface within a prescribed $`o(N)`$ width plus port budget | Physical DAG claim. The added identities can be simplified |

**Decision.** The two-setting test has different answers under different assumptions. Repeating live patterns and adapting replacements recovers coefficient three for the decision interface. Joint injectivity alone cannot justify coefficient three by the same full binary theorem. The sharp De Morgan coefficient for joint injectivity remains open. The gate bound does not add across overlapping tree levels. It proves neither an unrestricted quadratic-threshold lower bound at this coefficient nor a separation at the oracle wire budget.

**Next decision for the supervisor.** Test whether near-minimum deciders can be normalized at $`o(N)`$ additional cost to expose the physical cones in (14), or whether a necessary condition invariant under local identities can replace the cone hypothesis. A test that merely requires all deciders to expose those cones is ruled out by (15)–(16). For the abstract question, any use of the factor-three sparse injection theorem must explicitly earn a sum of images or another constraint stronger than the two observations.

## Checks

Run from the repository root.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector
python3 -B "$dir/controls.py"
(cd lean && ~/.elan/bin/lean "../$dir/Repeat.lean" && ~/.elan/bin/lean "../$dir/Charge.lean")
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

[Finite controls](controls.py) use no external dependencies. All passed on December 27, 2026.

* There were 24,576 mask and order cases on three copies with two possible replacements and all 512 common selector rules on their two ternary neighbors. The selector differed from its initial value on 7,680 visits.
* The 4,500 two-block graphs with three ordered binary gates and ordered choices of stops passed both disjointness tests, including 1,352 instances with a first foreign gate. Both orientations of (15) passed with all complement-only stop subsets.
* All 24 two-bit bijections lose singleton fibers in both settings. A separate adjacent-parity example of (7) on fourteen data bits distinguished all 470 inputs of weight at most three. This checks sharing at a small scale. The asymptotic bucket bound is by the union bound in the proof.
* Exactly 64 of 8,192 two-lane meeting tables were bijective. Every one switched the nonconstant child.
* Of 1,001 multigraphs with at most four edges on two one-private vertices, one full-capacity vertex and one dummy, eleven obeyed (10) on every subset. All 101 subsets of their doubled graphs obeyed the glued bound.
* The sample grid for (4) included 505 cases meeting the width hypothesis and 1,035 failing it. Of the former, 132 gave positive information loss. The grid checks the arithmetic rearrangement only.

### Formal coverage

Both Lean files compiled with the repository's Lean 4.19.0 and `import Std`. The `#print axioms` results were as follows.

* [Repeat.lean](Repeat.lean) proves `singleton_of_repeat` for arbitrary pattern and selector types. It assumes an accepted repeated table, a finite covering order, no encoding of all masks by accepted tables and the transported single-copy replacement rule. It derives an **attained** isolating setting. Axioms were `propext`, `Classical.choice` and `Quot.sound`.
* [Charge.lean](Charge.lean) proves `owns_path` given backward closure off stops and ownership of raw sources. It proves `can_equalize` under the common sign and distinct-pair hypotheses, and `meeting` for one balanced lane. These three use no axioms. The two-copy inequality `glued` and the integer version of the accounting `binary_count` use `propext` and `Quot.sound`.

The MCSP instantiation, projection labels, graph contraction, entropy, uniformity in the constant values, asymptotics, circuit redesign and oracle costs remain hand arguments. No independent CHECK verdict is claimed.

## Source boundary

The [supervisor's prefix calculation](../../reports/2026-12-27-035444-prefix.md) supplies the repeated-table and permutation premises. The [MERGE projection index](../mag-merge/decision.md#smaller-oracle-interface) and [earlier ORACLE price comparison](../mag-oracle/comparison.md) supply the reference interface. The [SYNTH comparison](../mag-synth/recovery.md) supplies the chunk technique and a separate fixed-observation control. The proof notes pin these sources. The earlier ORACLE handback was `5d54a8a140d5f40e424f7547664c03a3d246dfdb`.

I checked [Yifan Zhang's deposit](https://doi.org/10.5281/zenodo.25438060), [PDF](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content), version metadata and latest-version endpoint. The source at inspection was v1 of December 20, 2026. The model, single-exit argument, short-walk lemma, bucket example, subcube information loss and sparse table witnesses are in Sections 3, 4.1–4.4 and 5.2. The selector quantifier and uniformity argument here are adaptations. The cited preprint is an external dependency, without a complete independent audit.

The program and historical searches used sparse injection, selector, injectivity on a ball and related terms, with academic lookup for sparse injection on a Hamming ball and citation lookup for the deposit DOI. No S2AG record resolved for the DOI. S2AG coverage was partial through November 10, 2026, with arXiv updates through December 25. The separate DataCite lookup timed out. These searches and the public web search do not establish priority.
