# A time ceiling for simultaneous splicing with priced interfaces

**Result for [windows](../../../../../../OBLIGATIONS.md).** Let $N$ be the word length, $`H\ge\log_2|Y|`$ a bit budget for the nonempty accepted catalogue $Y$, and $c$ a positive integer price per change of active donor. With one bit per change of owner between consecutive visits to a binary cell, a single schedule of length

```math
\left\lceil N/c\right\rceil\max\{c,\lceil H\rceil\}
```

passes **every** test below, even with fractional ownership chosen after seeing the schedule. This bounds what the numerical comparison can rule out. It does not construct a decider. The [converse and sparse example](calibration.md) give the matching order in the specified range. With the explicit prices in [both December arguments](comparison.md) this gives a ceiling of $O(NS)$ at fixed rational threshold exponents. Even reducing the price to one bit gives $`O(NS\log S)`$ when $`S\ge n`$.

## Which inference is bounded?

Consider full head schedules with one work head starting at zero, displacements in $`\{-1,0,1\}`$ and one input head consuming the $N$ bits in order. A vertex $t$ is a transition at its **old** work cell. Write $`b_t=1`$ for a consumption and zero otherwise, including stalls and steps on the end marker. One final bit is due. Padding a fast acceptance by a scan is allowed with its cost included. There are two families of links.

* A horizontal link joins consecutive transitions in time. Its price accounts for switching the donor of the active task, including switches without motion.
* A vertical link joins successive visits to the same work cell, however far apart. A change of donor can require agreement on the stored bit. A region snapshot may pay for many such links at once, one per cell. Ports and stored bits are distinct fields even if their changes coincide.

Take any finite set of labels $Z$. At each vertex assign weights $`p_{tz}\ge0`$ with $`\sum_z p_{tz}\le1`$. The unassigned mass is a dummy. Write $`x_+=\max(x,0)`$. The price multiplier for a link with endpoint vectors $p,q$ is total variation after filling in the dummy,

```math
\rho(p,q)=\max\left\{\sum_z(q_z-p_z)_+,\ \sum_z(p_z-q_z)_+\right\}.
```

Write $X$ for its sum over horizontal links and $V$ for its sum over vertical links. For unit ownership this counts a switch once, even if both incident records store it. Fractional tests can share ownership or use different scales. For example three windows on the three pairs of a triple, each of weight one half, satisfy the packing constraint. No random selection of disjoint whole windows has those marginals, since at most one pair can be selected.

Grant the proof any numbers $`0\le d_{tz}\le b_t`$ with $`\sum_t d_{tz}\le H`$ per label. Its input credit is

```math
D=\sum_{t,z}p_{tz}d_{tz}.
```

A test can reject a purportedly fast schedule only by obtaining

```math
D\gt H+cX+V . \qquad (1)
```

Thus it pays for one entire catalogue, regardless of the number of windows. Larger record bills or smaller credits are allowed. The class also permits a contradiction by a nonnegative weighted sum of these differences, including averages over source entries, with one schedule per entry and repeated schedules allowed. In this step only head geometry, consumptions and these numerical inequalities constrain the schedules. They may obey arbitrary rules for selecting tests. An argument excluding some schedules by another machine property has additional information.

## Why this covers projection counting

For one label owning a set $J$ of consumptions, full weight there allows $`\min(H,|J|)`$ bits. This covers log support and min-entropy of a fixed projection of **any** distribution on $Y$. For fixed weight $w$ throughout that window the allowance scales by $w$. A window may have many disconnected visits. The test grants fresh use of the same cap for each new label. It assumes no common independence order or spatial scale.

A valid product **lower** bound needs more. Fix a reference accepting path. Require every simultaneous choice of one tuple per local fibre to admit a replay. Require the chosen data to determine distinct hybrid words and soundness to place all of them in $Y$. Then the sum of the log fibre sizes is at most $H$. Statistical independence of the original path samples plays no role. If only some choices work, count the joint image. For example, order the windows and group possible outputs by the data already fixed. For each group, the next projection adds at most the smaller of $H$ and the number of fresh positions in it, in log support. Indeed a donor comes from $Y$ and must agree on intersections. This gives an upper bound by multiplying the maximum numbers of extensions at successive stages when the outside is fixed. A product of **marginal** counts need not be achievable. The numerical test grants the stated credits even if the proof has yet to justify them. It gives no splicing theorem for arbitrary fractional windows.

In the [versioned derivations](comparison.md), take $`N=2^n`$ and $c=n$.

* Thistlethwaite's slot gets one label on its active steps. Only intact blocks contribute. Allocate their bits at consumption times. After the per-slot slack is removed the local demand is at most $H$ by projection support. Clip negative demands to zero. The explicit crossing data or an internal cut header cover $n$ bits per active switch. A snapshot covers each cell whose owner changes between visits. Even if several cuts intervene, each cut of a given cell falls in at most one gap between successive visits. The initial blank and the unconstrained end cost nothing here. Replacing actual intact length by a lower bound using split blocks and upper bounding prices only weakens the test.
* Khanukov counts consumed bits. A record charging at least its projection length contributes no positive difference and can be erased to the dummy along with its charge. For the rest, uniformity on the relevant rows puts the length at most $H$. Keep their colors on **all** their active steps, including stalls. Each switch involving a retained color has at least one retained port. Its fields cover $n$ bits. If successive visits differ in retained ownership, at least one retained mark in between pays for that cell. This handles switches into or out of an erased color. Marginal bounds in this argument apply to a fixed record's set before conditioning on fast acceptance.

In each case cheaper geometric prices in (1) give the proposed proof *more* freedom. The actual codes also charge indices, multiple incidences or other overhead. The lower bound on the bill here is a restriction on the accounting rule. A universal lower bound on compressed message length would be a different assertion.

## A common schedule for all the tests

Let $`w=\max\{c,\lceil H\rceil\}`$. Traverse cells zero through $w-1$ and back in alternating sweeps. Each sweep visits every cell once and stays on the endpoint on its last step so the next sweep can start there. Consume up to $c$ pending bits on the first steps of each sweep, pausing otherwise. Use $`\lceil N/c\rceil`$ sweeps, with a possibly shorter payload on the last. Additional end padding cannot improve (1). It adds no credit and leaves every old link between successive visits intact.

Arrange the steps by sweep $i$ and physical cell $j$. Write $`X_i`$ for the sum of horizontal variations **within** sweep $i$, ignoring turn links. Symmetry of $`\rho`$ permits either order. Let $`V_j`$ be the vertical sum in column $j$. Pick a column $a$ of minimum variation, so $`HV_a\le V`$. For each label put

```math
M_z=p_{1az}+\sum_i(p_{i+1,a,z}-p_{i,a,z})_+ ,
```

where the sum is over successive sweeps. Then $`M_z\ge p_{iaz}`$ for every $i$, and $`\sum_z M_z\le1+V_a`$. At any cell the total positive excess of its label weights over these bounds is at most the variation along the sweep from $a$, hence at most $`X_i`$. Therefore

```math
\begin{aligned}
\sum_z p_{ijz}d_{ijz}
&\le \sum_z M_zd_{ijz}+b_{ij}X_i,\\[0pt]
D&\le H\sum_z M_z+c\sum_i X_i\\[0pt]
 &\le H+V+cX .
\end{aligned}
```

The same schedule can be repeated for all words, paths or seeds in the numerical relaxation. The labels, weights, anchor and credits may differ every time. This proves the ceiling and its averaged version. In particular there is no requirement that the same shift be cheapest for all words.

For the matched MCSP catalogue the gate count gives $`H=O((S+1)\log(n+S+2))`$. With fixed $`0\lt\mu\lt1`$, $`S=\lfloor N^\mu\rfloor`$, this is $O(nS)$. At $c=n$ the schedule has length $O(NS)$. With one bit per switch the extra logarithm still leaves the exponent gain at most $`\mu+o(1)`$. Neither estimate permits a gain whose ratio to the threshold exponent is unbounded. The argument uses a cap on local information **and** the price of changing its location. A cap on a single projection alone would leave the number and geometry of projections unrestricted.

## Failure tests and scope

* On disjoint singletons, projecting $`\{00,11\}`$ gives four choices if donors are free, two if the donor must be common. On two adjacent pairs overlapping in their middle bit, complete binary pair supports give sixteen raw choices but only eight agreeing words.
* For length two consume the first bit, compare it with the second during a stall and on equality forget it. On another stall cross to a blank cell, then advance and accept at the end. The crossing can have identical old and new public data other than the input symbol on both YES words. Swapping the donor at that crossing with no symbol match would wrongly include $01$ and $10$. No extra output was owed during the stalls.
* In four sweeps of width two, consume at the first visited cell of each sweep. Take $H=2$ and $c=1$. Give the two physical columns distinct labels throughout. Credit four bits, with zero vertical cost. Omitting switch prices would report a false deficit. Instead give the first two sweeps one label and the last two another. There is just one horizontal switch including turns. Omitting the two vertical changes would again report a false deficit.
* The [alternating-block control](../../../../../../BASELINE.md) at revision `6a77fd1c472b5dbd5d38664a2181e9cd90818d19` illustrates why revisiting the same cells need not supply fresh information. On fixed header and length its free block has $m$ bits. On the data sweeps alone, take $H=c=m$. The physical schedule then already has the shape used above. No acceptance claim about the larger MCSP catalogue follows from this example.

Independent local replay checks a **chosen path** and still works with nondeterministic choices. In particular [Thistlethwaite's guessing control](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L55-L59) pays $`O(NS^2\,\mathrm{poly}(n))`$ for guessing one circuit and verifying the table, below $`N^{1.01}`$ eventually at $`\mu=1/1000`$. The schedule ceiling is a different, smaller upper bound on the **proof method**. To distinguish determinism, one can require the same configuration and stored data before the first read of a differing suffix bit, for both completions of a common prefix. Guesses need not agree there. A schedule common to all inputs already shares both head positions, so the missing step must use more than that agreement. It would have to force an additional paid operation despite alternative encodings, a late decision and arbitrary stalls.

The ceiling also leaves open codes paying less than the designated link prices, a smaller conditional output catalogue together with justified larger local allowances, and arguments using actual reachability, rare pattern surprisals beyond the support budget, or coupling across paths. It gives no class separation or new machine time lower bound.

## Verification

[Lean](Sweep.lean), `WindowSweep.sweep`, proves the grid inequality with real weights, arbitrary nonnegative payload bounds of row sum at most $c$, and width at least $H$. Its row and column counts are written with one added. It omits turn prices, which can only help the inequality. On the pinned Lean 4.19.0 and sibling Mathlib environment, `#print axioms` returns only `propext`, `Classical.choice` and `Quot.sound`. The application to records, head geometry and sources is by hand.

[Python](checks.py) maximizes the allowed credit for each tested grid and mask by taking the $H$ largest consumed weights of each label, with integer $H$ equal to width. In units of one half it checks all packings on three sweeps of two cells with two labels, and two sweeps of two cells with three labels. It skips masks with at most $H$ advances since the catalogue alone covers them. On 2,009,552 remaining cases the inequality holds, including 170 equalities with positive price. The script also checks the adverse examples and the shifted tiling counts. Replay from the checkout root with the pinned Mathlib build available.

```sh
dir=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window
python3 -B "$dir/checks.py"
(
  file="$PWD/$dir/Sweep.lean"
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j 2 "$file"
)
```
