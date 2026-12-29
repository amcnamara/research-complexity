# Four chosen digits under the unique promise

Use the [one-based ordered print](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/lists.md#common-data-pins) for the [endpoint bit](../../../../../../CONTROL.md). For two maps $S,P$ on $m$ bits, each output record uses two arity bits, two ordered names of length $`\ell=\lceil\log_2(m+1)\rceil`$ and four table entries, with zero padding. Put

```math
N=2m(6+2\ell),\qquad r=\ell-2\lceil\log_2\ell\rceil,\qquad D=2^r,\qquad M=4r(m-80-11D).
```

Keep the first 80 coordinates and eleven blocks starting at $`D,2D,\ldots,11D`$, each of length $D$, in reserve. All large widths fit. Use both slots of both maps at all remaining rows. Their low $r$ name digits are $`M=N-o(N)`$ independent data pins. Every other printed bit is a control. In particular a control setting fixes the high name bits. We keep the earlier [projections and joint triples](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.md) and [products on any collection of at most one block's worth of fields](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/products.md#two-steps-and-a-bank-of-guards). The latter answer one exactly when **all digits of every selected field are one**.

For every set $I$ of one to four distinct data pins and **every** word $`a\in\{0,1\}^I`$ add one control setting with required answer

```math
Q_{I,a}(x)=[x_I=a].
```

One circuit must work for all these settings. It may inspect every control, including the signs. On each setting the answer holds on the entire data cube. There is no promise that the sixteen answers on four digits are needed simultaneously at the output. These settings are special cases of the longer list mechanism. Their use here is to require a single implementation on their union with the large products.

## Printed rows and all mutual edges

Use $`d=|I|`$ tests in any order, each checking its digit against the prescribed sign. Set $`L=d+1`$. Use the [clock and time controls](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/lists.md#clock-and-colours) with first coordinate one exactly at time $L$. In an edge from tail to primed head, $`t'_1=1`$, $`t'_2=t_1`$, $`t'_i=t_{i-1}\land t_{i-2}`$ for $`3\le i\le L`$, and $`t_i=t'_{i+1}`$. High missing inputs are zero. Consequently the only possible clocks advance from $k$ to $`k+1`$ initial ones for $`0\le k\lt L`$. One may implement the colour here with $`c'=t_{L-1}`$, $`c=0`$, or retain all the subset controls of the earlier implementation, as the replay does.

Each distinct tested field, specified by map, row and slot, gets its own interior block in field order. Use blocks zero and ten for the unused first and second slots. All data records have arity two and OR their named coordinates. Ordering of the blocks keeps the two names strictly increasing for every free choice. At each offset of a tested block take the earliest test $j$ of that field that would fail on the offset. If none fails, set both rules to zero. Otherwise the pair for coordinate $w$ is given by the [two directions of the earlier construction](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.md#two-directions-of-the-same-guard), with $`t_0=1`$.

```math
\begin{aligned}
P\text{ field}\quad &w'=t_j,& w&=t'_{j+2},\\[0pt]
S\text{ field}\quad &w'=t_{j-1},& w&=t'_{j+1}.
\end{aligned}
```

At step $k$ each read thus supplies $`[k\ge j]`$ when there is a failure. Indeed $P$ reads at the head, $S$ at the tail. For each tested map and row with data coordinate $v$ allocate a separate guard $g$.

```math
\begin{aligned}
P\text{ row}\quad &g'=v\land\neg g,& g&=g',\\[0pt]
S\text{ row}\quad &g'=g,& g&=v'\land\neg g'.
\end{aligned}
```

All other unused rules are zero. Each guard has only the zero solution at a passing proposal and no solution at a failing one. Thus every data bit at either end of an edge is zero. The clock and time controls fix both ends on their coordinates, followed by the block profiles, the data and the guards. These profiles agree on successive steps. This exhausts mutual edges since all the equations $`S(v_{\rm tail})=v_{\rm head}`$ and $`P(v_{\rm head})=v_{\rm tail}`$ were imposed. Exactly the steps with the first $k$ tests passing exist. All rules use at most two arguments and can be sorted with their tables.

At zero every predecessor output vanishes. The first step exists from zero with a nonzero head, so $`P(0)=P(S(0))=0\ne S(0)`$. There is just the one path, ending at the first failure or at time $L$, and isolated vertices. The only nonzero endpoint has the required colour. No use is made of answers on mixed or invalid inputs. As an optional strengthening in **one field**, replace the exceptional passing offset in the earlier product by the set of all offsets satisfying an arbitrary predicate of four digits. Both rules there are zero, with the same failing rules elsewhere. The identical two-step guard argument gives that predicate. The multi-field proof below needs only the singleton targets and the old all-ones products.

## Two different meanings of four

Any two distinct assignments on four positions, including complements differing at all four, are separated by choosing the first as target. For the [old line summaries](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/products.md#one-physical-circuit-defeats-that-conversion) the ambiguous pairs even differ at only **two** positions. Take failure bits $`a,b`$ in one XOR column and $`c,d`$ in the respective OR rows, in two more columns. With the latter both one, the two ORs are constant and only the parity of the first pair survives. Thus $`0011`$ and $`1111`$ collide, as do $`0111`$ and $`1011`$. Choose a target on the original digits by complementing the first failure vector. All four positions are essential under that one control. The earlier fixed row and column readout cannot answer it from those lines. This by itself imposes no layout on any other circuit.

[controls.py](controls.py) replays the two pairs and all sixteen targets against all sixteen assignments in five arrangements, using the pinned encoder and checking the printed equations. At scaled width 104 there are 256 prints using both slots on both maps. At width 271 there are 1,024, including four digits in one field on either map, both maps at one row, and separated rows. The five path lengths occur 640, 320, 160, 80 and 80 times in total. Other low digits are sampled in the larger examples. The all-width conclusion follows from the equations.
