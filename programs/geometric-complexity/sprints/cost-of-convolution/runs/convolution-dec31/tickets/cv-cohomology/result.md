# Labeled face maps and the price of a crossing

**COHOMOLOGY author handback.** The proposed D calculation holds. Once all labeled relative Euler observations are fixed, adding their restriction maps costs **zero additional inequalities**. The degree of a related map of spaces does imply a bound on the rows used together. That bound is compatible with the existing unrestricted floor. The protected decision on a separate map charge is resolved. The general lower bound remains open.

Keep a single real pair $`R=C+Q`$ for all signed objectives and all ties. Price $a$ negative and $b$ positive inequalities, with free affine equations. Use bounded representatives for the topological comparisons. [Same-cost bounded extensions](attachment.md#row-price-and-loss-under-redesign) allow the conclusions with renewed witnesses in the model admitting unbounded fibers. All tests permit complete redesign.

| Finding | Scope and evidence |
|---|---|
| The compact-support object is $`k_C[-\dim B]`$. | [Section D audit](audit.md) for a bounded negative lift $B$. This follows from standard sheaf operations. It is independent of the opening A–C review. |
| The full labeled diagram of relative cohomology restrictions is determined by the labeled hits and equivalently by the Euler values for all masks. | [Simultaneous comparison](maps.md). The one target indicator omits the submask data. The map-rank matrix can be an identity of order $`2^r`$ for $`20r`$ genuine rows with all compared groups one-dimensional. A $`10r`$ redesign of that control erases it. |
| A non-null full-boundary attachment on a plane forces $`ab\ge(3/2)^n`$ on correlation. | [Degree and row proof](attachment.md). A non-null map requires $`\dim B=\dim Q\le2`$. A wedge makes all such full attachments null at one extra row. |
| A union of labeled intersections can still carry degree on the visible boundary. | [Flag proof](flags.md). For any fixed union mapping into the visible boundary, the largest homology image across exterior families is exactly its image under the negative projection alone. A single finite family attains this simultaneously. |
| The least maximum sublist length $h$ carrying visible degree multiplies by $L$ upon splitting each negative slack into $L$ parts. | [Exact scaling](blocks.md) at total cost at most $`b+La`$. Strict changes of mask with no forced face give zero cohomology arrows after doubling. Window maps can persist in higher degrees. Deep face links retain the old tests. |

For $`C=C_n`$ and $`q=\dim Q\gt0`$, a degree witness of width $h$ forces a nested chain of original row sets for every complete visible flag, adding between one and $h$ rows at each step. The [permutation count](flags.md#pricing-reused-rows) gives

```math
 b\max_{q\le j\le\min(qh,a)}\binom aj
 \ \ge\ b\,|\mathrm{vert}(Q)|\ \ge\ (3/2)^n .
```

The last inequality uses the ordinary Kaibel–Weltge bound and intersection of vertex translates. For $`q=0`$ the ordinary lower bound applies to $b$ directly. The binomial factor can be large with few rows, as the cube check illustrates. This argument supplies no all-large-size gain over $`D\log D`$, with $`D=n(n+1)/2`$, no exclusion of all polynomials and no independently reviewed quantitative transfer.

**First missing implication.** One would have to force costly simultaneous incidences, or a small enough capacity for the negative witnesses whenever the positive lift is cheap, after both lifts can change. A polynomial overhead counterexample to an every-presentation test does not decide a claim restricted to row-minimal presentations. A distinct reopening test is whether minimality forces a bound on the increments in the flag certificates beyond the ordinary face counts. No such bound is assumed here.

**Evidence status.** D, naturality, contractibility, degree, flag lifting and the geometric costs are hand arguments. [Incidence](Incidence.lean), [attachment](Attachment.lean), [blocks](Blocks.lean) and [flags](Flags.lean) check eleven algebraic or counting lemmas on Lean 4.19.0, trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. See the [replay command](maps.md#verification-and-prior-art). The [published controls](../../../../controls.py), [facet and rank certificates](control.py) and [split-interval checks](blocks.py) passed. They are finite checks. Primary editions, the distinction between standard methods and these deductions, and incomplete priority coverage are recorded in the linked notes. No independent verdict on these author results is claimed.
