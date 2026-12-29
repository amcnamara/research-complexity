# Expensive corrections on the full split selector

**GUARD · reuse · candidate obstruction.** On the fixed Lift2 family there is a separator within the original cap for which the very first correction needs exponential monotone size. At logarithmic block size a single legal product makes *every* split through depth $`\log_2(P/\ell)-O(1)`$ expensive. The same product attains the maximum possible simultaneous load in [equation (10)](bands.md#an-unconditional-consequence-of-single-block-hardness). These are limits on the proposed guard hypotheses. This example has a constant saving, so does not exclude a proof exploiting a growing saving.

## Fix the circuit first

Keep [the exact host and promises](guard.md), [the lower premises and notation](bands.md#the-exact-host-input-and-scale) and the [reviewed 32-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Let $G$ be a constant integer bounding the number of vertices of each group. The number $D$ of incidences of edges crossing between groups satisfies

```math
 2(v/G-1)\le D\le 0.0009v
```

eventually. The lower bound uses connectivity after contracting the groups. The upper bound is from the review. Write $S$ for the sum of dimensions over groups. Each group lists the boundary address strings extendible using enabled tuples with common internal edge addresses and takes their binary affine hull. An empty list contributes zero and is separately detected. These dimensions are monotone under adding tuples. A positive has a global choice of crossing addresses in every hull. A covered negative has none. Indeed, summing its affine parity equations inside each group cancels internal edges, giving an equation valid on the whole hull. Summing those equations cancels crossing edges and contradicts the singleton charge.

Use width four, with $`K=\lfloor D/4\rfloor+1\le P/65536`$ real bins and $`k=\lceil\log_2 K\rceil\le\lceil\ell\rceil-16`$. Choose a balanced implementation, with the same continuation from the [reviewed selector](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md). Recursively split a list of real bins at its middle, the smaller half on the left in a tie of rounding. A singleton continues left through any remaining levels. Compute the selector also on empty lists, using the stated score convention. The output still checks nonemptiness.

At each depth with $n'$ nodes, take the OR of the node flags AND their positive thresholds for the first bin on the right. Give singleton nodes threshold false. Negate this shared bit once. Form both child flags by AND with the respective bit wires. Starting at true, only the correct node is active at each step. Thus the word of actual NOT inputs is a strictly increasing encoding of the bin $`\lfloor S/4\rfloor`$, allowing holes. Differences in word indices dominate differences in bin indices. Before simplification the padded selector uses

```math
 \sum_{i=0}^{k-1}\big(2^i+(2^i-1)+1+2\cdot2^i\big)=4(2^k-1)
```

gates including the NOTs, in addition to rank thresholds. The latter take $`O(P^2)`$ gates by the positive sum recurrence on bounded local scores. Send the unique reachable flag for each real bin to the old continuation. The wiring change preserves the reviewed $`O(P^6)`$ total, hence $`s\le P^8`$ eventually. All gates of the continuation and all flags are physical. No NOT is used outside the selector.

## A reversed pair of exact scores

At a supported scale $t$, take one of the pieces $U$ of at most $At$ vertices in [the lower construction](bands.md#the-exact-host-input-and-scale). Write $`L=4GAt`$. All groups meeting $U$ together have at most $L$ crossing incidences. For integers

```math
 0\le \sigma,\qquad \sigma+L\le \tau,\qquad \tau+L\le D ,
```

any monotone test accepting the positives at score $`\sigma`$ and rejecting the negatives at score $`\tau`$ costs at least the raw block separation size.

Use the raw internal address rows and slope columns of the piece. In groups meeting $U$ give each vertex outside $U$ just the zero tuple. On a row the tuples are now fixed and consistent there, so each such group contributes zero. On a column their summed contribution is some $`d\in[0,L]`$, including the empty-list convention. Elsewhere start with zero tuples only. In any fixed order release the first $z$ unaffected crossing incidences, allowing both address values independently on those coordinates. Leave all other coordinates zero. These groups have subcube lists of total dimension exactly $z$. Boundary incidences can be varied independently for computing the lists, even when the other end of an edge stays fixed.

For rows use $`z=\sigma`$, for columns $`z=\tau-d`$. The rows extend by zeros, while the column cover enables every outside tuple by the charge path. This realizes the exact scores. Since $`\sigma\le \tau-d\le D-L`$, specializing **both** exteriors to $`z=\sigma`$ preserves acceptance of the rows and can only decrease the answer on columns. This is a wire and constant substitution. The column-dependent choice of $d$ costs nothing because it never has to be computed by a circuit.

Take first $`t=\lfloor cP\rfloor`$ for a sufficiently small fixed positive $c$, so a piece exists and $`L\le D/4`$. Scores zero and $`4\lfloor K/2\rfloor`$ meet the inequalities eventually. They lie on opposite sides of the root. By the reviewed lower premises $`\log_2(2g+1)\gt\lambda t/768-2`$ for the binary test size $g$. Thus even the root test in [equation (1)](guard.md#what-information-suffices) needs $`2^{\Omega(P)}`$ gates. The one-split converse there applies to arbitrary replacements through that stage with the stated taps. This does not rule out redesigning the computation.

Now take $`t=\lceil(768/\lambda)(10\ell+6)\rceil`$ as in (8). At every depth $j$ with

```math
 4(\lfloor K/2^j\rfloor-1)\ge L ,
```

each split above that depth has at least $`\lfloor K/2^j\rfloor`$ real bins in each child. Use the first scores of its two children. Their separation and the slack after the higher one meet the hypotheses. **All** $`2^j-1`$ tests cost more than $`4P^{10}`$ each. This covers $`j=\log_2(P/\ell)-O(1)`$ with integer rounding and a sufficiently large constant subtraction.

## One product, many blocks at each split

Still at logarithmic scale take

```math
 m=\min\left\{\left\lfloor\rho n/t\right\rfloor,
              \left\lfloor v/(G(At+4L))\right\rfloor\right\}
   =\Theta(P/\ell).
```

Choose $m$ disjoint pieces $`U_i`$. They meet at most $mAt$ groups among at least $`v/G`$. Reserve $4L$ different untouched groups per block, disjoint across blocks. In each designate one crossing incidence, possible by connectivity. Assign all vertices of those groups and of $`U_i`$ to block $i$. Distribute the remaining vertices evenly. This partitions the original ports into $`O(\ell)`$-vertex blocks.

* A positive of block $i$ contains an internal coherent row on $`U_i`$ and contains the zero tuple at every other vertex of this block.
* A negative lies below a slope column on $`U_i`$, with arbitrary remaining ports of its block.

Use the identity map. The internal rows combine because all noninternal addresses can be zero. A column at any one piece covers every outside tuple using the charge path. Every block retains the lower bound by fixing spare ports high. The preceding exact-score construction works on this product too. Every other piece still has its zero row, and all the exterior vertices required on positives still have zero tuples. Thus even (9) uses all the original boundaries here.

Save **arbitrary** positives in any subset of blocks and keep the rest at ones. At this exterior let $T$ be the score with all remaining blocks still high. For each fresh candidate $i$ the reserved groups of that block alone give $`T\ge4L`$. Replacing just $`U_i`$ by a raw row or column loses $`0\le d\le L`$ in score, since only groups meeting it can change. In the first $z$ of its reserved groups fix the designated coordinate to zero by deleting the tuples having one there. Each such group was completely high, hence loses exactly one dimension. No internal constraint changes.

For **every** pair of integer losses

```math
 3L\le a\le4L,\qquad L\le b\le2L ,
```

use $`z=a-d`$ for rows and $`z=b-d`$ for columns. Both choices are feasible. The first is at least $2L$ and the second at most $2L$. The resulting scores $`T-a\lt T-b`$ give the same inverted pair of complete words for **every fresh block**. Their bin gap is at least $`\lfloor L/4\rfloor`$. Any test of that pair on a given block can be specialized to a raw separator by setting $`z=2L`$ on both signs. This raises the row inputs and lowers the columns. Alternatively $`z=b`$ works by [`commonPad`](Bands.lean). Each pair therefore needs more than $`4P^{10}`$ gates on each slice. This argument fixes every wire outside the chosen block identically for both signs.

There are $`\Theta(L^2)`$ distinct pairs of words per round since each bin covers at most four scores. For any one pair the first differing prefix is shared across all fresh blocks. In particular $`J=m`$ at the opening in (10). A minimum-word save can drop the word at least as far as the positive with loss $4L$, so the split boundaries from these pairs in successive greedy rounds are disjoint as in (10). The common load persists even with the full host continuation, sharpening the caution about [projection-only upper bounds](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md). The construction leaves open a more favorable product for the load argument.

## Verification scope

[selector.py](selector.py) tests the score arithmetic and actual promises on a finite control, the square of a 320-cycle with adjacent pairs as groups. It uses three active edges across groups, both internal address values and both slopes, one charge and 48 reserved groups per block. It checks all six orders, all eight saved row choices, the path tables, singleton padding and the counted flags. Widths four, seven and eight test rounding only. Across 93 early splits, 14,976 specializations and 73,008 loss pairs the checks passed, including 288 empty and 288 nonempty column cases during descent. This control does not establish any circuit lower bound. The graph and hardness arguments here are hand deductions using the three cited premises.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard
python3 -B "$d/selector.py"
node graph/github_math.cjs "$d/selector.md"
```
