# How much of the selector can be removed?

**SPREAD · candidate for reuse.** Keep the [family, closures, rank and accounting](spread.md) at the same cap. One can discard NOTs from the width-four selector, supply arbitrary positive circuits at the missing connections, interleave a bounded number of arbitrary new NOTs, and redesign the entire output computation. **Every correct circuit of this form** still defeats the short-prefix test on **every** eligible common product. This answers a pruning objection to the [single-implementation calculation](spread.md). Unrestricted redesign can change the rank splits themselves. That case is open.

## What is optimized

Use the $k$ levels, $B$ bins, score $r$ and bin $q$ of [equation (3)](spread.md#which-circuit-is-observed). Fix any nonnegative integer $a$ independent of $P$. Allow any choice of levels to omit and up to $a$ other NOT gates anywhere. At a level form the common bit $b$ by OR of parent flags conjoined with their respective rank split tests. Start with just the root active. Right children use parent AND $b$. For left children use the following rule.

* At a retained level negate $b$ once and use parent AND its complement.
* At an omitted level no such NOT is required. Use parent AND an arbitrary substitute, even a different one per parent. Each substitute can use the ports and all already available signals through AND and OR. Any additional NOT feeding it counts against $a$.

The other NOTs can read arbitrary available signals. Use a topological schedule respecting these rounds, with the substitutes available before proceeding to the next round. One may schedule the extra gates at any positions consistent with this rule. Allow arbitrary sharing, including optimized binary implementations of the specified maps. Charge actual physical gates once. The output is arbitrary using the ports and available signals, with any NOTs outside the retained levels included in $a$. There is no requirement to return the rank, flags or any other extra bit. It suffices to realize these split and supply rules on the actual computation. In particular the proof never charges the cost of reading every flag as a separate output.

Discard unused logic and count only the surviving circuit. For the optimization take the minimum NOT count and then minimum size, for example, over correct circuits in this class with at most $`P^8`$ gates and all NOTs in the output cone. This class is nonempty by [the original construction](spread.md). The bounds below apply before or after that minimization, in every allowed schedule. If rewiring leaves this class, no such guarantee is asserted.

Let $K$ be the new NOT count and let $`\ell=\log_2 P`$. Use the induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree premises of the [Lift2 review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md). The graph and public charge are already fixed. For all sufficiently large orders the following statements hold.

1. Among the first $`k-\lceil\log_2\ell\rceil-O_a(1)`$ levels at most $`a+1`$ can be omitted. Constants may also depend on the fixed family.
2. For any product hard at $`P^8`$ as in [the quantifiers](spread.md#quantifiers-and-bound), choose the descending sequence by minimizing the **new full transcript**, with any order and ties. For all $`0\le J\le K`$ and all nonnegative scores on prefixes through depth $J$ with positive uniform mean,

```math
 \frac{(m+1)\alpha}{W}=O_a(P/\ell+2^J).
 \qquad (7)
```

3. For blocks hard only at the new actual size $s$, the right side becomes $`O_a(P/\ell+(1+P^{2/3})2^J)`$. Thus $`J=\lfloor\ell/4\rfloor`$ still suffices for the obstruction. These are bounds on the effective count, including small products. No input distribution is assumed.

The constant in (7) is uniform over all choices by the optimizer and by the product argument. The conclusion at $`2^J=O(P/\ell)`$ rules out even a slowly growing improvement by that test in this class. The bound on omissions alone would not imply (7). Changing the last NOTs can change the minimizing positives.

## Removing constant or unused signs

First consider the actual circuit in [spread.md](spread.md) without redesign. Take any nonempty set of NOTs and fix their outputs to constants, at every use. At the first such level $i$, numbered from one, a forced zero kills the whole path on a rank-zero coherent row. There are no final flags, so the selected lower guard fails. A forced one has a different witness. Put $`q=2^{k-i}`$, so $`1\le q\le B-1`$. Use a live negative of rank $`4q\le D-2`$. At level $i$ both children are active. The lower child and its successive rightmost descendants have all split thresholds met. Thus at least one final flag of index $`b'\lt q`$ is set, even after any later fixes. The selected upper test is the OR over flagged starts of $`[r\ge 4b'+4]`$ gated by the respective flags. It accepts this negative, since the lower guard also passes.

For the negative use the [crossing-edge construction](../../reports/2026-12-28-ordered-signs.md#a-limit-on-the-reviewed-construction) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce`. Toggle the address-one entry of a single crossing edge, with constant offsets along a path from the charged vertex to one endpoint. This fixes the two ends to opposite addresses. Pin any further crossing incidences to zero independently by deleting tuples. All group lists remain live subcubes, realizing each rank through $D-2$. For rank zero on the positive side simply retain the all-zero row. This proves that none of the original NOTs is dead or removable by such a joint fixing. It does not yet address a new continuation.

## Two facts about changing the supplies

Call an input faithful through level $d$ if its unique true path through $d$ is followed, with the left supplies on that path equal to the intended complements. Compare with the ideal $k$ digits of $q$, whether or not their NOTs are retained.

**A first fault determines all subsequent retained bits.** The first wrong supply must occur on an omitted level. For a true zero and a supplied zero no child survives, so later split bits are zero. For a true one and a supplied one both children survive. The lower child lies entirely to the left of the true bin. From then on its successive rightmost descendants ensure every common split is one, even if still more left flags are activated. No threshold on this lower subtree is padded beyond the last bin. Thus for inputs sharing a depth-$d$ ideal cell, meaning the first $d$ digits of $q$, each first fault up to $d$ gives at most $`2^a`$ full actual words, one per possible pattern of the extra NOT inputs. Earlier retained bits are already determined.

**A lower cell loses its path on agreement.** Let $`x\le y`$, with $y$ faithful through $d$ and $x$ in a strictly earlier ideal cell. Suppose all actual NOT inputs through those rounds agree, including intervening extras. Then $x$ loses all flags by level $d$. Indeed, up to the first different ideal bit the paths would coincide unless a fault occurs. With earlier NOT outputs fixed, a left substitute on $x$ cannot exceed the corresponding one on $y$. Therefore an earlier fault could only kill the path. Otherwise, at the first unequal bit the ideal digits are zero on $x$ and one on $y$. A retained bit would disagree. An omitted bit supplies zero on $y$, hence zero on $x$, killing the path. This uses only one parent at a time and monotonicity **after fixing earlier NOT outputs**. In particular two faithful comparable inputs in different cells cannot agree through these rounds.

## Hard tests inside prescribed rank intervals

Here are the details used to force many levels to stay. With the three stated premises, the [uniform host calculation, equations (2)–(4)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#simulate-each-source-under-every-adjusted-odd-charge) at `c060812c806717c8acbca153a2de1d39121b3dfc` supplies $`\Omega(P/\ell)`$ disjoint induced pieces with $`O(\ell)`$ vertices each. Take owner sets of order $`t=\lceil C_0\ell\rceil`$, with $C_0$ large enough that $`\lambda t/768-2\gt\log_2(2P^8+1)`$ using the fixed positive rounding constant $`\lambda`$ there. Internal two-address vertex search on each piece with any fixed odd charge needs more than $`2P^8+1`$ rectangle nodes. These induced pieces are preserved by the split tree choice and request matching as in the [shallow review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md#installing-independent-copies). No new host choice is made.

Use one independent permission per internal tuple at each vertex of a piece. Take the positive closure of coherent internal rows, including the top, and the negative closure of common internal table words for its odd charge. Any monotone separator of size at most $`P^8`$ would give at most $`2P^8+1`$ rectangle nodes by taking the one-versus-zero rectangles and their directed input differences, a contradiction. On a piece wire these permissions into the ports with all noninternal incidences zero and put zero in its other ports. An all-positive combination extends by zero exterior addresses. For a negative in one piece write each of its tables as offset plus slope times address. Use those slopes inside and zero slopes elsewhere. The desired local right sides after removing offsets are the corresponding ones on the piece and zero elsewhere, and sum to one. Their difference from the host charge has even total, so new offsets with this incidence vector exist by leaf elimination on a spanning tree. This gives common tables covering the whole image with no restriction on other pieces. The maps use wires and constants only and serve every completion. This allows heterogeneous hard blocks, as in the [concurrent product calculation](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a`, which also gives a total-block construction.

For a fixed number of these pieces, mark every group meeting them. The total crossing incidence count $U$ of marked groups is $`O(\ell)`$ because group size is bounded. Set all other vertices of marked groups to the all-zero tuple only. On unmarked groups start with unrestricted lists. Fix to zero all but $p$ of their crossing incidences, leaving internal bits free, in a common order so enlarging $p$ increases the word. This contributes exactly $p$ to rank, for every integer $`0\le p\le D-U`$. All these exterior choices contain the zero assignment and are covered by the exterior tables above. The total rank is in $`[p,p+U]`$ for every completion, regardless of overlaps among marked groups.

For any such hard product, consecutive selected full transcripts strictly decrease by the [comparison at the minimum](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-descending-sequence). Indeed the word is increasing on comparable inputs by the first different NOT input. If no positive decreases from the top, guessing that word and sweeping the cut producers backwards separates the block, OR at a guessed zero and AND at a guessed one. All negatives have at most the top word and ties use the actual answer. One binary guard replaces each NOT, within the original size even with shared producers. This contradiction gives strictness and also applies to any product used in (7).

## How many early omissions are possible?

Take $`N=2^{a+1}`$ batches of $`M=(a+2)2^a`$ fresh hard pieces each. The total number is fixed, so $`U\le C_a\ell`$ in the preceding construction for a fixed $`C_a\ge1`$. Define

```math
 d_0=k-\lceil\log_2(C_a\ell)\rceil .
```

Suppose there are $`a+1`$ omissions other than level one by $`d_0`$. End at the first depth $d$ with that property. At most $`a+2`$ levels have been omitted through $d$. Use the $N$ ideal cells at depth $d$ obtained by freely varying those $`a+1`$ omitted digits and setting every other digit in the cell label to zero. All are in the first half, so none is padded, as $`B\gt2^{k-1}`$. Each contains $`2^{k-d}`$ bins of four ranks. Use $p$ equal to the first rank of a cell. Then $`[p,p+U]`$ fits in that cell, since $`4\cdot2^{k-d}\gt U`$. This also gives $`p\le D-U`$.

Visit the cells in descending order, with one fresh batch per cell. Start all pieces at top. At a cell fix earlier pieces as saved, later batches at top, and set the padding as above. Run a minimizing sequence on the current batch. Its $`M+1`$ distinct words cannot all have a first fault through $d$, since there are at most $`(a+2)2^a`$ such words in this cell. Save a faithful positive from that sequence as the batch setting, including tops of any pieces not yet touched at that point. Move down to the next cell by decreasing the padding.

The $N$ saved host words are comparable in that order. All their retained digits through $d$ are identical by faithfulness and the choice of cells. Two of them agree even on all extra NOT inputs since $`N\gt2^a`$. This contradicts the loss-of-path fact. Hence at most $`a+1`$ omissions in total occur through $`d_0`$. The proof tests the actual computation on nested host words. It never assumes that fixing a guessed prefix preserves the promised answers.

## Why a changed suffix cannot spoil the bound

Work at the finer ideal depth

```math
 L=k-\lfloor\log_2(\ell/64)\rfloor,\qquad
 t=\#\{\text{omissions through }L\}\le a+1+L-d_0=O_a(1).
```

Here $`2^L=\Theta(P/\ell)`$. Each ideal cell contains at most $`4\cdot2^{k-L}+1`$ ranks even with the extended last bin. Fix any eligible product and selected sequence, now unrelated to the forcing batches. At any nonterminal position $y$ the [witness argument](spread.md#a-small-rank-loss-gives-a-cheap-monotone-separator) gives an alternative positive $`x\le y`$ in a strictly earlier ideal cell. At actual-size hardness use [the smaller loss](spread.md#hard-only-against-the-actual-gate-count) and except the at most $`P^{2/3}`$ steps touching more than $`P^{1/3}`$ ports. Indeed even the smaller loss exceeds $`\ell/4`$, more than the rank span of a cell. Set aside these exceptions and the final position.

Count the remaining positions in one ideal cell.

* There are at most $`t2^a`$ unfaithful positions, by the first-fault fact and strict descent.
* Group faithful positions by their entire pattern of extra NOT inputs. In the transcript after round $L$, split the retained bits into runs separated by extra gates. There are at most $`a+1`$ runs. Label each position by the first run containing a retained one, or by a special empty label if none.

There is at most **one** faithful position per pattern and label in the cell. Suppose $y$ comes before $z$ with both the same. The empty label gives equal transcripts, impossible. Otherwise their words agree to the start of that run, since their earlier retained suffix bits are zero. Let $T$ denote the full new transcript and take the alternative $x$ for $y$ above. The actual minimum at the next step is no larger than $T(x)$. Hence

```math
 T(z)\le T(x)\le T(y).
```

A binary prefix is an interval. Thus $x$ agrees to the start of that run as well, in particular through round $L$. By the loss-of-path fact all later retained bits of $x$ are zero. There is no extra gate within the indicated run, where $z$ has a one. This contradicts $`T(z)\le T(x)`$. The argument permits arbitrary behavior of the extra gates after the first discrepancy.

Consequently each ideal cell has at most $`(t+a+2)2^a`$ counted positions. This is a statement about minima of the modified circuit. We did not prescribe the winner of any tie.

## From ideal cells to the observed prefixes

Fix a prefix of $j$ actual NOT inputs. Let $h$ be the number of retained levels through $L$ seen in this prefix. Then

```math
 h\ge\min\{L-t,\max(0,j-a)\}.
```

If the first fault precedes the last of these $h$ retained levels, the remaining retained bits after that fault are constant. There are at most $`2\cdot2^a`$ full words extending the observed prefix in this case, allowing both constants and all extra patterns. Otherwise the $h$ observed retained digits agree with the ideal digits at their known positions. This allows at most $`2^{L-h}`$ ideal cells, even if the level positions have gaps. For $`h=0`$ use only this second count. With $E=0$ at cap hardness and $`E=P^{2/3}`$ at actual-size hardness, the prefix occupancy is at most

```math
 1+E+2^{a+1}+(t+a+2)2^a\,2^{L-h}
 \ \le\ E+O_a(1+2^{L-j}).
```

Multiply by nonnegative weights and sum over prefixes of lengths $`j\le J`$. The $`2^{-j}`$ term sums against the weights to $W$ and their total is at most $`2^J W`$. This proves (7) and the actual-size version.

## What survives optimization

A correct pruning can discard all late levels that it can replace within budget. It still needs the stated early levels up to the bounded exceptions. Even a new continuation choosing different winners cannot make (7) grow faster. No bound assumes that the old size was fully used. The monotone comparison costs at most the **new** size, and the hypothetical small witness circuits are alternatives for a single block, never components of the separator. In particular there is no additive charge for discarded computations or for each use of a shared signal.

The obstruction is to a uniform short-prefix inference, including after the specified minimization. It does not bound what an optimal unrestricted separator can do. A growing number of unrelated NOT inputs, a new splitting rule or a different computation altogether can fall outside the class. Even a proof restricted to proposed separators with growing savings need not confront the original circuit. No change in the unrestricted bounds on $`K_8(P)`$ follows.

**Overlap.** [PREFIX](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927`, [CERT](../l3-cert/rank.md) at `7f3837a1ab3a46fb3d156b90596c16c237e5c5c2` and [PRODUCT](../l3-product/product.md) at the revision above also obtained the rank-witness argument for the original selector. Count that mechanism once. The extension here is the forced retention of early levels and the control of changed minimizing choices under interleaved replacements. This is a hand deduction awaiting independent review. Priority is open.

## Checks and limits

[Bypass.lean](Bypass.lean) proves loss at a lower cell under the explicit wire consistency conditions, incompatibility with faithfulness, the resulting finite pattern count, and the interval contradiction given the zero-run inequality. The actual DAG interpretation, rank estimates, installation of nested products, run labels and asymptotic bound are hand arguments. Lean 4.19.0 with trust zero and warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound` across the four declarations.

[The replay](replay.py) tests the common split and active flags on 157,460 comparable bin pairs and replacement schedules through sixteen bins, including 58,353 cell comparisons forcing loss. It checks the interval argument on 100,086 same-label suffix pairs through length seven. For the complete graph on five vertices with singleton groups it tests all 26 nonempty sets of forced constants with their assigned values. This last graph is a small control for the flag and live-rank calculations. It is not an instance of the asymptotic packing assertion.

From the repository root run

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-spread
python3 -B "$ticket/replay.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/Bypass.lean"
)
```
