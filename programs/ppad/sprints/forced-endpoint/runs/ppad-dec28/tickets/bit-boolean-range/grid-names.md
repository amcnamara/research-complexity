# Quadratically many fixed endpoint names at linear width

**Lemma.** For every $`r\ge2`$ there is a common vertex width $`m_r\le C r`$ at locality two, with an absolute constant $C$, and three disjoint pools of fixed nonzero words. There are $`r^2-1`$ blue source names, $`r^2`$ blue sink names and $`r^2`$ red sink names. For every $`1\le k\le r`$, prescribe any $`k-1`$ of the source names and any $k$ of the sink names. They are exactly the other endpoints of a source-valid description of this width, with the specified orientations. Even the pairing between the $k$ sources (including the distinguished source) and the $k$ sinks can be prescribed.

Only the **lists** are sparse. The available names have a row and a column each ranging over $r$ choices. Missing ports are tested by a list of forbidden pairs of bits. A trace computing the partner is built away from the endpoint names and discarded before the next one. Keeping that trace in the endpoint would invalidate the lemma.

This construction uses the two-input slots and three-bit checks of [bit-agreement, two inputs](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) and [shared registers](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md). We specify the variant below because those results allow the final word to contain instance-dependent gate values.

## 1. A permutation on a grid

Use $`3r`$ rows and $r$ columns. Rows in the first group of $r$ are source candidates, the second group blue sink candidates and the third group red sink candidates. Reserve the first cell of the first group as the root $o$. Use a one-hot row, a one-hot column, the prefix ORs of each vector and a colour bit. These fields have $`O(r)`$ bits. Exactly one bit set in each vector can be checked by a list of constant-size tests. Start each prefix with zero, require the OR recurrence, forbid a new one after the first one, and require the final prefix to be one. Require the colour by one implication per row. Denote the fixed code by $x$ and identify it with the cell.

Let $A$ and $B$ be the two selected sets of cells, including $`o\in A`$. Use the involution $`\pi`$ which swaps each paired source and sink and fixes every other cell. It has a fan-in-two circuit with $`O(r)`$ gates and wires on the codes.

* Pad the list to $r$ pairs by repeating the first pair. For both directions of every pair test the input row and column by one AND.
* OR the hits to obtain a flag. For each destination row and each destination column OR the hits with that destination. The total number of leaves in these grouped ORs is $`4r`$. Use constant zero for empty groups.
* On no hit keep the input row and column. Otherwise take the indicated outputs. Recompute the two prefix lists and the colour. The entries of a repeated pair give the same output, so repetitions have no effect.

There is no dense table of $`r^2`$ addresses. In particular a separate comparison of every address bit with every listed word would give the wrong cost here. Take a fixed capacity of $D=O(r)$ gates, filling unused places with zero. Count each copy or output pin in the capacity. One gate per successive stage of a topological ordering suffices. Write $`C_j(x)`$ for the code and first $j$ gate values, with unused positions zero, and $`C(x)=C_D(x)`$.

## 2. A graph with clean hubs and local validity tests

Use disjoint fields for a hub code, two circuit registers, a unary prefix clock and one of five tags. Here is the full list of valid words. A clock $j$ has ones exactly in positions one through $j$. A dash is an all-zero field. The hub clock is zero.

| Word | Hub field | Left | Right | Requirement |
|---|---|---|---|---|
| $`H(x)`$ | $x$ | – | – | any cell |
| $`L_j(x)`$ | – | $`C_j(x)`$ | – | $`x\notin B`$ |
| $`M_j(x,y)`$ | – | $`C(x)`$ | $`C_j(y)`$ | $`x\notin B,\ y=\pi(x)`$ |
| $`N_j(x,y)`$ | – | $`C_j(x)`$ | $`C(y)`$ | $`y\notin A,\ x=\pi(y)`$ |
| $`R_j(y)`$ | – | – | $`C_j(y)`$ | $`y\notin A`$ |

For each $`x\notin B`$, with $`y=\pi(x)`$, the path is

```math
\begin{aligned}
H(x)&\to L_0(x)\to\cdots\to L_D(x)\\[0pt]
&\to M_0(x,y)\to\cdots\to M_D(x,y)\\[0pt]
&\to N_D(x,y)\to\cdots\to N_0(x,y)\\[0pt]
&\to R_D(y)\to\cdots\to R_0(y)\to H(y).
\end{aligned}
```

Indeed $`\pi`$ maps the complement of $B$ bijectively to the complement of $A$. The interiors are disjoint. Selected source hubs have just an outgoing path, selected sink hubs just an incoming path, and every unselected hub lies on a cycle.

The graph uses $`O(r)`$ bits. It has a list of $`O(r)`$ constant-size validity tests. Use the tag and clock checks, fixed code checks, zero checks, and one local consistency check per gate in each full or partial trace. A partial gate is checked when present and required to be zero otherwise. For the two middle tags compare the opposite input positions with the full side's output pins. For each exclusion from $A$ or $B$ use the corresponding individual forbidden row-column pairs on the indicated register. These checks apply to interior words only.

Let $f,g$ be the forward and backward steps on this diagram. At a hub **always propose** $`L_0(x)`$ and $`R_0(x)`$, respectively, even where the port is absent. Otherwise follow the arrows in the appropriate direction. A change of clock is a shift with constant end bit. Each retained input is copied, each new input is taken from the corresponding opposite output pin or the hub, and each retained or new gate can be regenerated from its two old parents. When growing from $j$ to $`j+1`$, both parents of the next gate already exist. Blank positions are cleared. Each output bit uses only a fixed number of tag, clock, input and gate bits. The two end bits of the clock distinguish zero and $D$ where needed. Thus $f,g$, the separate tests and a bit $Z$ for the root hub (tag and two address bits) together have a **constant depth** fan-in-two circuit of size $`O(r)`$. The clock has length $D$, but a step of this circuit has bounded depth.

We require one important layout convention. All hub-only checks, hub steps and $Z$ have a fixed layout and fixed input names. In particular the hub steps copy the code to the relevant input bank with no gates yet present. For other tag cases use separate constant-size subcircuits reading only the non-hub fields, including the tags and clock. Mask their step contributions by the corresponding tag before merging by a fixed OR. Read the hub field for a blank-field check separately with fixed wiring. Exclusion tests inside the diagram read the register fields alone, with their tag condition. **No selection-dependent gate reads the hub code.** At any hub, every wire of the other-tag computations is constant across hub codes, though its constant may depend on the instance. The masked outputs of those computations are zero. Slots for the separate subcircuits, tests and their fixed-depth layers can all be padded to the same size for a given $r$.

## 3. Two-input implementation, including the ends

Write $u$ for a word of this last diagram, translating its input bits by XOR with $`H(o)`$ so the root word is zero. Translate the step outputs as well. Let $`W(u)`$ be the trace of the constant-depth circuit just described, including the inputs. Use the shifted trace

```math
J(u)=W(u)\mathbin{\oplus} W(0).
```

Each gate table is correspondingly shifted on its inputs and output and takes zero to zero. Actual output values are obtained by undoing their fixed output shifts. Write $`J_j`$ for layers zero through $j$, with $`J_{-1}`$ empty, and $l$ for the constant last layer. Because of the layout convention, **all bits of $`J(H(x))`$ in translated notation are independent of the chosen lists and pairing**. Constant-across-hub values cancel and every remaining gate is fixed. This includes the cases of an unselected cell, a selected cell and the root.

Use one activity bit and separate data positions per block. The intended active blocks are

* $U$ with no data,
* $`V(u)`$ with full $`J(u)`$ and a marker $`z=Z(u)`$,
* $`T_j(u)`$ with full $`J(u)`$ on the left and $`J_j(f(u))`$ on the right,
* $`E_j(v)`$ with $`J_j(g(v))`$ on the left and full $`J(v)`$ on the right.

Here $`-1\le j\le l`$. All inactive fields are zero. Use the transitions

```math
U\to V(0),\qquad
V(u)\to T_{-1}(u)\to\cdots\to T_l(u)
\to E_l(v)\to\cdots\to E_{-1}(v)\to V(v)
```

on every live diagram edge $`u\to v`$. We give simultaneous proposals on all words, denoted $`S_*,P_*`$ before the final source translation.

**Activity.** Copy along the latter chain forward for $`S_*`$ and backward for $`P_*`$. With $`a_Q`$ the old activity of block $Q$, use these overrides and marker rules. The bit $`J_Z^T`$ is the shifted $Z$ output in $`T_{-1}`$, equal to the complement of the actual value on valid data.

```math
\begin{aligned}
S_*:\quad &a'_U=0,\quad a'_V=a_U\lor a_{E_{-1}},\quad z'=a_U,\quad a'_{T_{-1}}=a_V,\\[0pt]
P_*:\quad &a'_U=a_U\lor z,\quad a'_V=a_{T_{-1}},\quad
z'=a_{T_{-1}}\land\neg J_Z^T,\quad a'_{E_{-1}}=a_V\land\neg z .
\end{aligned}
```

**Data.** Each step below is used in both directions. The destination gate bits in corresponding registers are shifted gates applied to their two old parents. For input bits use the following rules.

* At either connection with $V$, copy the full register inputs, identifying it with the left register next to $T$ and the right register next to $E$. In $`S_*`$ the only writer to $V$ data is $`E_{-1}`$. Thus the launch from $U$ produces zero trace.
* Between $T$ blocks copy left inputs and regenerate any right inputs from the old full left trace's $f$ outputs. Between $E$ blocks copy right inputs and regenerate any left inputs from the old full right trace's $g$ outputs.
* At the crossing $`T_l\to E_l`$ copy the left inputs and regenerate right inputs by $f$. In reverse copy the right inputs and regenerate left inputs by $g$.

Regeneration uses the old activity AND the unshifted output wire. This is one two-input table. Gates in a prefix have their parents in the old prefix even when the destination gains one layer. Every assignment uses old bits only.

**Guards.** Give each following event its own triple of guard bits. Both maps replace the triple $`(a,b,c)`$ by $`(e,a\land\neg c,b)`$, where $e$ is the event evaluated on the old data.

1. Two block activities are one (one event per pair), or an inactive block has a nonzero data bit (including the marker).
2. An active full trace reports any failed validity test of the diagram (one event per test and block).
3. In each $T$ block forbid the full input being a hub with the address pair of a selected sink, using one event per listed sink. In each $E$ block forbid the corresponding pairs of selected sources, **including the root**.

For event 3 use just the two indicated row and column bits of the full trace's **hub field**, undoing their input shifts in the table. A non-hub valid word has an all-zero physical hub field. Use one additional precaution for inactive blocks. Their shifted data are zero, so undoing shifts could falsely report the root pair. For that particular exclusion use the two-input event $`a_E\land\neg J_Z^E`$ instead, where the shifted root test comes from the full trace of that $E$ block. Every other excluded pair differs from the root in at least one position, so zero shifted inputs do not violate it. The root test is fixed even when the pairing changes. All events use at most two bits. In particular the exclusion list for a missing hub port is **not stored in the hub trace**.

## 4. No extra endpoints

On a mutual pair the guard triple after two steps must return to itself. In the middle bit this requires $`b=e\land\neg b`$. Hence $`e=b=0`$ at each end and the other guard bits also vanish. Conversely zero triples stay zero at every intended pair.

With no activity all data are zero, giving just the blank loop before translation. A nonblank mutual edge has one active block at each end and the activity rules force a displayed transition. On any adjacent pair of corresponding trace registers, the input assignments determine the common inputs and the two-way shifted gate rules force the correct values by induction on depth. For example on the $T$ side the full left inputs agree and every right input present is regenerated from the opposite full trace. Its prefix is then exact. The $E$ side uses the right inputs in the same way. At the crossing the full inputs agree across the respective sides and require both $`v=f(u)`$ and $`u=g(v)`$.

The full trace tests now ensure valid diagram words. Every $T$ uses a live forward port and every $E$ uses a live backward port by event 3, since only hubs can lack a port. Thus even the edge into the first prefix and the edge out of the last prefix are tested. At departure from $V$ the reverse proposal forces $`z=Z(u)`$. On arrival from $`E_{-1}`$ the marker is zero, and arrival at the root is excluded. At launch $U$ writes the zero trace and marker one. The backward proposal returns to $U$. Also $`P_*(U)=U`$. These exhaust mutual pairs, including corrupt words. Conversely every displayed pair with the stated valid data satisfies all the updates. Each prefix block lies on a complete path and has both ports.

Permute the hub colour input wire inside $V$ to the first coordinate and conjugate both proposals by XOR with the activity word $U$. The result has $`P(0)=0`$, a nonzero successor at zero and $`P(S(0))=0`$. The former root hub is internal. The other endpoints are exactly $`V(H(x))`$ at selected cells other than the root, with the fixed permutation and translations understood. Each has the correct first bit since the root colour is zero. Their names are distinct by the hub input fields and independent of all choices by the shifted trace property. Guards are always zero there.

## 5. Cost

There are a constant number of outer blocks. Each holds $`O(r)`$ bits and uses $`O(r)`$ guard events. All inner tables, gate positions, tag branches, clock positions, listed tests and depths can use fixed capacities depending only on $r$. Each of the $`O(r)`$ final output records per map reads at most two bits. Fixed bit permutations and XOR masks preserve this bound. The construction takes polynomial time to print and $`O(r\log(r+1))`$ printed bits, including names. To work at any larger width append zero outputs in both maps and ignore the extra inputs. Every mutual edge then has zero padding at both ends. This proves the lemma.
