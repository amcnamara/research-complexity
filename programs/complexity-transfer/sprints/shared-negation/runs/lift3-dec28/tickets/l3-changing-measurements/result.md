# How much of one image must a sequential trial carry?

**PRIOR · compare · candidate, unreviewed.** The test gives a physical obstruction with one fixed matrix and **one final bit**, and a restricted construction. I did not get a subcubic complete trial for all matrices. Full deterministic upper bounds using shared repetitions remain compatible with the obstruction.

## Findings

* [Two families of matrices](matrix.md) put parity queries of moving images inside the exact [middle interval (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), one directly and the other on the disabled side before gate duality. Both signs occur at every specified weight. Unlike two isolated opposite completions, the same suffix can require opposite answers as the prefix changes.
* [A single request](records.md#the-one-bit-demand) needs linear total information even for a wholly unrestricted summary of the prefix plus an interactive continuation. It excludes $`n^{1-\delta}`$ summary bits with $`n^{1-\delta}`$ adaptive one-bit probes to a polynomial bank for any fixed $`\delta\gt0`$. This alone is a communication statement.
* [Counting shared physical sources](records.md#charging-only-fresh-wires) gives the prices below for records local to genuine image observations. The circuit may change those observations at every rank. Even joint nonlinear coding, wire reuse and a [common adaptive linear cache](views.md#a-common-adaptive-transcript) are allowed. The tested prefix trajectory is fixed. The demand can be any unit name and any suffix parity. One trial has per-mask error at most $`n^{-16}`$ and its whole local records have the prediction guarantee stated there. The cache can query $`\lfloor d/(12b)\rfloor`$ linear bits of $x$, and arbitrary additional two-way interaction at a continuation may use up to $`d/4`$ bits, where $`n=2M`$ and $`d=\lfloor P/(128b)\rfloor`$.

| Directions available together for a record | Required physical gates in a worst trial |
|---|---|
| One demanded image, $`b=1`$ | $`\Omega(P^3)`$ |
| [Two directions](views.md#two-directions-with-no-time-restriction), even with unrestricted lookahead | $`\Omega(P^3/\ell^2)`$ |
| [Arbitrary groups chosen after the public switches](adaptive.md), $`b=\lceil\ell\rceil`$ | $`\Omega(P^3/\ell^6)`$ |
| [Earlier directions and limited lookahead](views.md#growing-groups-including-earlier-images-and-limited-lookahead), $`b=P^{o(1)}`$ and lookahead $`P^{o(1)}`$ | $`P^{3-o(1)}`$ |

The last two bounds allow choosing auxiliaries for each demand separately. A [projection application](views.md#which-changes-of-projection-this-includes) includes changed equations, erasures and feedback whose possible shifts fit the group, including multivalued or empty fibers. These are restrictions on actual information at the continuation, beyond any static rank of future equations. The proof does not require the circuit to output an entire vector. The physical cost is forced by information **outside all intersections** with records already charged, with a parity test for that residual information.

* [Changing active coordinates](rolling.md) gives a complete arbitrary-nullity trial for matrices of order width $B$, the maximum dimension of the intersection of full prefix and remaining spans including the mark on the remaining side. It handles rank drops by a positive violation test, change of auxiliary list and fresh one-list activation. The [prefix residue circuit](counts.md) needs no quadratic unary table. The basic price $`n(B+1)^2 2^{2g+O(\sqrt{\log_2 n})}`$ improves with [protected deletion routing](routing.md) to

```math
                      n(B+1)^2 2^{g+O(\sqrt{\log_2 n})}.
```

The error per mask is at most $`2^{-16\lceil\log_2(n+2)\rceil}`$. One outer majority costs a factor $`O(n)`$. The power saving applies when $`B=O(n^{1-\eta})`$ for fixed $`\eta\gt0`$. The [two cut tests](transfer.md#the-restriction-and-its-limits) give linear width in every order on the exact matrix class and the fixed port extension, respectively.

## Sharpness and the first failed implication

On just the tests and their monotone closures the single-image cubic price is attainable. Use the paired raw switches as signed flags and pay for the Boolean truth tables of both output signs of each binary arithmetic operation. Compute $Z$ and all coordinate entries of $`F_x`$ by sums of fixed multiples of $z,x$, costing $`O(d^2R+d^2N)`$. Initialize the unit images by the first $d$ columns of $`F_x`$. Implement every update

```math
    Y_i(e_j)=Y_{i-1}(e_j)+Z_{ij} F_x(0,e_i)
```

in $`O(d)`$ gates per time and unit name. Expose these exact records, each a function just of the demanded image. At the end use the one stopping time indicated by a high time flag followed by a low one, treating the last successor as low. Both flags come from the physical time pairs. Select that table, sum the unit images requested by the selector bits and read the zero flag of the requested parity. For a unit demand the continuation uses only its record and no extra interaction. Even allowing arbitrary selector vectors the full circuit cost is $`O(P^3)`$. Dualize for the other orientation. Positive monotonicity extends the answers to the corresponding test closures.

A [quadratic escape](records.md#a-cheap-escape-on-the-test-closures) instead evaluates the query on the original switches using broad access after the suffix is known. Neither control is a supplier on every required input. The first failed implication in trying to extend the lower bound is that arbitrary continuations need not factor through these local groups with limited interaction. An independently chosen dense projection of the full prefix can also mix many unrelated directions. A short equality check of the mark [does suffice](transfer.md#which-queries-can-already-be-short) given the rest of the induction. It does not supply the next equation.

**Next decision.** Test whether a single sequential trial can perform that nonlocal refresh with less than quadratic work per permission on average. A useful sufficient lemma would deliver the new tested row, the updated labels and a short equality measurement for every active name from previously charged gates, preserving sound partial flags at off-rank slots and exact tables on a true path. It must include the price of maintaining its common data, changing bases, activating one list and reading the mark. The [individual scalar reply](https://github.com/amcnamara/research-complexity/blob/5a53d7fa3ae06ab1abc0773ccc969e08a63f7149/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/reply.md) is a control for which other data the reader still consumes. The complete target is $`n^{3-\delta}2^{Cg+o(\log_2 n)}`$ for fixed $`\delta\gt0`$ and $C$, with the same accuracy. We exclude it in the tabulated classes for $`g\to\infty`$ with $`g=o(\ell)`$ and for $`g=\lfloor c\ell\rfloor`$ with $`Cc\lt\delta`$, even on subsequences. A trial achieving it generally would give the endpoint at each fixed degree above $`\max(2,4-\delta)`$.

## Decision at the requested scale

[Transfer and actual prices](transfer.md) retain the exact graph, singleton charge, both full closures, $`D=1+\lfloor P/g\rfloor`$ and the ordinary price $`O(D^2(s+1)+D^3+P^2)`$. The [independently confirmed fast interval bound](https://github.com/amcnamara/research-complexity/blob/799403e877bde559ed06c6eb1d52d21765f54b8e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-width/review.md) gives standalone $`s\le P^{5+o(1)}`$ through $`g=\lfloor\ell\rfloor`$, hence at most $`P^{7+o(1)}`$ under the [ordinary reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md), strictly below $`P^8`$ eventually. Its reviewed **direct** application already gives $`\ell-\log_2 g+O(1)`$ NOTs on all large orders. This includes every slower divergence, $`\ell-L/2+O(1)`$ at square-root logarithmic width and $`\ell-L+O(1)`$ at logarithmic width, where $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Thus no unrestricted lower midpoint remains at eight.

The conditional matching comparison retains induced packing, Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. It holds at each fixed degree above four with the reviewed construction, above $`15/4`$ with [WINDOW](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md) and above $`7/2`$ with [PRODUCT](https://github.com/amcnamara/research-complexity/blob/d842370f11f12cdda8be34b6606165ffbd541b06/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-common-laws/laws.md#one-decision) at the specified candidate pins. These last prices amortize work over versions. They yield no saving in the exponent of one complete trial by simple division. There is no new unrestricted degree gain here. [Sources and priority](sources.md) distinguish PRODUCT's earlier symbolic obstruction, the related constructions and independent coverage. No class conclusion.

## Replay

Use the checkout's Lean 4.19.0 and sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the root run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-measurements
for file in switches overlaps schedule forget strips views edges route
do
    python3 -B "$d/$file.py"
done
node graph/github_math.cjs "$d"/*.md
(
    export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
    cd lean
    for file in Forced Sharing Parity Counts Roll Strips Cache Views Cycles
    do
        "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
    done
)
```

* The eight Python checks exercise finite identities and failure examples. Among the controls are 24,576 prefix requests, 4,096 rectangles, 100,352 cache pairs, 36,864 changed projections, 4,464 graph tests, 58,366 count inputs, 3,265 deletion transitions and 1,455 routing steps. The corresponding notes report the coverage and the failed alternative tests.
* The nine Lean files check 26 statements. `through_common` uses no axioms. `localize` uses `propext` alone. `forced`, `fresh` and `arc` use `propext` and `Quot.sound`. The remaining 21 additionally use `Classical.choice`. The notes link each file to its precise local claims. The random array construction, simultaneous probability estimates, full circuit inductions, accounting of observations and physical gates, and transfer are written arguments. No claim of machine verification of those steps or independent review of this result.
