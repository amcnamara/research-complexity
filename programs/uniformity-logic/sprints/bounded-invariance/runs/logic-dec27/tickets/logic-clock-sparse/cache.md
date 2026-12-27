# Exact removal of a fixed additive gap

CLOCK · [clock register](../../../../../../OBLIGATIONS.md)

**Claim.** Given any binary two-head machine of the assigned model and integer $`k\ge0`$, there is a fixed machine on the very same words with identical virtual runs and actual peak exactly $`\max(0,d-k)`$ for original peak $d$. This applies to **every** finite run prefix through the corresponding move, including rejections, clipped motion, crossings and accepting halts. In particular testing $`d\le L(m)+k`$ externally is equivalent, word for word, to the unit test on the new machine. A negative answer at unit would therefore also cover every fixed nonnegative additive allowance.

## Controller

Track the two original, virtual heads in the same order of names as before. For each name keep a queue of at most $k$ symbols immediately preceding the corresponding physical position. Include markers and conceptually repeat the right marker forever to its right. Initially the queues are empty. A virtual read returns the queue front if present, otherwise the scanned symbol. The virtual state and reads prescribe one joint instruction. Replace a requested move from a virtual right marker by a stay.

Use physical **requests** as follows. The real machine clips at the right marker. A clipped request can still enqueue a right marker.

1. If both virtual heads move, request both moves. If neither moves, request neither.
2. If just one moves and the stationary head's queue has fewer than $k$ symbols, request both moves.
3. Otherwise the stationary head's queue is full. Leave it still. If the moving head's queue is nonempty leave its physical head still too. If empty request just its move.

For each requested physical move append the current physical symbol. For each actual virtual move discard one symbol at the front after appending. These are single finite table updates. In case 1 even a full moving queue stays within capacity at the end. If needed the virtual control can store all these data in a finite product, since $k$ is fixed. Perform the update even on a transition entering a terminal state. No comparison of positions or detection of a change of leader occurs.

## Proof

Write $x,y$ for virtual positions, $a,b$ for the two queue lengths and $e$ for the right marker position. Regard $`X=x+a`$ and $`Y=y+b`$ as positions on the conceptual tape. The physical positions are $`\min(X,e),\min(Y,e)`$. A request increments the corresponding conceptual position by one. The queue updates preserve exactly the intervening symbols, including any repetitions of the right marker. Induction proves equality of all virtual reads and controls. There is one physical transition per virtual one. A physical loop cannot cause an erroneous rejection of an accepting run since equal configurations have equal subsequent behavior, including the buffered simulation.

Fix any prefix and let $d$ be its virtual peak. The initial conceptual displacement is zero. A simultaneous pair of requests or of stays does not change it. The only way to increase $`X-Y`$ is for the first virtual head alone to move with its own queue empty and the second queue full. Immediately after this move,

```math
X-Y=x-y-k\le d-k .
```

The reversed roles bound the other sign. Thus $`|X-Y|\le\max(0,d-k)`$ at every step. Clipping both coordinates to $e$ cannot increase distance. Conversely each physical head is ahead of its virtual head by between zero and $k$. The signed errors differ by at most $k$, so at a virtual peak the physical gap is at least $`d-k`$. This gives equality for every prefix. It also gives the supremum on infinite runs.

## Consequence for sparse raw lengths

Suppose the raw accepting lengths themselves contain no infinite progression. For any sequence of accepting words of unbounded lengths with

```math
\limsup (m+1)2^{-d}\gt0 ,
```

choose $k$ with $`2^{-k-1}`$ strictly below the upper limit. On infinitely many of the words $`m+1\ge2^{d-k-1}`$, equivalently $`d\le L(m)+k`$. The new machine therefore answers the unit question positively because it has the same raw support. In particular a negative unit theorem would force a little-oh bound on every such family. A positive upper limit alone without a support condition does not give sparsity. In [the four-letter example](four.md) the separate bound of one raw length per width already gives sparsity after every fixed cache choice.

## Verification

[Cache.lean](Cache.lean) proves the position and capacity invariant, legality of each conceptual move, both clipping inequalities and the equivalence of peak tests. Run from `lean/` with `~/.elan/bin/lean -t0 -DwarningAsError=true` on the relative file path. Lean 4.19.0 printed only subsets of `propext`, `Classical.choice` and `Quot.sound`. The translation to finite control and preservation of queue contents are hand proofs.

Run `python3 -B cache.py` here. [The test](cache.py) gives the controller only its buffers, scanned symbols and virtual requests. It tries every joint request sequence through seven steps for cache sizes zero through five and one word at each length zero through seven. On 1,048,560 prefixes it checked the peak at every possible stop. It also checked every read, position and buffer, including 213,484 clipped physical move requests.
