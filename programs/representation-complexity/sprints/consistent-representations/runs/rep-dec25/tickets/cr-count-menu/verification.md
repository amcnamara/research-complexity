# Replay scope

The [lower bound](converse.md) and [matching construction](construction.md) are hand proofs. Here are two checks of the fixed-list argument and finite tests of the observation and coding premises. These are author checks.

## Lean

[Menu.lean](Menu.lean) was checked with Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In the repository layout with the built dependencies under the sibling `math` project, run from the repository root.

```sh
d=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-count-menu
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Menu.lean"
)
python3 -B "$d/checks.py"
```

* `CountMenu.occupancy` proves the ratio bound of (3) by induction on a finite tree of conditional site reveals. Included branches add the conditional probability to $u$ and the outcome to $s$. Skipped sites still have two continuations. The invariant from any accumulated state with $`s\ge0`$ bounds the expected terminal ratio by $`2+2\exp(u/2-s)`$.
* `CountMenu.cover` proves the pointwise weighted inequality behind (4), including the exchange of sums for arbitrary overlapping finite rows. Use the negative set for `Z` and actual occupancies for `s`.
* Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. Representing the support law as the reveal tree, combining expectations across rows, the likelihood argument, entropy and rate deductions, and the achievability proof remain on paper.

## Finite cases

[checks.py](checks.py) uses only standard-library rational arithmetic and assertions. Python 3.14.0 returned

```text
restored comparisons 540
family and row pairs 2016
orbit marginal checks 114
entry bounds 5050
```

1. Enumerate a two-batch policy with three list lengths, repeated masks, six sites and all choices of four restored sites and one deletion. For counts, OR of detections and OR followed by a miss coin, use detection rates $`1/5,1/2,4/5`$. Check domination, equality of lists at the same history, disjoint decision masses, a weighted Cauchy bound and the discounted second moment. Here the discount divides by the product of $`1+\gamma w`$ over row contributions $w$, which gives equality for counts and implies the exponential bound. No accuracy of the example decision is assumed.
2. For all nonempty families of two-subsets of four sites, test both uniform and skewed priors and all binary rows. Check the ratio in (3), the conditional variance identity and the pointwise cover inequality on several lists.
3. Enumerate supports and all certificate subsets at certification probability $`2/3`$ on small fixed menus. Include multiple hits and default messages. Check invariance of the selected index, each conditional site symmetry and the marginal advantage bound with block sizes two through five.
4. Test the squared menu-entry probability inequality for every $`1\le a\le k\le100`$. Squaring keeps odd exponents exact.

These cases exercise the hypotheses, including different lengths on restored paths and hiding the image label. They cannot establish the asymptotic statement or priority.
