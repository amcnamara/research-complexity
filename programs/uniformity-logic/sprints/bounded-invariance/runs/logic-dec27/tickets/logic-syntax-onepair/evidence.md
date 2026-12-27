# SYNTAX evidence for one sensed pair

**Candidate for independent review.** The [clock](onepair.md) attains
$`G(m)=\log_2(m+2)+O(1)`$ while obeying the ceiling with zero slack
at every length. It tests only coincidence of heads $`1,2`$. The
[forced history check](global.md) gives undecidability of both
finite synchronization and global emptiness under that same promise,
even with every run halting and at most one accepted word. The
fixed-description polynomial algorithm through a unary bound survives.
These are fragment results under `syntax`. The general bounded
invariance question remains open.

The proofs and checks below are together at
`239879d608a7e06db6648c42f47bb5927f704c33` in this directory.
The parent comparison is [sensing.md](../logic-syntax-three/sensing.md)
at `d68e9910d951af4f923ad27930edfe81718a9a8e`. Its two meetings
are sufficient. The second observation can be eliminated by changing
both the row representation and the traversal. The conclusion does
not presume a verdict on [the nonsensing proof](../logic-syntax-three/unit.md).

## Adverse checks for a reviewer

* On the root's first scan compare cuts $2d-4$ and $2d-3$, just before
  ticks with step minus. The heights are four and three. At the first
  cut the middle head is one ahead of the trailer, at the second they
  coincide. At both, the three bits in name order are $`(0,0,1)`$.
  In [the implementation](check.py) all finite registers agree too.
  The height register is three, the delayed tests are true, the
  sign-change count is one and the first negative run count has
  saturated. Yet the middle head must stay on the first tick and move
  on the next. The equality bit selects the instruction. This illustrates
  the loss in projecting to symbols alone.
* No physical order exchange is used. The middle head stays in the
  interval during each individual instruction. On a continuing clock
  scan the fresh leader bits are forced. Altering one to try to cause
  an earlier meeting rejects on that comparison. The argument never
  assumes the next meeting is preserved on an altered input.
* The last root child has a minus at position $d-2$. Shifting it
  once more makes the final two signs sum to zero. The singleton-run
  test prevents that shift. At a nonroot parent the first minus of
  the parent supplies a different stopping test. A child need only
  be strict, even when its own guard fails.
* In the forced history variant, a final zero header is needed for
  the reset. Appending only ones could lose the stop signal. Stripping
  the checked header reduces width before either leader-only move.
  In the smallest one-cell check the initial halt test precedes even
  the first reset. Halt on any final configuration has the same
  priority.

## Computation and formal coverage

From the repository root run

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-onepair
python3 -B "$p/check.py"
(cd lean && lake env lean "../$p/Scan.lean" && lake env lean "../$p/Delay.lean")
```

The Python check enumerates all binary rows at each width from six
through seventeen. It constructs a reference tree by erasing the
leftmost zero of strict rows and sorting children. The local controller
receives a front sign, a leader sign and the single equality bit. On
the reference word the two must agree at every scan and the physical
positions must satisfy the cap at each move. The check substitutes EOF
and the other bit at each required leader read, including expansion.
A pending extra move must work identically on all three inputs.
It starts **after** the common initialization and uses the clock-only
growth rule. It tested $`2{,}785{,}908`$ consumed bits and $`978{,}249`$
extra moves. Selected rows of the output follow.

| Width | Strict | Passing | Visited | Bits before expansion |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 3 | 1 | 3 | 2376 |
| 9 | 15 | 2 | 8 | 9522 |
| 13 | 166 | 15 | 55 | 94744 |
| 17 | 2016 | 166 | 598 | 1347522 |

[Scan.lean](Scan.lean) proves the first return, the guard readout,
the two halves of the queue relation, preservation of strictness on
a permitted child edit, monotonicity on erasure and the implementation
of each signed tick. In particular `physicalTick` checks the intermediate
configuration and that the solo move starts short of the new leader.
The queue lemma assumes the specified first-half substitutions,
second-half unedited reads and successful leader checks. The written
proof verifies those premises and the finite classification logic.

### A second delay proof

[Delay.lean](Delay.lean) proves a sufficient numerical bound
independently of the central binomial estimate. For $`n=d-6`$ let
$X$ be the final position of a fair walk started at one and absorbed
at zero, after $n$ signs. Survival means the middle word has
nonnegative prefix sums. Its reversal tests suffixes.

The one-step conditional first moment is the current position $x$,
and the third is $`x^3+3x`$, including at zero. Thus
$`\mathbb E X=1`$ and $`\mathbb E X^3=1+3n`$.
If $`a=\Pr(X\gt0)`$, the elementary inequality

```math
3aX\le (aX)^3 + 2\mathbf{1}_{X\gt0}
```

gives $`1\le a^2(1+3n)`$ upon averaging and dividing by $`a\gt0`$.
Harris therefore gives at least $`2^n/(1+3n)`$ middle words passing
both tests. Pad each by three pluses at each end as in the main
proof. Count its visit **and** the visit to its first child, which
fails the guard at prefix length three. The child is distinct for
each parent by erasure. Thus even this weaker count buys the delay

```math
64\cdot 2(n+6)\cdot 2\cdot\frac{2^n}{1+3n}
\ge 2^{n+6}.
```

The file uses integer sums. `liveIff` links survival to prefixes,
`harris` proves the product bound, and `delay` bounds the price of
two visits per such middle word. The mapping of the padded words to
actual visits, the traversal, all-input induction, history reductions
and finite inspection remain written proofs. The Python check neither
simulates a source machine nor decides its halting problem.

Both Lean files passed with Lean 4.19.0 and `import Std`. The printed
dependencies for the scan statements and `liveIff` are subsets of
`propext`, `Classical.choice` and `Quot.sound`. The printed results for
`harris`, `survival`, `twoSided` and `delay` use `propext` and `Quot.sound`.

## Comparison and attribution

* Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006),
  [section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
  study all-input distances on one tape. Finite synchronization is
  undecidable already for one-way two-head deterministic finite
  automata on unrestricted descriptions. A supplied constant can be
  checked even in their richer model. Our undecidability reduction
  imposes the unit logarithmic promise on all its outputs and uses
  the fixed pair. The numbering follows the journal text. The
  [conference edition](https://doi.org/10.1007/978-3-642-22600-7_15)
  was checked by identifier only.
* Holzer, Kutrib and Malcher, [Example 9](https://arxiv.org/pdf/0906.3051#page=5)
  describe the computation-history check.
  [Theorem 21 and its context](https://arxiv.org/pdf/0906.3051#page=8)
  discuss sensing and undecidability with at least three sensing heads.
  Here only one pair can be tested, repeatedly, with a bound on the
  entire span. Wang, Inoue, Ito and Okazaki,
  [On the Sensing Function of One-Way Simple Multihead Finite Automata](https://globals.ieice.org/en_transactions/information/10.1587/e81-d_11_1308/_p)
  (publisher abstract), bound uses of sensing on accepting computations.
  The number of tests in our construction is unbounded.
* For the walks, Bousquet-Mélou and Ponty study
  [culminating paths and random generation](https://arxiv.org/abs/0706.0694).
  Zhao's [Proposition 3.2](https://arxiv.org/pdf/0908.4442#page=4)
  gives the order $`2^d/d`$ for bidirectional ballot sequences.
  Hackl, Heuberger, Prodinger and Wagner give the leading term
  $`2^d/(4d)`$ in [Corollary 4.2](https://arxiv.org/pdf/1503.08790#page=24).
  We claim no new enumeration asymptotics. The issue is enforcing
  sufficiently many visits with no width register or midpoint signal.

Searches covered the program index, public semantic index and academic
titles for sensing, synchronization, bidirectional ballots and
culminating paths. The local coverage reported arXiv 316 through
2026-12-25, S2AG CS v2 dated 2026-11-10 and July 2026 Crossref to
arXiv links. The DOI vectors were stale. Reference and citing checks
covered both synchronization editions, the survey and the three walk
papers by arXiv and published identifier where available, plus the
Wang et al. corpus record. The two synchronization seeds gave one
and zero S2AG citing works, respectively, and no outbound entries.
The Zhao and Hackl et al. seeds lacked local S2AG matches. External
search and the linked texts supplemented this incomplete slice.
Priority remains open.

**Decision for review.** Test the one-pair construction on its own
terms. An independent check of the classification and forced reset
would settle the main remaining implementation risk. A distinct
boundary would limit the number of sensing uses on every run. The
present controller uses the bit throughout the scans.
