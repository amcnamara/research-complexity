# Three occurrences suffice across both endpoint maps

**Candidate for `local`.** Use the [forced-bit conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. For each fixed $K$ and every source-valid pair of explicit $m$-bit maps $S,P$ of output arity at most $K$, there is a deterministic polynomial-time re-encoding with

* output arity at most **two** and **at most three occurrences** of each vertex coordinate in the concatenated dependency lists of both maps,
* $`M=O_K(m\log(m+1))`$ vertex bits and $`O_K(m\log^2(m+1))`$ printed bits,
* an injection $Z$ with $`Z(0)=0`$ and the original word in its first $m$ coordinates.

The new mutual graph is a uniform directed subdivision of the old one on the embedded vertices, plus one extra loop and isolated vertices. Each old edge takes $`O_K(\log(m+1))`$ new edges. All genuine endpoints correspond bijectively, including direction and first bit. This applies to both promised colours, to mixed instances and to every component. It keeps the same arity ceiling when $`K\ge 2`$. The construction permits two inputs even when $K=1$.

The prediction before comparison was that reversible steps could distribute copies while mutuality checked consistency. Simple parallel copying fails. Use the two-bit graph with $`00\to 01`$, all other proposals to self, and copy both maps on two lanes independently with colour in the first lane. The product has $`(10,00)\to(10,01)`$, a red source and sink on a blue instance. Switching the old edge to $`00\to 10`$ and the loop to $01$ gives the opposite failure. Both copies of the distinguished source still give a valid distinguished source. Output arity alone also leaves use unbounded, as seen by repeating one projection in all rows.

## Construction

The two maps are called $F$ (forward) and $G$ (backward) before a final translation. A reciprocal pair always means $`Y=F(X),\ X=G(Y)`$. Every dependency below reads the input of the indicated map. There are no gates within a printed row.

### Traces and clock size

Form a binary circuit $H$ on $x$ with designated, distinct terminal leaves giving

```math
x,\quad S(x),\quad P(x),\quad
o(x)=[P(S(x))=x],\quad i(x)=[S(P(x))=x].
```

Use one proxy leaf per bit of $x$, one leaf for $o$ and $`1+R+R/2`$ separate leaves for $i$. Here $R$ is a power of two chosen below. The $m$ input wires each feed one buffer. Every other wire feeds at most two gate input positions. Use binary copy trees including for selectors, so no terminal leaf feeds a gate. Include the input wires in the trace, at level one. Each other wire has level one plus the largest parent level, with constants at level two. Write $D$ for maximum level, $L$ for wire count and $`H_j`$ for the prefix through level $j$, of length $`L_j`$. Thus $`L_0=0,\ L_D=L`$.

Store each wire XOR its value on zero input. Conjugate every gate by these fixed offsets. The shifted trace $`h(x)`$ has input $x$ and $`h(0)=0`$. All gates send zero parents to zero. An external read of a designated leaf always removes its offset inside the reading table. In particular $`i(0)=0`$ and $`o(0)=1`$. No test reads a computed gate in the same map.

Use $`Q=2D+3`$ slots in the cyclic order

```math
C,\ T_0,T_1,\ldots,T_D,\ E_D,E_{D-1},\ldots,E_0.
```

Choose the first $`R=2,4,8,\ldots`$ for which $`R/2\ge 2m+Q`$. This terminates with $`R=O_K(m)`$. Indeed, expand each fixed-size truth table separately using binary gates. Two stages of such tables suffice before the two balanced conjunctions for $o,i$. At each stage distribute uses of its inputs by balanced copy trees. Including the final copies of $i$ gives

```math
L=O_K(m+R),\qquad D=O_K(\log(m+1)+\log(R+1)).
```

A sufficiently large constant times $m$, rounded up to a power of two, satisfies the test. Trying the smaller powers takes polynomial time.

Each slot has $R$ activity bits $`a_{p,r}`$ indexed cyclically from zero. Slot $C$ has one full trace. Slot $`T_j`$ has a full trace $A$ and a prefix $B$ through level $j$. Slot $`E_j`$ has a prefix $A$ through level $j$ and a full $B$. Only $C$ and $`T_0`$ have extra markers $z$ and $w$ respectively, each of length $`R/2`$. The input coordinates of the trace at $C$ come first in the whole word. Additional guard bits are specified below.

### Activity and markers

In these formulas $a_p$ without a replica index means a fresh single read in slot $p$. Unindexed $i$ reads in different rows likewise use distinct reserved leaves. Superscripts on $i$ below distinguish those copies. With $q$ the next slot after $p$, use

```math
F(a_{q,r})\gets a_{p,r},\qquad
G(a_{p,r})\gets a_{q,r+1}.
```

Here $`F(v)`$ on the left means the output coordinate named $v$. Replace just two backward rows per $r$ and set the markers for $`0\le k\lt R/2`$ as follows. Subscripts on data reads identify the slot of the full trace.

```math
\begin{aligned} G(a_{C,r})&\gets a_{T_0,r+1}\lor z_{\lfloor r/2\rfloor},& G(a_{E_0,r})&\gets a_{C,r+1}\land i_C^{r},\\[0pt]
F(z_k)&\gets 0,& G(z_k)&\gets z_k\lor w_k,\\[0pt]
F(w_k)&\gets a_C\land\neg i_C^{R+k},& G(w_k)&\gets a_{T_1}\land\neg i_{T_1}^{R+k}. \end{aligned}
```

The first $R$ indicator copies are numbered from zero. The remaining single $i$ leaf is for a guard. There is no globally read activity, validity or source bit.

### Data rows

Every link writes its target slot in $F$ and its starting slot in $G$, simultaneously for all links. Two rules suffice.

* **Refresh** a trace in the indicated direction. Each non-input wire of the destination applies its shifted gate to the corresponding parent wires in the sending trace. Input wires copy their old values unless the table specifies a seed. The seed $S$ means that each root bit is the AND of a fresh activity read from the sending slot and the corresponding decoded $S$ leaf of its full $A$ trace. Seed $P$ uses the full $B$ trace in the same way. These are separate binary tables. A refresh may grow a prefix by one level, since all parents are already present.
* In the reverse direction **copy** that register coordinatewise, discarding any extra level. No logic is composed with this copy.

The table lists the refresh for each register. A slot with one trace uses that trace in the indicated position.

| Forward link | Refresh of $A$ | Refresh of $B$ |
|---|---|---|
| $`C\to T_0`$ | $F$ | absent |
| $`T_j\to T_{j+1}`$, $`j\lt D`$ | $F$ | $F$ with seed $S$ |
| $`T_D\to E_D`$ | $G$ with seed $P$ | $F$ with seed $S$ |
| $`E_j\to E_{j-1}`$, $`j\ge1`$ | $G$ with seed $P$ | $F$ |
| $`E_0\to C`$ | absent | $F$ |

In particular the midpoint refreshes in opposite directions, and each parent used there is read from the input word of its own map.

### Directed guards

For each forbidden condition $b$ in the list below add a private pair of bits $`(u,v)`$ with

```math
F(u,v)=(b,u),\qquad G(u,v)=(u\land\neg v,0).
```

For a reciprocal pair, $`u_X=b(X)\land\neg u_X`$. This forces $`b(X)=0`$ and both private pairs to be zero. Conversely a false condition and two zero pairs satisfy both equations. The check acts only on the forward input $X$. We will derive legality on the other side of every link.

1. For each unordered pair of distinct slots forbid two active bits together.
2. In each slot forbid each full-trace input proxy being one while the slot is inactive.
3. In $C$ and every $`T_j`$ forbid activity with $`o=0`$. In every $`E_j`$ forbid activity with $`i=0`$. These flags always come from the full trace.

All conditions have arity two. Use separate activity reads for every occurrence in this list.

## Which pairs survive?

Take any reciprocal pair $`X\to Y`$. The forward map forces $`z(Y)=0`$. Substitution into the backward activity equations gives, with cyclic indices,

```math
a_{p,r}(X)=a_{p,r+1}(X)\quad(p\ne E_0),\qquad
a_{E_0,r}(X)\le a_{E_0,r+1}(X).
```

Even the inequalities force equality around the cycle. Thus all replicas of each slot agree in $X$ and in $Y$. The first guard permits at most one active slot, moving one place forward. If $`E_0`$ is active, all the incoming indicators read at $C$ in $Y$ must be one.

**Trace exactness.** On each link a refresh and the reverse copy equate all shared coordinates. Each gate in the refreshed register therefore sees its actual parent values there, including on the last level of a growing prefix. Induction by level identifies that register with the exact shifted trace through its length on its own roots. The copied register is its prefix. This argument works for both registers at the midpoint before using either seed equation. In particular, the proxies and output leaves in each full trace are exact.

For an inactive sending slot in $X$, the second guard now forces its full roots to be zero. Ordinary full refresh preserves those roots, and every seeded register on the link gets zero roots in either direction because the corresponding activity is zero. At the midpoint both registers are seeded. All data on every inactive link are consequently zero. Also

```math
z(X)=w(Y),\qquad
w(Y)_k=a_C(X)\land\neg i_C^{R+k}(X),\qquad
w(X)_k=a_{T_1}(Y)\land\neg i_{T_1}^{R+k}(Y).
```

These identities force the markers, including their zero values on inactive slots. With no activity the only possible pair is the all-zero loop, which satisfies both maps.

For one active slot use the following words, always with all its activity bits set, guards zero, all other slots empty and any unspecified markers zero. Let $`h_j`$ denote the trace prefix.

* $`C(x)`$ stores $`h(x)`$ and each $z$ bit equals $`1-i(x)`$.
* $`T_j(x)`$ stores $`h(x),h_j(S(x))`$ and requires $`o(x)=1`$. At $`T_0`$ each $w$ bit equals $`1-i(x)`$.
* $`E_j(y)`$ stores $`h_j(P(y)),h(y)`$ and requires $`i(y)=1`$.

The third guard and the trace and marker equations exhaust the possible active pairs.

| Link | What the equations force |
|---|---|
| $`C\to T_0`$ | Same $x$ and $`o(x)=1`$. The $z$ bits of $X$ and $w$ bits of $Y$ equal $`1-i(x)`$. |
| $`T_j\to T_{j+1}`$ | Same $x$ with $`o(x)=1`$, growing the prefix on $`S(x)`$. When $j=0$ the backward read from $`T_1`$ fixes $w$ even though the old prefix is empty. |
| $`T_D\to E_D`$ | Full traces with $`y=S(x)`$ and $`x=P(y)`$ by the two seeds. |
| $`E_j\to E_{j-1}`$ | Same $y$ with $`i(y)=1`$, shortening the prefix on $`P(y)`$. |
| $`E_0\to C`$ | Same $y$ with $`i(y)=1`$, so the forced zero $z$ of $Y$ is correct. |

Conversely, for every old mutual edge $`x\to y`$, the following sequence satisfies both maps on each adjacent pair. The full traces refresh to themselves, the seeds give exactly the indicated prefixes, the markers satisfy the displayed equations and all forbidden conditions on the forward inputs vanish.

```math
C(x)\to T_0(x)\to\cdots\to T_D(x)
\to E_D(y)\to\cdots\to E_0(y)\to C(y).
```

Each listed $T$ word determines that edge by its full $x$ and $`o(x)=1`$, and each $E$ word by its full $y$ and $`i(y)=1`$. Thus every internal word has both neighbours, even on an old loop. Distinct edges share no internal word. Inconsistent copies and malformed markers cannot be on either side of a reciprocal pair. In particular there is no one-sided edge left by an invalid configuration.

**Source.** Put $`U=C(0)`$. Its data are zero and all its $z$ bits are one. The first exceptional backward rule restores its activity, the second suppresses $`E_0`$ since $`i(0)=0`$, and $G$ restores the markers. The copy to $`E_0`$ copies zero. Hence $`G(U)=U`$. Since $`o(0)=1`$, its successor $`T_0(0)`$ is distinct and points back. Conjugate both maps by XOR with $U$ and put $`Z(x)=C(x)\oplus U`$. This permutes vertices, preserves the first $m$ coordinates and only changes truth-table entries. The extra loop moves away from zero. This proves the source conditions and the claimed endpoint correspondence.

## Price of the printed representation

For $`J=\binom Q2+(m+1)Q`$ forbidden conditions the exact width of this layout is

```math
M=QL+2\sum_{j=0}^D L_j+QR+R+2J.
```

All dependencies are raw input coordinates. Count their syntactic uses even when a table ignores a named argument.

| Coordinate | Uses in both maps together |
|---|---|
| One activity replica | One shift each way. Per slot distribute $`Q-1`$ conflict reads, $m$ proxy reads, one validity read and at most $m$ seed reads to distinct replicas in the first half. Use the other half for the $`R/2`$ marker reads at $C$ or $`T_1`$. The test on $R$ pays for all of them. |
| $`z_k,w_k`$ | Each $`z_k`$ feeds two backward activity rows and one marker row. Each $`w_k`$ feeds one marker row. |
| Root | At most two direct transports and one buffer read. The inactive tests read dedicated proxy leaves. |
| Other trace wire | In a given slot and register there is at most one direction using it as a gate parent. This costs at most two reads, plus at most one reverse copy. Where both directions copy, there are no gate reads. A terminal leaf instead has at most two copies and one external read. |
| Guard pair | $u$ goes to one forward and one backward row, $v$ to one backward row. |

For the trace count, full $A$ in a $T$ slot feeds forward gates except at $`T_D`$, where it is copied both ways. Partial $B$ there feeds only forward gates. In an $E$ slot full $B$ feeds only forward gates, and partial $A$ only backward gates. At $C$ gates are read only forward. Thus the maximum is three, including the midpoint and the wrap. Leaf reads for seeds, proxies, markers, return and validity use mutually disjoint terminal positions.

There are $2M$ rows, at most $8M$ truth bits, and at most $3M$ real names. A fixed format can reserve two name slots per row with a null code, costing $`4M\lceil\log_2(M+1)\rceil`$ wiring bits, plus $`O(M+\log(M+1))`$ for arities and framing. Null entries are not vertex coordinates. The bounded trees, slot placement and table translation are uniform polynomial-time operations in the entire old input length $N$ since $`m\le N`$. No promise recognition, advice, random bits or oracle are used.

For any fixed $K$, a polynomial-time separator on the compressed arity and occurrence class would therefore induce one at $K$, with unrestricted access to the complete description and zero error on promise. Malformed or invalid-source inputs can be discarded in polynomial time. Mixed inputs can be passed through unchanged in status. In the other direction restriction suffices at any ceiling $`K\ge 2`$. This gives no time lower bound and no search hardness of the common bit. The rotating clock spends two occurrences just on transport. A separate path bound tests the cost of reducing the budget to two.

## Comparison and verification boundary

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, section 3.2, Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) separate permissive and exact search at constant output locality. The latter reduction uses a local validity predicate and decodes from one of two words. It does not assert bounded joint occurrence or common first-bit preservation.
* [Yoon-Jong Lee, v1.0.0, 16 December 2026, Definition 2.2, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=9) already gives the exact solution bijection at binary output arity. The input coordinates at the central slot also make the colour adaptation immediate. This is the source for the shifted traces, prefix construction, corruption checks and XOR normalization. The printed construction on pages 11–12 repeatedly reads the slot bit in conflict and inactive-data tests and the outgoing flag across a full trace. Simply bounding circuit fan-out inside $H$ would leave those reads. The derivation here uses level steps, one-direction refresh, cyclic replication, a directed guard and a different source rule to bound joint use and length. Neither preprint is needed as a theorem premise. No audit of their formalizations or claim to priority is made.

The proof above is a direct derivation. It has no independent review verdict. [Lean lemmas](Local.lean) cover the guards, the cyclic inequalities and the refresh argument. [Synthetic checks](check.py) count physical reads and test the two compositions. The test of joint occurrence concerns **vertex-coordinate names**, not the frequency of bits in an algorithm inspecting the printed instance.
