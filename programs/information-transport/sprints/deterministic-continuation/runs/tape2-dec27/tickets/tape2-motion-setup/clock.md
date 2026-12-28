# Spaced gaps cost time already on a constant suffix

**MOTION · lower bound for the setup in [the construction](setup.md).** The power of $n$ in the linear-prefix case cannot be reduced below one for the [parent layout](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#the-actual-preparation-and-read). This holds even if the machine tries to set up those gaps during the read, with no visible power test. What matters is the location of differences at marker arrival.

## A finite window bound

Consider just one deterministic execution from a blank work tape on $`0^B1^B`$ through the advance onto the marker. Use the [stated model](setup.md#statement-and-conventions). The real cut follows the advance off the last zero. Let $D$ be the set of cells different at arrival from at the cut. Suppose $r$ distinct sites $x$ belong to $D$, each followed immediately by $`m-1`$ sites outside $D$, where $m$ is a positive integer. The reflected version also holds.

Let $q$ be the number of control states, $`a=4q`$. Write $C$ for **work moves** from blank through arrival. For every integer $`b\ge1`$,
```math
C\ \ge\ b\left(rm-3m-r a^b\right).                         \qquad (1)
```
The starting computation, all earlier preparations and all holds are included. The model allows arbitrary temporary coding, erasure, repeated scans and any later computation. There are no assumptions on the order of differences on the rest of the tape.

For each such $x$ take all $m$ length-$m$ windows containing $x$. Their left endpoints are $`x-m+1,\ldots,x`$. These sets of starts are disjoint for distinct chosen $x$, since those sites are at least $m$ apart. In every such window the **last** relative difference is at $x$. Thus each of the $m$ relative locations occurs precisely $r$ times. The statement uses neither a run of solid data before $x$ nor a separately recognizable symbol for a gap.

Discard windows containing the initial head, the cut head or the arrival head. At most $3m$ starts are lost. On each remaining window form one ordered record. Whenever the head enters it, write the side of entry, the state **after** crossing and which of the two input phases this is. Each letter has at most $a$ choices.

* The starting window is blank. Work through the zero entries in order. Start at the indicated endpoint with the indicated state. A crossing step wrote at its departure outside. All subsequent transitions inside see zero, including any advance, through the transition exiting the window. Keep the departing write. The head is outside at the cut, so there is no unfinished visit. A phase-ending advance simultaneous with an exit is included. An advance ending with the head inside the window was excluded.
* Save the resulting cut word. Do the same with the one entries and the permanent marker as stopping boundary. The last advance reads one. Again there is no visit split by the boundary. Without an input position signal the simulated visits need only the common symbol of the phase. Keep the updated window. Comparing the two words recovers the last relative difference.

The record requires the chronological interleaving of entries from the two sides. No lengths of visits are supplied. Each visit really exits on these records by deterministic agreement with the actual run. There are fewer than $`a^b`$ records shorter than $b$ letters and each accounts for at most $r$ windows by the recovered relative location. Every other retained window needs at least $b$ entries.

Despite the overlap, a single unit move enters **at most one** translated window of the given width. A rightward move into $y$ can enter only the window starting at $y$. A leftward move into $y$ can enter only the one ending at $y$. Stays enter none. Thus the total record length is at most $C$, proving (1) on one actual path. There is no division by the width. With $`r\ge12`$ and $`b=\lfloor\log_a(m/4)\rfloor\ge1`$, (1) gives $`C\ge brm/2`$.

## Applying the test without changing the law

The constant-one suffix is an actual planting. Set every field seed bit to one. The whole table is the high input bit, with no gates needed. This word might have tiny mass. The parent's read and layout guarantee is **pointwise on nonzero suffixes**. Even if this test word is exceptional for the distributional statement, the setup through the true zero cut is identical on every extension. No deletion of seed mass can reduce its cost.

For each small data batch take its final data slot as $x$. Here
```math
r=B/k,\qquad m=k/p,\qquad rm=B/p,\qquad
\log_2 m=\mu n+O_\mu(\log n)
```
for fixed packing $p$, with $`k=Q^2=\Theta(Z)`$ as in [setup.md](setup.md#statement-and-conventions). The guard alone suffices for the required gap. Thus $`C=\Omega(Bn)`$. Subtract the $`6B/p`$ read moves, or any fixed linear read bound on this test. The prefix itself needs $`\Omega(Bn)`$ moves and hence at least that many steps, independently of the original $M$. In particular $`\Theta(Bn)`$ setup steps are sharp for this geometry when $`U_M(B)=O(B)`$. This case is nonempty. An original exact decider may simply copy the input in one pass and do its unrestricted exact decision at the marker.

Two variants help locate the restriction.

1. If the layout is explicitly tagged at the cut, take just the zero phase and the data indicator of those tags in place of the relative differences. There are only two head exclusions and two sides per state. This already forces the prefix lower bound with no read hypothesis.
2. More generally if the $D$ sites split into groups of size at most $`c m`$ with intervening gaps of at least $`m-1`$ sites and $`\lvert D\rvert=\Omega(B)`$, their last sites give $`rm=\Omega(B)`$. The same argument costs $`\Omega(B\log m)`$ before arrival for growing $m$ with many groups. For any fixed number of constant input runs one can label each entry by its run and discard windows meeting the heads at all run boundaries. Phases may be split at the observation cuts as well.

A machine copying densely with no growing gaps evades this count. So can a specification that only requires the gaps with high probability on a changing suffix, with no tagged template at the cut. The argument does **not** prove that avoiding future passages alone requires the displayed geometry. In particular it leaves open a different compiler with strictly linear setup and no such arrangement. It is a quantified obstruction to removing the logarithm for the same transfer.

## Comparison

[Hennie, Section II and Theorem 1, pp. 556–558](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=4) uses boundary states on an off-line tape. [Pighizzini, pp. 4–5 and the counting in Theorem 3](https://arxiv.org/pdf/0905.1271v1#page=4) treats compatibility and the cost of many distinct crossing sequences. Here an extra pausable input head is present. The constant phases permit direct reconstruction despite it. The relative gap location replaces a language distinction between spliced words. We count incoming visits to **all translates** and require no recognition of the boundary length. The result concerns an actual prepared tape and its later differences, with no online answer requirement. There is no priority claim.
