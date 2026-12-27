# SYNTAX evidence on the cost of a fixed coincidence test

**Candidate for independent review.** A constant number of requests
forces bounded span. For every $`c\gt0`$, allowing
$`c\lceil\log_2(m+2)\rceil`$ requests permits unbounded span. Both
answers use the unit cap on every input. A request means executing
a designated instruction that can read whether physical heads $`1,2`$
coincide. Even a repeated, false or ignored reading costs one.
The third head has no position test. The full model is in
[stretch.md](stretch.md).

All mathematical files and test programs below are together at
`c78d5fe14805d2aaac14ed8b57f3e6ae238926f8` in this directory.

| Request regime | Consequence under the span promise |
| --- | --- |
| $`o(\log m/\log\log m)`$ even on a subsequence | [Bounded span and decidable global emptiness](stretch.md) |
| $`o(\log m)`$ with the local omission condition | [Same conclusion](occupancy.md) |
| $`c\lceil\log_2(m+2)\rceil`$ for any fixed $`c\gt0`$ | [Unbounded span possible, global emptiness and finite synchronization undecidable](logarithmic.md) |
| Any number | [Polynomial inspection through a unary bound per fixed description](stretch.md#consequences-below-this-rate) |

The unrestricted necessary and sufficient bounds differ by a factor
of order $`\log\log m`$. The [single-component count](occupancy.md)
explains what that factor requires. In particular the upper
construction belongs to the class in the second row, giving the
exact order there. The two-head question in `syntax` and the general
bounded invariance question are separate. Nothing here eliminates
the third physical head.

## What to check first

The closest parent is the [one-pair traversal](../logic-syntax-onepair/onepair.md)
at `8aeb821de214fe4e3efe2eea55194881427ecb65`. Its minus steps
can need an equality reading on successive ticks. The new upper
bound uses block arithmetic with zero requests in the long ordinary
portions and only **one** request at an attempted width completion.

* Treat the proposed smaller row as malicious. The essential
  [replay proof](replay.md) never concludes that an alignment is
  authentic just because the measuring head rejoins the leader.
  A short row can pass every symbol check. The unique inserted
  block bounds how much of the real row can be replaced. Check the
  case where the long zero run crosses the right edge of that arc.
  Its final short suffix is shared. The unchanged first one protects
  the other edge. Without that one the argument fails.
* Test corrupted repetition counts and labels. A short success can
  reenter at an arbitrary place in a **smaller** interval of the
  order. On the first passage to a greater word there must be an
  uninterrupted traversal from a genuine entry. A proposal of the
  final completion is checked before the solo move, when the actual
  difference still equals $r-s$. An incorrect answer ends the run.
* Distinguish the arithmetic proof for a true traversal from the
  effect of a detour. Only the former needs the period. In
  [logarithmic.md](logarithmic.md) check both the rotation and the
  residue of the stored payload. The stored integer can be larger
  than its label. Inspect the density estimate after **conditioning**
  on the two ends of the row, and the digit alphabet during work.
* At an absent terminal digit the first inserted block prevents
  the trailer passing the parked head. The uncharged ordinary
  phase may last to the right marker. All growth uses already
  paid time. Count a failed final request at the current width
  even when the width never completes.
* On the lower side the proof uses the two stream estimates of
  [critical.md](../logic-syntax-three/critical.md) and the
  [relative records](../logic-syntax-three/windows.md) at
  `d68e9910d951af4f923ad27930edfe81718a9a8e`. Check that the
  gain witness stays inside the component **before** any further
  request. The new word need not preserve any later equality.
  In a component with no positive cycle for the chosen extremes
  the entry term is indispensable. In particular a freely chosen
  continuation from the initial state and a return with a whole
  inherited interval are different starting conditions.

The earlier [power-budget construction](powers.md) is included for
the arithmetic estimates and for comparison. It spends requests
inside its work sweeps. The logarithmic construction replaces that
work algorithm and the stopping procedure.

## Reproduction and scope

From the repository root, using the pinned toolchain in `lean`,
run the following checks.

```sh
export PATH="$HOME/.elan/bin:$PATH"
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-probes
python3 -B "$p/replays.py"
python3 -B "$p/trials.py"
(cd lean && lake env lean "../$p/Replay.lean" && lake env lean "../$p/Return.lean" && lake env lean "../$p/Scale.lean")
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

[replays.py](replays.py) checks a width of 131 blocks with a
16-block repeat transcript starting four blocks after the genuine
orientation. The test uses a hardwired small label-zero record and
three sweeps. The old bit word is admissible and coprime to the
modulus, and the required aligned digit value lies above $B+1$ and
below $M$. Thus reachability of that value follows from the period
proof. The last four ordinary blocks to the proposed start are
executed directly. The short update succeeds and the measuring head
returns to the leader. Forcing the alternative completion branch
gets a false request. All 47 overlapping lengths before the end
of the transcript and all 48 single shadow-digit corruptions reject.

The same program tested 6,476 circular joins with smaller run
parameters, including 3,328 where the protected run straddles the
end of the arc. Removing the initial guard broke 1,796 joins.
A separate scaled arithmetic check uses base four, two payload
bits, run length two, widths eight and nine and divisor cutoff
four. Among 6,134,139 updates there were 825,182 possible starts,
1,023 early ends and 39 invalid full records. All 11 launches
returned first at the predicted period. Six stored integers
differed from their least residues.

[trials.py](trials.py) checks the earlier clock with both small
parameters set to two. It exercised 53,615,203 block updates and
570 valid launches. It found 189,425 early and 814,029 late
requests, 4,777 meetings at wrong rotations and 43,027 invalid
payloads at aligned meetings. The earlier late case is handled
differently by the new sentinel. These tests exercise block
lemmas on small parameters. They do not execute the large finite
control, all work-tape sweeps or the reduction.

Lean 4.19.0 checked the following with `import Std`. The printed
axiom sets are subsets of `propext`, `Classical.choice` and
`Quot.sound`.

* [Replay.lean](Replay.lean) checks the sentinel bound and integer
  size comparison, preservation of every cyclic run cut and strict
  lexicographic decrease from the two guarded projections, and
  cost composition. For `passage` assign each word the interval of
  accumulated cost for its records. A proper entry has credit for
  earlier records only. Give any untrusted entry the upper endpoint
  of its word. A decrease never raises credit. A true update from
  an untrusted entry reaches at most the start of the next word.
  A proper update pays its credit increase. This is another way
  to sum the first-passage argument.
* [Return.lean](Return.lean) checks the sweep equations, recovery
  with zero carry precisely at period multiples and equality of
  residues for general payload values. The premises include the
  serial digit equations, row and carry bounds and aligned cuts.
* [Scale.lean](Scale.lean) checks choice of a scale avoiding six
  maxima, the endpoint bound from `Exclusion` and composition over
  a supplied stretch decomposition. A uniform exclusion parameter
  follows from the same contradiction as in [stretch.md](stretch.md).
  Otherwise let $h$ tend to infinity with $`n=s+1`$, $`d\ge h`$,
  $`hnd\le 2^d`$, $`4\cdot2^d\le e`$ and distance greater than $h$
  from every peak. These are the required scale conditions.
  For that fixed $h$ choose $`k\ge h`$ with
  $`h(2+k+6(2h+1))\le2^k`$.

The run-to-record and run-to-transcript correspondences, the
stream estimates, the counting and finite implementation arguments,
the all-input induction and the history reduction remain written
mathematics. No end-to-end formal verification or independent
confirmation is claimed.

## Literature and priority

* Wang, Inoue, Ito and Okazaki, [IEICE E81-D, 1308–1311 (1998)](https://globals.ieice.org/en_transactions/information/10.1587/e81-d_11_1308/_p),
  study sensing-use bounds for simple machines on accepting
  computations. Their abstract states a constant-bound semilinearity
  result and a strict hierarchy of fixed numbers of uses. Only the
  publisher abstract was available here. Our three heads all read,
  all runs count, and the span promise applies even to failed
  instructions.
* Ibarra and Tran, [section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
  give undecidability of finite synchronization for general one-way
  two-head deterministic automata and decidability of checking a
  supplied constant even in a richer model. The new upper bound
  imposes the unit cap and the request budget simultaneously.
  Holzer, Kutrib and Malcher give the
  [history method in Example 9](https://arxiv.org/pdf/0906.3051#page=5)
  and discuss [three sensing heads in Theorem 21](https://arxiv.org/pdf/0906.3051#page=8).
* The long run is a familiar code construction. After rotation the
  admissible bit words form a subset of the binary codes in Chee,
  Kiah, Purkayastha and Wang, [section III, Theorem 3.1](https://arxiv.org/pdf/1209.0236#page=2).
  The additional use here is to orient **even an altered circular
  word** and force a strict decrease on short updates.
* Erdős, Mauduit and Sárközy study
  [restricted digits and distribution in residue classes](https://doi.org/10.1006/jnth.1998.2229).
  I checked the publisher abstract. The character estimate and
  the conditional divisor calculation used here are proved directly.

The program index and public searches used sensing function, bounded
sensing, synchronization, multihead automata, restricted digits
and non-overlapping codes. The offline academic graph reports
S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv
snapshot 316 through 2026-12-25 and Crossref to arXiv links of
2026-07. Reference and citation queries used corpus record 60597640,
the Ibarra and Tran conference and journal identifiers
`10.1007/978-3-642-22600-7_15` and `10.1016/j.tcs.2012.04.006`,
the survey `0906.3051` and `10.4204/EPTCS.1.9`, and the code paper
`1209.0236` and `10.1109/TIT.2013.2252952`. The indexed citing counts
were respectively zero, zero and one, seven, and 22, counting
matching editions together for the last two. S2AG reference lists
were empty. The restricted-digit DOI did not resolve in this index.
Coverage of early work and editions is incomplete. Priority remains
open.

**Next decision.** Independently test the short-replay argument
before using the logarithmic upper bound. A separate question is
whether an unrestricted component can use the many placements
required by (9) to force a longer delay. The local omission bound
rules out that approach whenever one separated interval is always
drawn from the stated restricted family.
