# Coverage and adverse cases

The [upper proof](proof.md) and [supplier cost comparison](prices.md) are candidates. For independent review, first check whether the observer can locate a mistake at an untransmitted hypothetical input. Next check whether one prediction table controls removal on both sides, including false tiles. The two tests below distinguish these issues. The earlier review applies only to its named pin.

Run from the repository root.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price
sh "$d/verify.sh"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal checks

The [isolated build](verify.sh) uses Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATH_PACKAGES` to the directory containing the Mathlib and dependency packages if needed. All modules passed with `--trust=0` and warnings as errors. All eight `#print axioms` checks returned only `propext`, `Classical.choice` and `Quot.sound`.

* [Rows.lean](Rows.lean) uses a real inner product space. `Anchor.stable` gives equality of predictions on a unit direction from the margin and distance. `Anchor.progress` checks the norm and score increments, including prediction ties. `Anchor.sameUpdate` uses equality of the entire set of errors in a named row. `Anchor.synchronize` gives a list of at most 37 row names selected before quantifying over all close estimates. The final predictor is the same for all of them and agrees with the supplier on every true active entry.
* [Cuts.lean](Cuts.lean) proves `Anchor.missing` and `Anchor.peel` for any Boolean table unanimous on the given true tiles in each active column. `Anchor.encoded` joins the two steps. A single list of names and a single bit string, the latter of length at most $`\lfloor n/(t+1)\rfloor`$ on an initial set of $n$ tiles, work for every close estimate. The output contains all true tiles with small minority in every column. The proof works with an arbitrary public selection from each nonempty set of errors or large columns. A least element in a fixed order suffices on finite alphabets.
* [Reader.lean](Reader.lean) proves `Anchor.report`. Given a fixed active column, candidate set, predictions, rights, observer predicate and comparison votes, a default and at most $t$ exceptions suffice simultaneously at all covering tiles whose incident comparisons in both orders give their predicted sign. The reader gets just the default, listed tiles and question. The lemma may keep the default chosen before discards. The proof in prose chooses it afterwards. Both lists fit because counts cannot increase.

The formal inputs include the margins and unanimity on all true active entries. The formal result ends at lists and their length bounds. Padding with blanks and ignoring bits after a public stopping test give the fixed binary formats. The retained event, designated decision, constant reverse budget, probability of accurate comparisons, simulation of all branches, minimax, amplification, tile sampling and asymptotic estimates use mathematical arguments. The [lower bound](prices.md) uses the previously formalized estimate on outside effects. Its row argument, change of dimensions, order of constants and survival control are hand proofs.

## Finite tests

[replay.py](replay.py) uses exact integers and the standard library.

| Test | Count | Observation |
|---|---|---|
| Rows | 540,975 choices including the estimate | Three tiles, two observers, six unit directions per entry and every nonempty subset of reliable tiles |
| Reuse of row names | 59,190 lists before varying the estimate | A name can repeat. The maximum number of updates in this test was two |
| Different raw predictions | 70,950 cases | The raw signs differed somewhere while the learned predictor agreed throughout |
| Partial tables | 59,119 cases | Every two-column table on four tiles with entries inactive or either sign and a nonempty true subset consistent within columns. There were 5,232 deletions at threshold one |
| Disjoint blocks | 510 words | All words of lengths one through eight with two tiles per sign per group and threshold one. The exact rule distinguished every word |
| Overlapping rights | 1,101,170 reports | Four active tiles, all nonempty right sides on three questions, all predictions and nonempty unanimous true subsets. Every vote on an overlapping false pair varied independently |
| Integer lengths | 11,497 sizes | Integers through 10,000 and points adjacent to or at powers of two through exponent 512 |
| Change of dimensions | 700 cases | Seven fixed aspect parameters with 100 exponents each. Injection capacity, sampling denominator and size inequalities passed |
| Loss in a block | 33,152 cases | Every possible retained count for $`1\le t\le128`$ with $`4t`$ initial true tiles |

The row calculation divides the integer vectors by five. It uses $`H=(3,4)/5`$ with estimates equal to $H$ or smaller by $1/200$ in one coordinate. It checks the score and squared norm at each update even when the true labels within a column disagree. Unanimity is first used in deletion. The length replay takes $`L=\lceil\log_2(n+1)\rceil`$ and $`t=\lceil\sqrt{n/L}\rceil`$, an integer-friendly choice of the same order as in the proof. It checks (3) against $`38\sqrt{nL}`$ and the unamplified report against $`3\sqrt{nL}`$. Those comparisons exclude the other transcript fields.

## What fails if the parties use different tables

Take $`H=g=(3,4)/5`$, four tiles numbered from zero, only tile zero true and all entries active. Use three columns of directions in this order, dividing every vector in the display by five.

```math
\begin{array}{c|rrrr}
 & 0&1&2&3\\[0pt]
\hline
0&(-5,0)&(-5,0)&(-5,0)&(-5,0)\\[0pt]
1&(5,0)&(5,0)&(-3,4)&(-3,4)\\[0pt]
2&(-5,0)&(-5,0)&(5,0)&(5,0)
\end{array}
```

The only update names tile zero and yields $`v=(1,0)`$. With $`t=1`$ the first split is column one and the bit removes its negative side, leaving tiles zero and one. If the observer instead substitutes the raw scores at $g$, column one is unanimous positive. Column two becomes the first split. The same bit now discards tiles zero and one, including the true tile. This failure occurs at distance zero. The example tests the deterministic synchronization step alone.

In the overlap test, using the default and exceptions immediately without comparisons was wrong on at least one legal question in 535,232 of the reports counted above. With comparisons all answers passed. Votes on false pairs in this test have more freedom than a shared first tape may allow. The count measures a test of the reader rule, without estimating the probability of error in the full protocol.
