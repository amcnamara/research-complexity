# Local access to a recovered mask on one rejecting continuation

Use the [same model](blocks.md) and [negative certificate](literals.md). Consider the cut just after advancing to the permanent marker, or a specified later point in the marker computation. Count the subsequent moves on **this one rejection**. All compatibility statements below refer to the same $P$, chunk names and weights. The conditions on a representation must hold across alternative inputs, even when the lower bound is claimed on just one of them.

## Literal observations in any order

Suppose $p$ actual entries pin the fact of reaching the cut and the current state and head. For each work cell scanned on the actual continuation, suppose that its symbol **initially at that cut** can be fixed by at most $b$ more actual entries, on the compatible inputs agreeing with those $p$ pins. Take $b\ge1$. Neither nearby locations nor a fixed order are required. Each cell's pins can depend on the actual input. For $s$ distinct cells scanned and $m$ work moves,

```math
c(z)\le p+bs,\qquad m\ge s-1\ge (c(z)-p)/b-1.
```

Indeed pin the union. The actual future trace replays by induction, since first observations agree and later writes are made by that trace itself. A local head visits at most one new cell per move beyond the first. A more precise first inequality counts the size of the **union**. This handles arbitrary fixed placement of literal bits, copying and bounded local functions. A negative needs more than $D/10$ distinct literals when they are the only information used. If the placement and cell functions are fixed over the slice and evaluable from at most $b$ literals each, a decision tree can also simulate them, giving the [adaptive lower comparison](adaptive.md) for the respective mask law.

## Consecutive literal rows force repeated movement

Here is a stronger conclusion under a layout hypothesis. Suppose a set $J$ of at most $`\epsilon D`$ actual literals has the following property. Every compatible mask agreeing there reaches the cut with

1. the actual work head, control and marker,
2. the same locations of disjoint strips, each storing a full row of **mask** bits in order or reversed, one bit per cell with the same fixed pair of distinct alphabet symbols throughout that strip,
3. the same initial symbols on exterior cells scanned by the actual continuation.

Row identities, orientations and symbol codes of these strips are fixed by the condition as well. There can be any finite number of copies, including zero, per row. The exterior can contain arbitrary data fixed by the profile. It can even contain further mask-dependent data to the extent that item 3 holds. Unvisited exterior contents are immaterial. There is **no restriction** on later rewriting, scratch space, visit order or how much was paid to reach the cut. The original literal storage and free data alone allow $J$ empty.

For an absolute constant $`\epsilon\gt0`$ sufficiently small, the continuation must use $`\Omega(DL)`$ work moves. More precisely $`\Omega(D)`$ distinct logical boundaries between consecutive bits inside rows each receive $`\Omega(L)`$ crossings summed over their physical copies. This last sum matters when the number of copies grows. All constants in the motion lower bound may depend on the fixed machine.

### Preserve all visits to one logical block

Use the [block circuit estimate](blocks.md#a-circuit-estimate-for-block-replacements) with $`1024L\le w\lt2048L`$. Fix any one shift from $0$ through $w-1$. Treat as exceptional the block that wraps within a row, any block touching a row endpoint, and any logical block containing the initial or terminal work position in any copy. This costs at most $`3k+2=o(S)`$ blocks. Each other block has a left and a right internal boundary, replicated in each strip for its row. Define its crossing count as the **total** number of transitions across these boundaries in either direction in all copies.

For each such block with fewer than $`\delta L`$ crossings and at most $`\rho w`$ pins in $J$, use this record.

* Record the block weight and the within-block coordinates and values of all its pins.
* For each physical copy of the block visited, record its orientation and symbol code, and its chronological list of visits. Each visit has the side and state on entry and the side and state on exit. A crossing step belongs to the region **departed**. The receiving head is on the known boundary cell, and the marker never changes. Every visit here has both an entry and an exit.
* Concatenate these lists with separators. An unvisited copy imposes no condition. A copy address is unnecessary since each list will impose a local constraint on the **same** replacement word. Adjacent regions may both be replaced.

The log number of possible records is bounded above by

```math
O(\log L)+w(H_2(\rho)+\rho)+C_{\rm machine}\delta L\le L/2 .
```

Indeed the pin choices cost at most $`\sum_{j\le\rho w}\binom wj2^j`$ possibilities. Choose a small positive $`\rho\lt1/2`$ with $`2048(H_2(\rho)+\rho)\lt1/8`$, then $`\delta\gt0`$ small enough. The number of visited copies and length of the visit lists are bounded by the crossing count. A finite alphabet suffices for all code, orientation, delimiter and state fields.

For each realized record choose one logical word of that weight preserving its pins and admitting **all** the listed local histories. To test admission in one copy, initialize it with the word in the specified code and orientation. Start each visit at the given entry. Run inside, including its writes and exit step, require the stated exit, and keep the changed contents for its next visit. The actual word witnesses existence. The same choice for a record works in every context realizing it. There is no runtime requirement on this existential choice.

Replace all these logical blocks and all their physical copies at once. Leave every other block unchanged. We still have the prescribed counts and pins, so the cut hypotheses hold for the altered input. Decompose the actual computation into consecutive visits to replaced regions and the unchanged exterior, where the latter now includes the blocks left alone. Follow that order. Exterior fragments replay exactly, since they see the prescribed initial symbols where needed and the same subsequent writes. Each replaced region receives the next stated entry and supplies the stated exit, independent of its elapsed time. A direct transition between replaced regions is consistent because the exit determines the adjacent entry. The start and halt are outside the replacements. This inductively constructs a rejection on the altered input. Empty histories, partial overwriting and repeated returns cause no extra condition.

### Count each move only once

There must be more than $`S/2^{16}`$ blocks left unchanged by rule, since otherwise the common set of at most $`2^{L/2}`$ representatives gives a YES by the circuit estimate. Those with too many pins number at most

```math
|J|/(\rho w)\le\epsilon S/(1024\rho).
```

Take for example $`\epsilon=\rho/2^{10}`$. After discarding these and the $`o(S)`$ endpoint exceptions, $`\Omega(S)`$ blocks have at least $`\delta L`$ crossings each. Charge each to a bounding logical edge with at least $`\delta L/2`$ crossings. Each edge receives at most two such blocks, so there are $`\Omega(S)`$ such edges **for this shift**.

Label the boundary immediately before logical coordinate $x$ by $`x\bmod w`$. Each charged boundary has the chosen shift as label, even if a physical copy is reversed. Repeat the argument on the **same run** for every shift. This gives $`\Omega(wS)=\Omega(D)`$ distinct logical edges. A work move can cross only one physical edge, which belongs to at most one logical edge. Thus the total charge is $`\Omega(DL)`$. The argument gives no lower bound on edits. The [input charge](blocks.md) uses earlier transitions only.

### Variants and limits

The same proof works for strips of the **raw** designated rows if the cut conditions hold across **all** raw replacements on those rows preserving the pins, with no given weight constraint. Then omit the block weight, use raw words in the dictionary, and override $P$ in the circuit. This includes an ordinary linear copy with fixed markings outside those rows or at their ends (leave end blocks alone). With the mask counts fixed, preserving raw weight would generally give the wrong constraint.

The pin allowance has a specific meaning. It bounds how much literal agreement suffices to preserve the observed representation, including any extra tracks outside the strips. Merely counting the number of additional metadata bits gives no such bound. Unrestricted heterogeneous tracks inside the rows, arbitrary recodings and arbitrary permutations within rows are outside this stronger proof. For example a comparison pattern stored beside every literal would have to be available to the replay of the block. A pattern of length $w$ need not fit into a short visit record. See [the recovery comparison](recovery.md) for the precise use and the precomputation escape.

## Checks and related work

[The earlier interval proof](https://github.com/amcnamara/research-complexity/blob/46519fb13419f5ab9ae49c0b35bc353bf615cdfa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals/Visits.lean) formalizes projection and assembly of local paths. For adjacent replaced regions take the outside state at a handoff to include the next position and control, with zero intervening outside steps allowed. I rechecked that file using Lean 4.19.0. `project` has no axioms and `assemble`, `exchange` and `gaps` use `propext`. [Grid.lean](Grid.lean) verifies the last sum over residue classes given the edge counts and charges. Its two lemmas use `propext`, `Classical.choice` and `Quot.sound`. The application to transitions, the choice of one representative for all copies and the synthesis cost are hand arguments.

[motion.py](motion.py) checked simultaneous substitutions with two copies, reversal, repeated visits and overwriting. In 12,288 strip trials there were 11,008 changed blocks with complete visit histories and verdicts preserved. In 500 distinct record tests choosing the first representative without enforcing weight would have changed the count. The finite tests also checked 27 grids for multiplicity and disjoint shift labels.

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-layout-witness
python3 -B "$d/motion.py"
python3 -B "$d/formal.py"
git show "46519fb13419f5ab9ae49c0b35bc353bf615cdfa:$r/tickets/tape2-check-intervals/Visits.lean" |
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true --stdin)
node graph/github_math.cjs "$d/blocks.md" "$d/motion.md"
```
