# The matching construction at locality two

Under the [same conventions and claim](balance.md), the output locality can be **two**, with the same directional counts, matching, endpoint bijection and one occurrence of every variable printed input bit. A second layout reduces the width to $`O_K(m)`$ even for variable wiring, still with one occurrence per table bit. Only the old names then require more than one occurrence. Both statements concern explicit **printed** maps.

## The interface

Use the diagram in [balance.md](balance.md), removing its parameter word, dummies and guard triples from the vertex. Call the remaining data $X$, with colour $`c(X)`$ and origin $`O=0`$. The fixed external parameters $t$ are available to a circuit. Define inverse partial moves $`f,g`$ by the arrows including the four-cycles. Their enable bits $`D^+,D^-`$ are

- $`1,0`$ at $O$,
- $`o,i\lor z`$ at a hub,
- $`1,1`$ elsewhere on legal data.

Disable both ports of an isolated hub. Set any disabled proposal to $O$. Thus $`c(O)=c(f(O))=c(g(O))=0`$. No move enters $O$. Use the full list of separate failure bits of the legal-data tests, with the parameter used externally in gates. On legal inputs every enabled move reaches a legal input with its reverse enabled. This follows from the common full trace at the switch, the cycle condition and the source hypotheses.

Use a bounded-depth fan-in-two circuit with primary inputs $X$, outputs $`f,g,D^+,D^-`$, the failure bits, $`p=[\text{phase}\ne O]`$ and

```math
\Delta^+=c(X)\oplus c(f(X)),\qquad
\Delta^-=c(X)\oplus c(g(X)).
```

Here $p$ tests the phase, so on legal inputs it distinguishes $O$ from all others. Use $`p\land t_i`$ everywhere a parameter is needed. This changes no test or move at the origin, since it has no trace to evaluate and only launches an empty prefix. Each output is a bounded-input rule from the direct construction, plus bounded compositions. There is **no circuit for the conjunction of all tests**. The potentially deep evaluation of the old maps is in the prefix diagram.

Let the trace $`W(X)`$ contain all circuit wires, each shifted by its value at $O$. All these values are independent of $t$. The primary layer is unshifted. Replace the table of each gate $u$ by

```math
(a,b)\longmapsto u(a\oplus k_1,b\oplus k_2)\oplus k_3
```

using the two input offsets and the output offset. The external gate $`p\land t_i`$ reads the global bit directly. Every shifted gate sends zero data to zero, even for arbitrary stored parameters in that external gate. Of the two enables, only $`D^+`$ is shifted by one. The failures, $p$ and the two colour changes have zero offset. Decode offsets within the reading table. Write $`W_j`$ for the wires through level $j$, using $`-1`$ for empty, zero for primary, and $D$ for full. The layout and depth bound are fixed by the input shape.

## Locations and updates

Use an activity bit $`a_s`$ at each of $`B=2D+6`$ locations. At most one may be active. Inactive locations have zero local data. Use a global first bit $q$, the parameter word, and two dummy bits reset by both maps. The intended active locations have these registers.

| Location | Left | Right | Extra |
|---|---|---|---|
| $U$ | | | |
| $`C(X)`$ | $`W(X)`$ | | $`e=[X=O]`$ |
| $`L_j(X)`$ | $`W(X)`$ | $`W_j(f(X))`$ | $`n=\neg c(X)`$ |
| $`M_j(Y)`$ | $`W_j(g(Y))`$ | $`W(Y)`$ | $`n=\neg c(Y)`$ |

For every enabled $`X\to Y`$ use

```math
C(X)\to L_{-1}(X)\to\cdots\to L_D(X)\to M_D(Y)\to\cdots\to M_{-1}(Y)\to C(Y).
```

Also use $`U\to C(O)`$. All data at $U$ are zero except its activity. Denote the two printed proposals by $`S',P'`$. Use the following simultaneous updates even on malformed inputs.

1. Copy activity along the displayed list forward or backward, with these exceptions. In the formulas, flags with argument $C$ refer to decoded wires at $C$.

```math
\begin{aligned}
 S'a_U&=0 & P'a_U&=a_U\lor e,\\[0pt]
 S'a_C&=a_U\lor a_{M_{-1}} & P'a_C&=a_{L_{-1}},\\[0pt]
 S'e&=a_U & P'e&=a_{L_{-1}}\land\neg p(L_{-1}),\\[0pt]
 S'a_{L_{-1}}&=a_C\land D^+(C) &
 P'a_{M_{-1}}&=a_C\land D^-(C).
\end{aligned}
```

Load each parameter by one row $00$ of the dummy pair in $`S'`$, with other rows zero. For a stored parameter $`t_i^*`$ set $`P't_i^*=t_i^*\land\neg e`$.

2. For each destination register use the corresponding register at the adjacent sending location on the displayed list. Align $C$ with the sole full side at its neighbour. In particular the forward writer of the register at $C$ always reads $`M_{-1}`$, even on arrival from $U$. Recompute **each nonprimary wire** using its shifted gate on the sending register and, where specified, the global parameter. All parents exist because cutoffs differ by at most one. Copy primary bits across an adjacency with $C$. Between interior locations copy the sending full side's primary bits. Whenever the other side has destination primaries, write them as sender activity AND decoded output bit of $f$ from a left full sender or $g$ from a right full sender. At the middle this copies left and generates right going forward, and copies right and generates left going backward.

3. Set the global colour by

```math
 S'q=q\oplus\Delta^+(L_D),\qquad P'q=q\oplus\Delta^-(M_D).
```

To write $n$ for an interior destination take sender activity AND the complement of the sending primary colour on the **destination's full side**, aligned as above. That register exists even across the middle. In the backward update from $C$ to $`M_{-1}`$ use $`D^-(C)\land\neg c_C`$ instead. The exception makes this output zero at $`C(O)`$ and when $C$ is inactive.

4. For each forbidden event below add the private three coordinates from [the direct proof](balance.md), with first output equal to that event. Each event uses at most two inputs.

- Two active locations, or a nonzero local bit at an inactive location, including $e$ and each $n$.
- $`a_U\land q`$, or any failure wire on a designated full register ($C$, left at $L$, right at $M$).
- An active $L$ with its full $`D^+`$ false, or an active $M$ with its full $`D^-`$ false.
- At each interior location with full primary colour $c$, forbid $`c\land\neg q`$ and $`n\land q`$.

Finally conjugate both maps by flipping $`a_U`$ so that the source is zero. This changes no parameter row. Each table still has at most two inputs. Use fixed dummy arguments to obtain exactly two distinct names, folding a repeated fixed name into one input.

## Why every incidence is forced

Work before the final flip. Both ends of any mutual edge obey all tests by the triple calculation. Dummies vanish and parameters at the head equal $t$. A head marker sets the tail parameters to zero and forces $U$ there. Otherwise the two words have the same parameters. Activity equations allow only the listed adjacencies or two empty locations. Indeed the only way to reach $C$ is from $U$ or $`M_{-1}`$, and no enabled activity can be recovered by a reverse proposal from an empty word. In the empty case all local data vanish. There are two loops distinguished by $q$.

At $U$ the backward map fixes the word, and its forward image is exactly $`C(O)`$ with marker one. This uses the zero-preserving gates, the exceptional $n$ rule for the return, and the unshifted backward flag at $O$. No other edge uses $U$. For an ordinary adjacency the two full-side primary inputs agree across it, on both sides at the middle. Given equal primaries, induction on level forces every wire of that pair of registers at both words. Each wire above level zero is calculated from the other word's lower levels. At the middle the regenerated primaries now imply $`Y=f(X)`$ and $`X=g(Y)`$. On an adjacency within one list the second side, wherever present, has primaries forced by the full side at its neighbour. The same induction forces the shorter registers too. This argument also covers the first appearance of a primary layer against an empty register.

Thus all designated full inputs are legal and have the required enabled directions. The marker at $C$ is forced by the reverse update from $`L_{-1}`$ on departure and by the forward update on arrival. An arrival from $`M_{-1}`$ has $`D^-`$ enabled and cannot be $O$. At each active interior location $n$ is now exactly the complement of the designated full colour, including the exceptional backward write from $C$ where $`D^-`$ must be true. The two colour tests therefore force $q$ to that colour. The only ordinary change in $q$ is at the middle, where the two changes agree. Every incidence at $C$ inherits its proper colour. In particular the two possible incidences of a principal vertex use the same word.

Conversely, every displayed adjacency with the intended data satisfies both proposals, including all inactive coordinates. Zero registers remain zero under shifted gates, and a disabled port cannot create another mutual edge by emitting unused data. Thus $U$ is the distinguished source, $`C(O)`$ is internal, and all other endpoints are precisely the $`C(H(x))`$ for old nonzero endpoints $x$, with unchanged orientation. Reading the old input positions there projects each answer back to $x$ and sends the zero source to zero. Each crossing in the direct diagram becomes just one crossing on private vertices. The initial edge adds none. This proves (1) of [balance.md](balance.md) again, at locality two.

## Wiring costs

With $r$ wires including primaries there are $`O(B^2+Br+|t|)`$ coordinates, including the guards. At width $n$ a zero-based two-name layout takes $`2n(2\lceil\log_2 n\rceil+4)`$ bits plus a header. Generating all records, including all offsets, is polynomial time. In the universal layout $`r=O_K(m^2)`$ and only the distinct load rows depend on the input. In particular the two-input format works with literal positive projections of even the input **name** bits.

For the smaller layout assume padded records with $K$ argument positions per coordinate, each holding a zero-based name of $`k=\lceil\log_2(m+1)\rceil`$ bits, including canonical padding. Put all variable positions except the names in the global word. Use a fixed circuit template for the trace $A$ with three argument arrays $`x,S(x),P(x)`$. At each array evaluate both old maps, ignoring unused results. Give every argument occurrence its own copy gate reading the selected array bit. Decode variable arity and select rows from the buffered arguments by fixed bounded circuits using the parameters. This makes $`w=O_K(m)`$.

In the bounded-depth circuit on $X$, introduce a separate copy of the corresponding primary bit for each variable read, shared by every test and update needing that read. There are at most six such gates per old argument position, one for each array in each of the two primary trace fields. Here a read is of the old **stored** parent, even when checking the correctness of a copy gate. The copy is zero at $O$ regardless of the name. All offsets, other connections, depths and table contents outside the parameter rows are consequently fixed. Never merge two variable reads because their names happen to agree.

In each register with primaries give every addressable array its own aligned block of $`2^k`$ coordinates. Fix unused coordinates to zero by both maps. Put $q$, $`a_U`$ and dummy names outside the blocks. A read now has a constant high part and the original $k$ name bits as its low part. Its second name is a fixed dummy and its table is fixed. There are at most $2B$ registers and two proposals. Thus a printed name bit appears at most $24B$ times. Each table or arity bit still appears once. This gives $`n=O_K(m)`$ and $`O_K(m\log(m+1))`$ printed bits. Unbounded use of a vertex coordinate is allowed in both layouts.

This accounting is pointwise, including mixed inputs. Replacing each query of a target description bit by its constant or original position costs at most one original bit query. Substitution in a free-fan-out circuit adds no gates with constants allowed. For random coins the substitution holds for each fixed choice. This transfers a separator on the image back to the original promise under the indicated size change. It gives no cost lower bound for such a separator.

## Checks

[slots.py](slots.py) prints and parses every two-name record of four small interfaces with a one-bit parameter. It compares mutual edges with the intended lists, using the proven guard and activity restrictions, enumerating the free primaries and markers, forcing gate values in level order, then testing both complete proposals. This is an implementation check conditional on those reductions of the enumeration. It does not enumerate all words or implement the old-map compiler. The first pair changes from a blue terminal to red. Each invalid label advertises both ports of a loop.

| Primary width | Parameter | Printed vertex bits | Depth | Primary and marker assignments | Mutual edges | Crossings |
|---|---|---|---|---|---|---|
| 2 | 0 | 4185 | 4 | 2505 | 16 | 0 |
| 2 | 1 | 4185 | 4 | 2505 | 29 | 1 |
| 3 | 0 | 16271 | 6 | 54545 | 105 | 2 |
| 3 | 1 | 16271 | 6 | 54545 | 71 | 2 |

[Slots.lean](Slots.lean) proves the two-end guard, memory, colour and reset identities without axioms. It proves simultaneous trace determination given common primaries, common parameters and the gate recurrences, using `propext` and `Quot.sound`. Activity, wiring, template construction and assembly are by hand. Replay with Lean 4.19.0.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding
python3 -B "$dir/slots.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Slots.lean")
```

The slot method builds on [the two-input agreement construction](../bit-agreement/two.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185` and [the printed wiring calculation](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`. The relevant extra conditions here are that every colour change occur alone at the middle, that inactive words and the source return have no stray colour data, and that input parameters never control the offset tables. These claims have no independent review credit.
