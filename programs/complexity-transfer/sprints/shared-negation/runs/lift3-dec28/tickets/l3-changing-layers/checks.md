# Sources, coverage and replay

This is a [candidate handback](decision.md). The proofs, applicability to the fixed graph and proposed improvements in this directory have no independent verdict.

## Relationship to the run

* [The two local predicates](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md) and [their review](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) supply the positive thresholds, fixed rank and outer logic. [The remaining-promise reduction](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md), [historical two-output comparison](https://github.com/amcnamara/research-complexity/blob/13f391f9ca15b997c4a9d09bb5996cf018e99afb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-check/review.md), [interval improvement](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/decision.md) and [its review](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) give one sequence of receiver bounds. The last review is for the parent at `be92ba0c94c3661a3eb96aabe6df069bacb40972`, specifically the stated joint price and sufficient asymptotic size. Equations (5) and (6) of the handback distinguish that input from the new tests.
* The [earlier cofactor table](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/adaptive.md#only-one-orientation-of-a-changing-input) enumerated every setting of the changing inputs before replay. Here the early-settled signals and the coefficients at each key are shared. [CERT's interval variation](https://github.com/amcnamara/research-complexity/blob/c9cdfb23600110b8ff51f91e4a48838d2a74a92d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cube-agreement/interval.md) targets spreading the first digits and pays for temporary gates. [SPREAD's scalar](https://github.com/amcnamara/research-complexity/blob/d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-moving-schedules/fusion.md) uses all prefix thresholds with a layer-weighted positive price. Neither price assumes a free sign for a raw observation. These are neighboring tests, with different outputs or resource measures.
* [The earlier mixed paths](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/paths.md) motivated the residual examples. The present path tests use a single bare path with arbitrary exterior zero choices and do not invoke permission hardness. [GUARD's forced-subset comparison](https://github.com/amcnamara/research-complexity/blob/a2dbdf3822f09ff194223e714831f829ca919262/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections/reread.md) and [STRESS's change events](https://github.com/amcnamara/research-complexity/blob/d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-observation-height/changes.md) are related tests about observations and literals. Equation (3) instead bounds parity errors in the actual supplied signals under partial demands. Only the [four-file scope of the earlier full-host check](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) is used for a known initial residual. No new mask or overlap result is counted here.

## External comparisons

1. [Fischer, Lectures on Network Complexity, April 1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treats system decrease and a size simulation with the full allowance for inverting inputs. Paying twice for the binary circuit and a polynomial inversion network in that regime is classical. The charge here has to preserve an unbounded saving relative to that allowance. [Amireddy, Jayasurya and Sarma, v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) gives a monotone decision tree of height $k+1$ from $k$ NOTs. Its height alone does not charge physical sharing.
2. [Dunne, The Complexity of Boolean Networks, 1988, Theorem 3.21](https://web.vu.lt/mif/s.jukna/boolean/Dunne-Book.pdf#page=259) gives the pseudo-complement criterion for replacing a negative literal in every standard network for a total monotone function. See also [Jukna's account](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html). The substitutions themselves are old. Here sufficient sets can depend on the actual answer circuit, the two promise sides and each individual input. The charge includes generating the common tests by physical signed gates.
3. [Valiant, 1986, SIAM Journal on Computing, abstract](https://epubs.siam.org/doi/10.1137/0215037) compares monotone and ordinary size on one slice. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) clips a monotone function to a band with a size exponent depending on the width in its general statement. That dependence cannot be used for a growing width at fixed degree. [Jukna, Lower Bounds for Tropical Circuits and Dynamic Programs, pp. 3–4](https://web.vu.lt/mif/s.jukna/ftp/tropical-manuscript.pdf#page=3) discusses monomial expansions and the distinctions between semirings. No novelty is attributed to distributive expansion or idempotence. The coefficient charge here concerns the timing of physical uses of a Boolean region.
4. [Aspnes, Beigel, Furst and Rudich, The Expressive Power of Voting Polynomials](https://cis.temple.edu/~beigel/papers/abfr-polynomials-combinatorica.html) is the classical parity comparison. I used the [explicit quadratic argument and theorem statement](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/BooleanAnalysis/ParityPTFCorrelation.html), reproducing the short proof in [the marker calculation](markers.md#apply-the-classical-parity-bound). The new step is the charge from a one-sided demand to prediction after insertion. This file does not claim an independent check of the external formalization.

## Search coverage

I used the program and cumulative semantic indexes for signed and monotone precomputation, partial evaluation, direct sums, pseudo-complements and parity prediction. Searches included the offline academic graph and web sources. The history index and some vectors warned of staleness. S2AG CS v2 was dated 10 November 2026 with citing years from 2020, arXiv metadata through 25 December, Crossref to arXiv from July 2026 and a selected OpenAlex update on 26 December. I queried both reference and citation directions. These are discovery counts, with duplicate identifiers for one work counted together.

| Records queried | Local coverage |
|---|---|
| `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `10.1109/T-C.1972.223425`, `10.1137/S0097539794275136` | S2AG returned 11, 4 and 0 citing records and no match for the last DOI. |
| `2301.00136` and `10.1007/978-3-030-58150-3_23`, `2612.00464` and `10.48550/arXiv.2612.00464` | One citing and 23 referenced records for the decision tree paper. Five selected citing updates for the recent preprint, with no S2AG match. |
| `10.1137/0215037`, `10.1016/0304-3975(85)90209-9`, `10.1016/0304-3975(86)90176-3`, `10.1016/0304-3975(86)90122-2` | Three, one, zero and zero citing records. |
| Dunne's book, corpus `117142578`, and `10.3217/jucs-002-07-0533` | Two and zero citing records. |
| `1406.3065` and `10.1007/s00224-014-9574-4` | Eighteen citing records. |
| `10.1145/103418.103461` and `10.1007/BF01215346` | Twenty-three citing records for the proceedings. The journal DOI did not resolve in S2AG. |

The Yale revision, Dunne's book statement, the two arXiv statements, Jukna's discussion and the parity bound were inspected. The Valiant and voting-polynomial publication checks reached the abstracts. The authors' compressed PostScript link for the latter and the Dunne thesis were inaccessible. I did not resolve every early system edition or the Berkowitz report. The cited [prior comparison](https://github.com/amcnamara/research-complexity/blob/95936cd9c54e2411219628f3c54511442cc9fa6c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prior/sources.md) supplies additional leads. Priority remains open.

## Local checks

Run these commands from the checkout root. The scripts using the historical replay check its digest. They need the [sibling source](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/replay.py) unchanged.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers
for script in guard nested conversion settled saturation markers
do
  python3 -B "$d/$script.py" || exit 1
done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  for file in Guard Charge Bridge Settled Marker
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[guard.py](guard.py) passed 1,015 layouts and 151,426 evaluations. [Guard.lean](Guard.lean) covers row recovery and exclusion, sufficiency and the final splice. The first two use `propext`, `Classical.choice` and `Quot.sound`, `complete` uses no axioms and `glue` uses `propext`. The other counts and axiom reports are under [partial replay](conversion.md#check-the-conversion), [the ordered comparison](layers.md#local-checks), [settled coefficients](settled.md#replay-and-scope), [saturation](saturation.md#tests-and-interpretation) and [markers](markers.md#checks). In total five Lean files check 23 local steps. The graph arguments, full circuit layouts, limiting estimates and their implications for the proof register remain hand proofs.
