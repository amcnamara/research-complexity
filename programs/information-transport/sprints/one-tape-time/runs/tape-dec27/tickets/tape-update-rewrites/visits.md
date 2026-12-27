# Permuting visits on a single nondeterministic path

**UPDATE · candidate hand argument.** A step of a fixed local control reads one work symbol and one held input symbol. It may replace that work symbol, move the work head at most one site on the integer line and consume zero or one bit of a separate one-way input. The end marker is permanent. Choices are unrestricted among the legal transitions. There is one answer, no position or time signal and no reset. Acceptance means that a finite accepting path exists. We only use soundness on strings of the given length.

Fix one finite accepting path on a binary word $X$ of length $N$. If the answer is early, remember it in the state, drain the remaining input with no changes or work motion and then halt. Include the draining and terminal states among the $Q$ states. Let $W$ be the number of transitions that actually change a symbol through the verdict. A restoration is another change.

Suppose there are at most $`2^H`$ accepted words of length $N$ from this initialization. Assume every length-$L$ factor of $X$ determines its starting index, including factors not at aligned positions. Divide the input into units of $L$ bits and ignore any short remainder. Cut the path after the last advance of each unit. Start at initialization. The **footprint** of a unit includes the work positions at both cuts and all positions between them in time. At most $W$ units contain any change. Call the others clean.

## A permutation rule with arbitrary pauses

Write configurations at times $`0,\ldots,T`$. An arc $`[i,j)`$ consists of transitions from configuration $i$ through arrival at configuration $j$. Attach the word consumed by its transitions, and the entry and exit records

```math
(\text{work position},\ \text{state},\ \text{held letter or marker}).
```

Take disjoint time arcs each consuming at least $L$ bits. Sort them into classes. Within a class require equality of the respective entry and exit records. Require that every arc makes no changes, and that wherever one member reads, the work tape in every other member has the same symbol as in the donor. A common unchanged spatial interval containing the footprints suffices.

Permute all arcs **within each class**, leaving intervening transitions as they were. Give the machine the concatenation of the words consumed by this new sequence of transitions. Its length is still $N$ although individual arc lengths in time and in bits can change.

* At each join the control and work position are the required ones. Each substituted arc preserves the receiving work tape, and sees all needed symbols on it. Thus every outside step still sees its original tape and can make exactly its original choice.
* Inside any piece up to its last advance the held letters are prescribed by the piece's word. After its last advance, any trailing pauses see its exit letter. The new exit letter is correct since the following piece has the required entry letter. More explicitly, work backwards from the permanent marker. For a piece with no advance the entry and exit letters coincide. Otherwise its first consumed bit gives its entry letter. The join conditions propagate through any number of empty words. No crossing step gets to inspect an input bit after advancing past the previous one.
* There is no need for the shifted input index, elapsed time or number of preceding choices to agree. The path still ends in acceptance. If the machine is nondeterministic we use existence of these legal paths, with no probability requirement.

At the first slot where two permutations differ the input words agree through the preceding slots and gaps, so the starts of this slot agree. Its first $L$ bits differ because the two donor arcs started consuming at distinct indices of $X$. This uses disjointness and positive consumption. It works for unequal-length donors and does not require that an observer recover the slot boundaries from the new word.

Consequently if class sizes are $`s_1,\ldots,s_g`$, all positive, then

```math
2^{\sum_j(s_j-1)}\le \prod_j s_j! \le 2^H .
```

In particular the number of arcs is at most $`g+H`$. Counting the accepted catalogue once is valid for **any simultaneously disjoint collection**, even when classes correspond to different work tapes at different times.

## A pivot within an interval

Fix a nonempty spatial interval $I$, possibly infinite, and one cell $`p\in I`$. Split the time line into epochs at exactly the changes made in $I$. A change on transition $t$ separates configurations $t$ and $`t+1`$. If there are $`w_I`$ such transitions there are $`1+w_I`$ epochs of configurations. The tape on $I$ is fixed throughout one epoch, even across arbitrarily many changes elsewhere.

Assign to this interval some clean units whose entire footprints lie in $I$ and touch $p$. Each is in a single epoch. In one epoch, a visit is a maximal interval of consecutive configurations with work position in $I$. Any assigned unit lies within a visit. Select arcs as follows for a visit with $s$ assigned units.

* For one or two assigned units, take the whole visit from its first configuration to its last. A unit with $L$ advances ensures the arc is long enough. Its first position is an endpoint of $I$ or the position at the start of the epoch. Its last position is an endpoint of $I$ or the position at the end of the epoch. The step leaving $I$ is outside this arc.
* For at least three, group assigned units in time order in successive triples, dropping the last incomplete triple. In each triple take an arc from a visit to $p$ in the first unit to a visit to $p$ in the third unit. The entire middle unit is included. The units need not be consecutive on the input. The resulting arcs have disjoint transition sets, even when two footprints share a cut.

In all cases, including $`s=0`$, the number of assigned units is at most five times the number of selected arcs. Indeed $`s\le5\lfloor s/3\rfloor`$ for $`s\ge3`$. Entry and exit positions lie in a set of at most five cells for each interval and epoch, namely the pivot, at most two finite endpoints and at most two temporal endpoint positions. Positions outside $I$ can be omitted. Hence there are at most $`(15Q)^2`$ classes per interval and epoch, using the two records above. The fixed symbols required for permutation come from the common epoch on $I$ only.

This selection also works with one-cell intervals, changes simultaneous with advances, terminal visits and head reversals. It makes no assertion about the set of possible destinations from a pivot.

## Charging several intervals and all depths

Use any ordered full binary tree whose $J$ leaves form a partition of the line into nonempty consecutive intervals. Each node corresponds to the union of its leaves. At an internal node choose the last site of the left child as pivot. Assign each clean unit to the smallest node containing its footprint. If this node is internal, the head visited both children and by locality touched the pivot. For a singleton leaf the pivot is its only cell. Leave other leaf assignments aside.

At a fixed depth the intervals are disjoint. The selected arcs at that depth have disjoint transition sets, since each arc remains inside its interval and the selection is disjoint within it. Apply the permutation rule once to **all** selected arcs at that depth, classifying by node, epoch and entry and exit records. If the height in edges is $D$, at most $W$ changes contribute to the epoch cuts at any depth. Summed over the nodes the number of epochs is thus at most $`2J-1+(D+1)W`$.

Writing $U$ for the number of clean units assigned to internal nodes or singleton leaves, we obtain

```math
U\le5\left((15Q)^2(2J-1+(D+1)W)+(D+1)H\right).
```

Arcs from different depths can overlap. We have charged the catalogue separately at each depth. We have also counted each **transition** changing a symbol in each of its containing intervals. Repeated changes at one position can create many epochs. A count of distinct changed sites would not justify this estimate.
