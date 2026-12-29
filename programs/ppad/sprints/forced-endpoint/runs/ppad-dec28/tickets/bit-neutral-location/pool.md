# A shared set of rows for every possible exit

The [earlier named construction](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#two-versions-of-the-exit) put a separate permutation experiment behind each possible outer exit. That used quadratic box side. We can put all those experiments on the **same** rows, using linear side. For any fixed transcript missing the outer exit record, we need an entire inner family disjoint from that transcript. We may choose its positions **after** fixing the transcript, but must then leave them fixed throughout the inner comparison. The allowed boards range over all placements from the start.

## Fixed positions and input records

Use [the signed promise](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/result.md#signed-promise) with $t=2$. Only the four boxes adjacent to the vertical seam need nonblank data. Write $X,Y$ for the lower left and lower right seam boxes and $A,B$ for the upper two. The named candidate is $X$. The exterior inlet enters $X$. The supplied face, when requested, is in $A$ with odd parity. There is no disclosure of occupation at $X$.

Use the [group graphs and terminals](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#grouped-incidences). At an incoming wall port a local terminal sends one arc into its box. At an outgoing port a local terminal receives one. In each box ordinary sinks have sign plus one and ordinary sources minus one. An unused terminal is isolated. For $`n\ge3`$ use indices $`0,\ldots,n-1`$. The following are individually addressable records, with $`\bot`$ denoting absence.

| Record | Contents |
|---|---|
| Outer row $i$ | The pair $`(F(i),L(i))`$ of outer destination and connector |
| Outer inverse $j$ | $P(j)$, the row reaching ordinary column $j$, for $`j\ne0`$ |
| Inner forward $j$ | $G(j)$, an ordinary column, $`\bot`$ or return |
| Inner inverse $j$ | $H(j)$, the row reaching column $j$ or $`\bot`$ |
| Reverse connector $j$ | $R(j)$, an outer row or $`\bot`$ |
| Switch $k$ | One bit |
| Supply $k$ | Absent, eastbound or westbound |

The inverse maps specify preimages for ordinary destinations only. The three types $G,H,R$ are **separate** records. Give the outer forward and connector values together even if a query asks only for the connector. This will charge any inspection of a possible entrance in $Y$ to the corresponding outer row. No separate location, active subset or presence flag occurs in the header.

### Lower baseline

In $X$ take rows $a_i$ and columns $b_j$ with $`j\ne0`$. Always send the inlet to $a_0$ and $b_j$ to $a_j$. Start with a permutation from the $n$ rows onto the positive columns and a single missing symbol $`\bot`$. An ordinary $F(i)=j$ gives $`a_i\to b_j`$. Delete any subset of ordinary images by setting their forward and inverse entries to $`\bot`$. All $L(i)$ are absent. With $h$ deletions this gives $h+1$ sinks and $h$ sources in $X$, leaving charge one and no seam ports.

In $Y$ take one pair $c_j,d_j$ of ordinary vertices for every index. Initially $G(j)=H(j)=j$ and $`R(j)=\bot`$, giving a disjoint two-cycle at each index. They contribute no endpoints. All switch bits are zero.

One **outer switch** may be activated at position $k$ on any such baseline. Add two eastbound seam ports at slots $2n+2k$ and $2n+2k+1$, with private ordinary sources in $X$ and sinks in $Y$. Only the one switch record changes in the lower input.

### Outer exit and inner experiment

From an undeleted outer permutation let $i$ be the unique missing row. Replace the record there by $`(\mathrm{exit},s)`$. Cross east at seam slot $i$ from $a_i$ to $c_s$ using the corresponding two terminals. No outer inverse entry changes. Keep the switches off.

Choose any set $D$ of at least two of the $n$ inner indices and any $`s\in D`$. Use $R(s)=i$ and no other reverse connector. Keep $`d_j\to c_j`$ except at $s$, where the entrance takes its place. Within $D$ use any permutation from the rows $D$ onto

```math
(D\setminus\{s\})\cup\{\bot\}.
```

Set $G$ to that map and $H$ to its ordinary inverse, with $`H(s)=\bot`$. Send $c_j$ to $d_{G(j)}$ on an ordinary image. Outside $D$ keep the initial cycles. Vertex $d_s$ is isolated. The inner comparison uses three cases.

1. On a control, stop at the missing row. Then $Y$ has one sink.
2. On a deletion, remove an ordinary image and its inverse. This adds one sink and one source in $Y$. More deletions are also legal.
3. On an undeleted control, instead replace the missing image at row $j$ by **return**. Send $c_j$ west at slot $n+j$ into a private sink in $X$. No ordinary inverse changes. Thus this last modification changes just $G(j)$.

Crucially, a question about the inner start vertex uses $R(j)$ at the specified vertex. There is no special always-used index for the start. A question about a return slot uses $G(j)$ there, independent of the incoming row $i$.

| Lower case | Port counts in $X,Y$ | Charges in $X,Y$ | Mixed box | Bit |
|---|---|---|---|---|
| Baseline with any deletions | $1,0$ | $1,0$ | None | Zero |
| Outer switch | $3,2$ | $-1,2$ | $X$ | One |
| Outer exit and inner control or deletion | $2,1$ | $0,1$ | None | One |
| Outer exit and inner return | $3,2$ | $1,0$ | $X$ | Zero |

Every zero-charge group has **no** ordinary endpoint. In the third row $X$ merely carries the exterior unit onward and is neutral. In the fourth row $Y$ is neutral. These facts hold for permutations with cycles as well. The only mixed group possible on the whole board is the same named $X$, and it can have either sign.

### Top supply and geometry

When supplying a face, put one or three independent active slots between $A$ and $B$, all pointing toward the half of the lower bit. Use private terminal ends as for the outer switch. Put the detached diagonal pair in $A$ and supply its lower triangle with odd parity. These are promises on separate input records. The label rule does not compute the lower decision. Both top groups are pure, signs agree within each half and the threshold is unchanged. The detached pair lies in an occupied box. Without a supplied face omit this whole insertion.

Use the [published router](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#from-graphs-to-labels) with at least $5n$ ordinary indices and $4n$ slots per side, each rounded up to the next power of two. In each bottom group use two blocks of $n$ indices for the rows and columns, a third for possible return sinks and the last two for switch ends. The top needs just one block in each group. Unused vertices are isolated. The router puts each nonloop arc in one tile row, assigns columns by vertex, extends active terminals to their walls, and uses special tiles at the fixed inlet and its neighbor. Its crossing rule may change path partners. All wall incidences survive, every ordinary endpoint has one full face of its sign, and neutral boxes stay empty. The top pair adds zero charge. Thus the [fixed exterior and triangle promises](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/result.md#signed-promise) hold, with actual box side $`S=\Theta(n)`$. The same construction permits the [fixed southwest colour](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md#literal-colours-and-scale) independent of the answer.

The two proposals at any local vertex need at most two table reads. For instance $c_j$ uses $G(j),R(j)$ and $d_j$ uses $H(j),R(j)$. The end in $Y$ of a possible exit uses the outer pair at its slot. Each tile reads a constant number of local vertices and port slots by the router's row and column formulas. A label therefore costs a bounded number of table probes, independent of the numbers of exits and possible inner placements. The geometry and public data depend only on size and on whether the supply is used.

## What survives an arbitrary transcript

On the baseline, let $T$ denote **all** observed records of a computation, including setup if any. Suppose the missing outer row $i$ was not read. Exclude from the inner indices every $j$ at which any of $G,H,R$ was read. At most $`\lvert T\rvert`$ indices are excluded. Choose a fixed $D$ from the remaining indices and fix $`s\in D`$. In every outer-exit extension above the only lower records that can differ are

```math
(F(i),L(i)),\qquad G(j),H(j),R(j)\quad(j\in D).
```

The two outer values are a single record. None was observed. All upper records may be held fixed for this comparison, in particular on the auxiliary empty top used in [the one-or-three replay](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#removing-the-top-slots-for-the-argument). Induction on the reads preserves the full adaptive run throughout the entire inner family. We use this for **one chosen answer at a time**. The choice of $D,s$ need not work simultaneously for different answers. Their dependence never appears in the label rule. This is why the same space serves every outer exit.

## Checks

Run `python3 -B pool.py` here. [The audit](pool.py) implements local lookups and checks reciprocity, endpoint populations, port caps, charges and both signs. At $n=3$ it uses every permutation and deletion pattern, every exit, every legal pool of size at least two, every start and both kinds of top counts. Deletions reached from multiple permutations are counted with multiplicity. It checks $3408$ boards and $449856$ local proposal pairs, including $2304$ neutral candidates, $720$ returns and $288$ outer switches. On $756$ inner extensions before supplying the top it checks that the changed records are contained in the claimed set.

It also expands four small full layouts, one per lower case at $n=2$ with a single supplied slot. The [earlier tile audit](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/router.py) checks all $1048576$ tiles across $16$ active seam boxes, including $58$ crossings, $28$ full faces and both kinds of neutral transport. It compares local rules against expanded paths and checks walls and actual face signs by caching the distinct fills. Outer padding boxes are constant. The general simulation and the quantifier order of the replay are hand arguments.
