# Handback · fractional rectangle covers

**The proposed bound fails.** See the [proof](proof.md) and [attribution and controls](comparison.md). For $`d\ge2`$, $`n\ge d^2`$ and $`t=2(d+1)`$ the task has exact separate codes of lengths zero and $`\lceil3\log_2 n\rceil`$. Yet a single exact chain costs $`\lceil(d+1)\log_2 n\rceil`$ at the larger boundary, with fractional cover weight between $td$ and $`4td`$. Taking $`n=2^d`$ for $`d\ge4`$ separates $`d(d+1)`$ from $`O(d^{3/2})`$.

**Why the distinction matters.** Fractional rectangles certify legal positions individually. At a fixed first message and row, a short report would identify two distinct tables. Every supplier position still possible there would then have to lie in their agreement set. This traps each row in at most $d$ positions. Encoding that restriction across all rows already costs as much as the full table index.

## Verification scope

| Evidence | What was checked |
|---|---|
| [Hand proof](proof.md) · `c7c91419eb1b900a09488668d4d1c37fa021d969` | Statement, all quantifiers, exact length calculation, both cover parameters. The handback adds navigation links. |
| [Chain](Chain.lean) · `e965501e1de6765d2cdcdad8f33ce67ea6d06bfa` | `ExcludedPositions.separate` checks the local comparison. `collision` and `count_cells` imply `dichotomy` for arbitrary deterministic maps, given the table property. |
| [Tables](Tables.lean) and [cover](Cover.lean) · `78408a74d82f34aa042bca83dfd6ef5fdd4e79ef` | `ExclusionTables.tables` proves the requisite family exists. `ExclusionCover.complete`, `total` and `coverage` verify the rectangles, denominator, total numerator and per-pair lower bound. |
| [Combined statement](Instance.lean) · `b1a723c3d04cfd15b16edabf9c96ca5df93eaca6` | `ExclusionInstance.finite_example` joins these results. Sending the table label suffices. Every exact chain has $`n^{d+1}\le2^p`$ or $`n^{d+1}\le2^q`$. |
| [Small example](check.py) | Independent finite evaluation of the predicates on a specified family. No search over protocols or independent reviewer verdict. |

The formal right sides ignore the comparison label and extend to all such labels. All sets of positions are allowed as inputs to the formal decoder. Correctness is required only for $`|S|\le d`$. This is equivalent to restricting the reader alphabet, since unused outputs can be arbitrary. The formal answer is a proposition, equivalent to a bit on these finite sets.

The cover uses every coloring by $`2d`$ colors and every color class in it. If $N$ is the number of colorings, each indexed rectangle has weight $`2/N`$. This is the subset distribution of the proof since each fixed color has independent membership probability $`1/(2d)`$ per position. The integer counts in Lean give at least $`N/2`$ hits at every legal pair and $`4td`$ total weight after division. The lower bound on fractional weight, both integral estimates, the lower bound on the optimal second separate code, rounding counts to bits and the asymptotic comparison are hand deductions. Independent review and priority remain open.

## Replay

Use Lean 4.19.0 from `lean/lean-toolchain` and the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root, check the four sources as a single Lean input. Collect their Mathlib imports once before the declarations, keeping the local modules in dependency order.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 awk '/^import Mathlib\./ && !seen[$0]++ {print; next}
      !/^import / {body = body $0 ORS}
      END {print body}' "$f"/{Chain,Cover,Tables,Instance}.lean |
 "$HOME/.elan/bin/lean" --stdin -j 2 -t 0 -DwarningAsError=true)
```

Lean printed only subsets of `propext`, `Classical.choice` and `Quot.sound`. The three input modules were also checked separately. The composition check used standard input.

At $`d=2,n=4,t=6`$ the replay uses all length-four words over four symbols summing to zero modulo four, viewed inside the alphabet of size 16. Distinct tables cannot agree at three positions. For each of the five large projections it tests all pairs of the 64 tables, giving 10,080 common-question witnesses. For all ten small nonempty projections the restrictions admit collisions. It checks 55,552 legal comparisons at one row and a partition of all 4,096 supplier words into 64 equal cells. Across 28 legal incidences per row the minimum coverage is $`288/256`$, and the total assigned weight over six rows is 48. This is the cost of one feasible fractional cover.

**Decision for the supervisor.** The integer result survives. The fractional replacement fails even after optimization across all first messages and one common decoder. The [next possible scale](comparison.md#why-a-cover-gap-or-many-representatives-can-mislead) is a separate question. No unrestricted consequence follows.
