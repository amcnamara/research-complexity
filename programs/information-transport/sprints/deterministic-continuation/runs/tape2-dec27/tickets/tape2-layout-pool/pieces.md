# A small circuit meeting a product of arbitrary block constraints

Use the [planting and gate model](pool.md). Fix at most $`k=\lceil33Z/Q\rceil`$ whole chunk names and a common cyclic shift of the $Q$ low columns in each chunk. Tile these cyclic rows by contiguous blocks of width

```math
w=Q/4096,\qquad \ell=\lceil\log L\rceil,\qquad v=L-\log w-8\ell.
```

These are integers for large $n$, $`v=(1/2-o(1))L`$ and $`kQ\le34Z`$. Each block $b$ has a **nonempty arbitrary** set $`A_b\subseteq\{0,1\}^w`$ of allowed mask strings. The blocks can choose their words independently. Put

```math
\Delta=\sum_b(w-\log|A_b|).
```

**Claim.** One can choose a mask in this product giving, after XOR with the planting, a table of circuit size at most

```math
S/4096+2\Delta/v+o_\mu(S). \qquad (2)
```

In particular $`\Delta\le Z/5`$ forces a genuine YES. Equivalently every product on these rows consisting only of negatives must lose more than $Z/5$ logarithmic units from the ambient cube on those rows. This applies even to a product defined by local visits of a particular computation. No list generation, recognition of the sets or efficiency in finding a representative is assumed.

## A prefix that pays for its selection

Treat one block from left to right. At an intermediate step let $A$ be the remaining strings of length $m$ that extend the already selected prefix. Initially $A=A_b$. Its deficit is $`m-\log |A|`$. For a prefix $p$ of length $s$ admitting extensions write $`A_p`$ for the set of suffixes after it, and put

```math
g(p)=s+\log |A_p|-\log|A|.
```

This is exactly the decrease in deficit if we select $p$. It starts at zero and increases by **at most one** per appended bit. It can go down. On a whole allowed word it is the entire remaining deficit.

If the deficit is less than $v$, offer every whole word in $A$ as a final piece. Otherwise, on each path to a word in $A$, offer just the first prefix with $`g(p)\ge v`$. These first hits are prefix-free and have $`v\le g(p)\lt v+1`$. Under a uniform word in $A$ their total probability is one. Under independent fair bits their union therefore has probability

```math
\sum_{p\ {\rm offered}}2^{-|p|}
\ \ge\ 2^{-v-1}\sum_{p\ {\rm offered}} |A_p|/|A|
\ =\ 2^{-v-1}.
```

The final-piece case has probability greater than $`2^{-v}`$. In either case choose a dyadic length range $`[b,2b)`$, $b$ a power of two, having largest fair probability. Here and below $b$ in a length range is a length, independent of the block index. Its mass is at least $`2^{-v-1}/L`$ since there are at most $L$ ranges. This choice uses just $A$. It precedes the choice of any random template at this step.

## Pay for long pieces at the right scale

Use local columns $`0,\ldots,w-1`$. For each dyadic $b\le w$ and aligned interval of **starts** $`[u,u+b)`$, take an independent list of

```math
R=4L^2\,2^v
```

fair binary templates on $`[u,\min(w,u+3b))`$. Use the **same lists in every block**. For the current start $s$ and chosen range, take $`u=b\lfloor s/b\rfloor`$. All candidate pieces in this range fit in the window. Read each template beginning at $s$, and use the first one beginning with an offered piece in the range, conditioning $A$ on the selected piece. If none exists, declare failure for this block.

For a **single fixed block**, once a list at $`(b,u)`$ has been tried successfully, the next start is at least $`s+b\ge u+b`$. Starts only increase, so this list is never tried again along that construction. A new range uses an independent list even if its window overlaps an earlier one. Thus conditional on the history within this block the failure probability at each attempt is at most

```math
(1-2^{-v-1}/L)^R\le \exp(-2L).
```

There are at most $w$ attempts per block. Analyze each block separately, then union bound. The total failure probability is at most $`kQ\exp(-2L)=o(1)`$. This uses no independence between different blocks and makes no conditioning on success in earlier blocks. Fix one successful family of lists. Each nonfinal piece has paid at least $v$ from the remaining deficit, so at most $`\Delta/v`$ nonfinal pieces occur across all blocks.

## Wire count

Subtract the common shift modulo $Q$ and use the high part of that result for the block index. Decode the low $`\log w`$ bits into individual column indicators and suffix indicators for each possible lower endpoint. Cost $O(n+w)$ using shared ORs. For every template materialize the OR of its one-column indicators through **each** successive right endpoint. Extending a prefix OR costs at most one gate. The total cost over a scale is at most $`(w/b)3bR=3wR`$, hence at most $`3wLR\le12\cdot 2^L/L^5=o(S)`$ for the lists together.

For a chosen piece use the prepared right truncation and AND with the indicator of columns at least its start. These wires are zero off their own pieces. OR them inside the block. Thus at most two gates per nonfinal piece plus one per block suffice. A template is selected by circuit wiring. No gate receives a free lookup operator. For each block enable its result by the chunk and high block tests and OR into the output. These comparisons and combinations cost $`O((k+Q)n+kQ/w)=o_\mu(S)`$ in total, including the test for being in the suffix. The mask is zero elsewhere. Add the [planted lookup](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/recovery.md#a-family-of-possible-descriptions), XOR and even two charged constants. This proves (2). The margin follows from $`1/4096+4/5\lt1`$.

## Comparison and checks

[The earlier weight-slice cover](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/volume.md) prescribes literals and final weights. A block set here may have arbitrary correlations, including one bit determined by the entire remainder. The new step uses conditional suffix counts inside a block and lists grouped by both length scale and start interval. This keeps the cost linear in $w$ per list size per scale, even when $w$ is proportional to $Q$. [Linial, Luby, Saks and Zuckerman](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=1) give small hitting sets for combinatorial rectangles. Here the resource is the gate count for a *member* of a given rectangle on the planted background. The proof is nonuniform and uses local coding. No priority claim for the general methods is intended.

[Prefix.lean](Prefix.lean) proves existence of the threshold cut on an arbitrary full binary tree with marked leaves, its fair volume inequality and the bound $`2^{-v-1}`$. Lean 4.19.0 reports `propext` for `volume` and also `Classical.choice` and `Quot.sound` for `threshold` and `fair`. [pieces.py](pieces.py) checked 262,938 cases covering every nonempty subset of words through length four and all positive integer thresholds through the length. There were 32,160 cases with more than one scale. It tested 8,591 pieces on 1,080 sets with shared lists, including a list used in 90 different blocks, and six large parameter calculations. The conditional probability, adaptive reuse across scales, gate conversion and estimates in (2) remain hand proofs.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool
python3 -B "$d/pieces.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/pieces.md"
```
