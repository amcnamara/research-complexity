# A ceiling even with the observed records and tape contents

**Decision.** There is a second obstruction beyond the [entropy calculation](joint.md). Give a splicing argument all selected accepting paths, all their actual record frequencies, and the ability to recombine pieces arbitrarily often against a common reference path. In the following relaxation **every** nonempty language at length $N$ with log size $h$ has such evidence at cost

```math
O\left(\frac{N(1+h)}{\log(2+h)}\right).
```

A change of starting time encodes an input chunk. Repeated visits carry a fixed description of the entire word. Any altered chunk forces a complete sweep from one donor, and a single altered cell forces that donor across all sweeps. Even independently selectable **local** fibres cannot violate the catalogue bound. This is a limitation on the use of selected paths. The other branches of the machine can be unsound.

## Precise relaxation

For each positive length $N$ fix any nonempty $`Y\subseteq\{0,1\}^N`$, $`h=\log_2|Y|`$. Supply one accepting path for each word in $Y$, all reaching the marker and of equal duration at this length. Every path uses the same fixed finite relation of local nondeterministic transitions, even across lengths and catalogues. Use a separate pausable one-way input with persistent end marker, initially zero binary work tape with cells indexed from zero, both heads starting at zero, unit moves or stays, writes to the scanned cell and one final answer. There is no length advice in the relation.

A splice takes one reference from the supplied paths and one donor from them at each step, at that very time. A transition includes the observed symbols. Allow any choices consistent with the following rules.

1. At a change of donor the public port agrees on both sides and with the reference. This includes time, control state, work position, input cursor and current input symbol, even during a stall. A splice must replay with its actual read symbols and one input word.
2. At successive visits to the same work cell in the assembled path with different donors, the written bit on the first visit and read bit on the next must equal the reference bit at some cut after the first step and before the next visit. For the construction all relevant cells are constant after initialization. Use the reference's **post-initialization** value including the handoff from the initializing write to the first read. No requirement is imposed on the final unused contents.
3. Require soundness of every such replay, including iterated replays using previous hybrids as donors or references. Require no fact about other branches of the relation. Records can be priced with any valid joint or separate code. Choices of windows, laws on paths and common references can depend on the data.

The equality in rule 2 is implied, for example, by ownership of each cell through time, with the active donor owning the actual visited cell and both old and new owners matching the reference at each transfer. In an interval between visits, follow the ownership changes of that cell. This suffices provided that an owner can only write the cell by supplying an actual visit while it owns the cell. Between successive visits each intermediate owner then preserves the value from one transfer to the next. In the construction all donors preserve the value after initialization. Crossing into another work tile does not transfer the contents of the old tile. Snapshotting a tile on recoloring does. The rule is about actual visits, which can occur at different times on different paths.

These are sufficient hypotheses for the ceiling. Any more restrictive replay family on these paths has the same obstruction. One application is to slot and color arguments that get soundness only by splicing at common reference ports and marks. For the [December comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` see [Thistlethwaite, §§3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L175) and [Khanukov, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127). Here the horizontal argument only needs time and work position. The local matching and soundness hypotheses must be checked anew for any different splice.

## Timed sweeps

Set $`W=\max(2,\lceil h\rceil)`$, $`c=\lfloor\log_2 W\rfloor`$ and $`g=\lceil N/c\rceil`$. Choose any injection $`e:Y\to\{0,1\}^W`$. Split $x$ into consecutive chunks of $c$ bits, with a possibly short last chunk of known length for this experiment. Let $`s_i(x)`$ be the unsigned integer represented by chunk $i$. It belongs to $`[0,W-1]`$ and determines the chunk given its length.

Use cells $`1,\ldots,W`$ for the description and the two neighboring cells as turn positions. Start by stepping right and guessing and writing $`e(x)`$ from left to right, moving right on each write with input stationary. This takes $`W+1`$ steps and ends at $`W+1`$. For each chunk take exactly $`2W+1`$ steps.

* Wait at the starting turn position for $`s_i(x)`$ steps and move one cell inward.
* Visit each of the $W$ interior cells once, preserving its bit and moving one step toward the other end. For a chunk of $b$ bits, advance the input on the last $b$ of these visits. Pause on all other steps.
* Stay on the arrival cell for $`W-s_i(x)`$ steps. The next sweep moves in the opposite direction.

After all sweeps accept on the end marker in one step. Thus the total is

```math
T=W+2+(2W+1)\lceil N/c\rceil .
```

This gives the stated bound since $`h\le N`$. Initialization can guess both bits and when to stop. In a single sweep state the relation allows preserving the work bit, either input motion and any unit work motion or stay, with acceptance possible at the marker. No counter or lookup of $e$ is performed. The chosen paths fix the guesses, timings and directions. In particular this relation itself accepts other words too. The only soundness used by the relaxation is closure of the supplied paths. Adding common stationary padding at the marker is harmless.

## Why a splice returns a supplied path

All supplied paths agree on the work position at every sweep boundary. In a sweep the assembled head must leave the starting turn position and reach the other one. In the interior every step moves in the same specified direction on all donors. At the destination only stays are available until the next sweep. Thus there is exactly one visit to each interior cell. Inside that sweep the visit to the cell of traversal rank $`a\in\{0,\ldots,W-1\}`$ begins at relative time $`s_i+1+a`$. Time and position fix the offset, also for a reverse sweep. At an internal change of donor both offsets therefore equal the reference offset. A donor supplies the same chunk throughout its portion. Since the advance ranks depend only on the length of that chunk, the assembled word uses this chunk. A change that occurs during a turn may pick another departure time, but there is no consumption at either turn.

Index the visits by row $i$ and physical interior column $j$. Write $`d_{ij}`$ for the donor there and $r$ for the reference word.

* Adjacent columns in a row have the same donor, or both donors have the reference chunk at $i$. Consequently every entry supplies the same chunk in its row. A row with a changed chunk has one donor throughout.
* Adjacent rows in a column have the same donor, or both have the reference bit $`e(r)_j`$, by rule 2. Thus the description bit is constant down each column. An altered bit forces one donor down that column. Its value also equals the initializing write by replay.

If a row changes, let $d$ be its donor. The assembled description is then $`e(d)`$. Since $`d\ne r`$, some column changes by injectivity. It intersects the distinguished row and hence has donor $d$ throughout. Every row now supplies the corresponding chunk of $d$. If no row changes but some column does, its single donor must supply every chunk of $r$ and hence be $r$, a contradiction. Thus in all cases the assembled word and description come from the same selected path. The offsets, entire head schedule, control, work contents and input observations are fixed by this pair. The splice reproduces that path, proving closure by induction for arbitrary finite iteration.

**Independent local choices.** Fix a reference and any disjoint partition into slots. Suppose each slot can retain the reference or choose any one of its locally matching tuple donors, and every such simultaneous choice replays using only the chosen paths and the reference. At most **one** slot can have two different tuples. Indeed, change just one slot. The altered word must equal its donor by the changed-row argument. If a second slot could change alone, the two single changes would give distinct donor words, differing from the reference on disjoint nonempty sets. Make the same two changes together. The resulting word differs from all three allowed paths, contradicting the same argument. This conclusion needs the same choices to remain available independently. A new provider depending on both choices is an additional operation.

## What breaks without the common reference

Use the eight words of even parity on four bits and the first three bits as their descriptions. Then $W=3$ and $c=1$. Allow changes with just pairwise matching. The following splice has word `0001` and description `000`.

1. Initialize and take the first two sweeps from `0000`. Start sweep three on that donor and take columns three and two from it.
2. Switch to `0101` at column one before the advance. Both donors see zero at input three. Column one has stored bit zero on this new donor. Remain on `0101` through the turn and column one of sweep four.
3. Switch to `1001` for columns two and three of sweep four and finish there. Both donors see one at input four. Columns two and three store zeros on `1001`.

The switches match in time, state, head, cursor and current symbol. The visits agree on every reused cell. No common reference among the eight paths covers all these seams. Although these transitions are locally legal, the assembled word has odd parity. Arbitrary mutually fitting fragments, or global soundness on all branches, can therefore supply information that is absent from the ceiling.

## Calibration and verification

Write $`N=2^n`$. For $`h=N^{\delta+o(1)}`$ at any fixed $`0\lt\delta\lt1`$ the duration is $`O_\delta(Nh/n)`$, the order of the [old sweep](../tape-window/ceiling.md) with logarithmic switch price. This time no minimum bit price on a port or cell is imposed. Even a rule that knows the actual support of every possible reference product must admit these paths if the three requirements are its only constraints on executions. For the [sparse catalogues](../tape-window/calibration.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` one can take integer $`h=\lfloor N^\delta\rfloor`$. One can run the local fast-mass argument there with the supplied common duration in place of the padded budget, leaving every upper estimate unchanged. It uses soundness of just the common-reference color splices. Each recoloring snapshots all corresponding cells and each color transition matches a timed port. A matched color has exactly its reference active times. Its donor cannot visit that color’s tile during its tenure without supplying the transition, so successive transfers across a gap also satisfy rule 2. Thus it also gives the reverse order for this relaxation with a fixed bound on the number of states, when the tested paths are equally long. For short paths its union bound would put at most $`1/N`$ of the uniform words below the stated time, contradicting supply of one such path for every word. This invocation relies on the local replay and record estimates in the cited argument.

For the matched circuit catalogue with threshold $`S=\lfloor N^\mu\rfloor`$ at fixed rational $`0\lt\mu\lt1`$, elementary gate counting gives $`h=O(nS)`$. The displayed ceiling is then $`O_\mu(NS)`$ by monotonicity of $`(1+h)/\log(2+h)`$. A fixed power gain remains out of reach as $`\mu`$ shrinks. A genuine decider would have to enforce soundness outside these selected paths. In particular the construction does not provide a fast verifier. The [guess-and-verify control](../../../../../../LITERATURE.md) pays the verification cost and is a separate exclusion for arguments insensitive to determinism. Here the selection of a full description before seeing the future already violates agreement of deterministic actions on a common prefix. The first missing step is a consequence of that agreement with fixed control, or a use of soundness beyond common-reference recombination.

[Closure.lean](Closure.lean) proves the finite grid implication for arbitrary row and column observation types with separating word and description coordinates. It also covers one row or one column. The translation from timed paths to those link hypotheses, the independent slot corollary and the asymptotics are by hand. Lean 4.19.0 with `lean -t 0 -DwarningAsError=true PATH/Closure.lean` from `lean/` reports no axioms for `WindowGrid.line` and only `propext`, `Classical.choice` and `Quot.sound` for `WindowGrid.closure`.

Run `python3 -B splices.py` from this directory. [The check](splices.py) tries all 16,384 labeled three by two grids with reference on the even three-bit words. Of the 36 satisfying both link rules none escapes. Keeping only the horizontal rule gives 640 escapes of the assembled word and description pair, and only the vertical rule gives 200. The step test also enumerates reachable trace prefixes, merging identical traces with identical last donors on every open link. With widths two, three, four and six, including partial final chunks, every anchored output trace is selected. Dropping the reference requirement at width three produces sixteen traces including the odd example. These finite results test the transfer to physical paths. No independent adjudication is claimed.
