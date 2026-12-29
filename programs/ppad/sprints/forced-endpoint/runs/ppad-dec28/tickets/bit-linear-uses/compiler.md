# Linear width and three joint occurrences

**Claim for `local`.** For the explicit source-valid pair of binary-local maps on $m$ bits in [the interface](interface.md), a uniform polynomial-time rewrite gives two binary-local maps on $M=O(m)$ bits. Each new vertex bit occurs in at most **three** named argument positions in total. The mutual graph consists of a uniform directed subdivision on the embedded old words, one additional loop and otherwise isolates. The embedding fixes zero and preserves the first $m$ coordinates. All endpoints, their orientations and their first bits are preserved on all components. Old loops become cycles. The cost is $`O(m\log(m+1))`$ bits of print. The distinction between rewriting wiring and [projecting print bits](names.md) matters.

## A constant number of slots

Use the shifted valid words $u$ of width $w$, moves $f,g$, flags $O,I$ and $b$ failure tests constructed in [the first step](interface.md). Every open outgoing port on a valid word goes to a valid word with the inverse incoming port, and conversely. Neither claim need hold on an invalid word. The distinguished word zero is valid with $`O(0)=1,I(0)=0`$.

Adapt the [three-use subdivision](../bit-occurrence/proof.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` as follows. Build a binary trace on $u$ with distinct terminal leaves for

* $w$ proxies for the input, $w$ bits each for $f,g$, and one $O$,
* one leaf for each failure test,
* $`1+3R/2`$ copies of $I$, with $R$ a power of two.

The last leaves need only agree on valid words. Use the $m$ supplied channels evenly. Put one buffer after each root. Split uses with balanced binary trees so every wire feeds at most two gate arguments and no terminal feeds a gate. Place roots at level one, constants at level two and other gates one level above the maximum of their parents. Write $d$ for the last level, $`L_j`$ for size through level $j$, $`L_0=0`$ and $`L=L_d`$. For any $`R\ge2`$,

```math
 L=O(m+R),\qquad d=O(1+\log(1+R/m)).
```

Before the terminal demand all fan-outs are bounded by constants in a constant-depth circuit. The final trees need only $`O(1+R/m)`$ leaves per channel. Take the first power of two for which $`R/2\ge 2w+Q`$, where $`Q=2d+3`$. A sufficiently large constant times $m$, rounded up, suffices. Hence $`R=O(m)`$, $`Q=O(1)`$. All choices can use the wiring alone.

Shift each trace wire by XOR with its value at $u=0$, conjugating the gate tables. This gives a trace $h(u)$ with prefix $`h_j(u)`$, unchanged roots and $h(0)=0$. Decode any external leaf within its reading table. Proxies, failure tests and all copies of $I$ have offset zero. The values of $f(0)$ and $g(0)$ need not vanish. Use the cyclic slots

```math
 C,\ T_0,\ldots,T_d,\ E_d,\ldots,E_0 .
```

Each slot has $R$ activity bits $`a_{p,r}`$, indexed modulo $R$ from zero. Put a full trace at $C$ with its roots first in the whole word. At $`T_j`$ store a full left trace and a right prefix through level $j$. At $`E_j`$ store a left prefix through level $j$ and a full right trace. There are $R/2$ marker bits $z$ at $C$ and the same number $e$ at $`T_0`$.

## Rows before the final translation

Write $F,G$ for the printed forward and backward proposals. A left side names an output. Every read is a coordinate of the corresponding input word. For consecutive slots $p,q$ set

```math
 F(a_{q,r})\gets a_{p,r},\qquad G(a_{p,r})\gets a_{q,r+1}.
```

Replace the backward rows at $`C,E_0`$ and write the markers by

```math
\begin{aligned}
 G(a_{C,r})&\gets a_{T_0,r+1}\lor z_{\lfloor r/2\rfloor},&
 G(a_{E_0,r})&\gets a_{C,r+1}\land I_C^r,\\[0pt]
 F(z_k)&\gets0,& G(z_k)&\gets z_k\lor e_k,\\[0pt]
 F(e_k)&\gets a_C\land\neg I_C^{R+k},&
 G(e_k)&\gets a_{T_1}\land\neg I_{T_1}^{R+k}.
\end{aligned}
```

Here $`0\le k\lt R/2`$, an unindexed activity is a fresh read and superscripts distinguish leaves in the full trace.

For each link and register, **refresh** in the direction in the table and **copy** in the other direction, dropping any extra level when copying. A refresh writes each non-root by its shifted gate from the sending register, which contains all parents. Roots copy unless a seed is specified. Seed $f$ writes each root by a fresh sending-slot activity AND the corresponding decoded $f$ leaf of the sending full left trace. Seed $g$ uses the full right trace in the same way. The sole trace at $C$ serves in the indicated column.

| Forward link | Left refresh | Right refresh |
|---|---|---|
| $`C\to T_0`$ | $F$ | absent |
| $`T_j\to T_{j+1}`$, $`j\lt d`$ | $F$ | $F$ with seed $f$ |
| $`T_d\to E_d`$ | $G$ with seed $g$ | $F$ with seed $f$ |
| $`E_j\to E_{j-1}`$, $`j\ge1`$ | $G$ with seed $g$ | $F$ |
| $`E_0\to C`$ | absent | $F$ |

Give each forbidden event $B$ a private pair $s,t$ with $`F(s,t)=(B,s)`$ and $`G(s,t)=(s\land\neg t,0)`$. Use the following events, always with fresh activity reads.

1. For every unordered pair of slots, both active.
2. For each slot and each root proxy of its full trace, inactive with that proxy set.
3. In $`C,T_j`$ active with $O=0$, in $`E_j`$ active with the last reserved $I$ leaf zero.
4. For each full trace, **each individual failure leaf set**, even without activity.

The fourth family costs no activity reads. The zero input is valid, so its failure vector vanishes. No global validity bit is computed.

## Reciprocity on the entire cube

Suppose $`Y=F(X),X=G(Y)`$. Each private pair forces $`s_X=B(X)\land\neg s_X`$, so all events vanish on $X$ and all private bits vanish on both words. Neither validity nor a guard on $Y$ is assumed. Since $`z(Y)=0`$, substitution gives $`a_{p,r}(X)\le a_{p,r+1}(X)`$ in every slot, with equality except possibly at $`E_0`$. Cyclicity forces agreement even there. Thus $Y$ has the same agreement with activity advanced one slot. There is at most one active slot by the first family of guards.

For each register the reverse copy identifies every shared wire on a link. The refreshed gates therefore use the correct earlier wires of their own register. Inducting by level gives an exact trace on its roots through the refreshed length, with the sending trace its prefix. One can do this **before** enforcing the seed equations, even across the middle link. See [Local.lean](../bit-occurrence/Local.lean) at the same revision for the directed pair, cyclic and level lemmas.

On any inactive link the full roots in $X$ vanish by the proxy tests. An unseeded full refresh preserves these zero roots and each seed in either direction has a zero activity factor. Hence all registers of this link vanish. The marker equations reduce to

```math
 z_k(X)=e_k(Y)=a_C(X)\land\neg I_C^{R+k}(X),\qquad
 e_k(X)=a_{T_1}(Y)\land\neg I_{T_1}^{R+k}(Y).
```

With no activity these equations give exactly the blank loop. It satisfies all rows, including every unconditional failure check.

With activity, the full trace of the active slot on $X$ encodes a valid word by the fourth family of guards. Use the following representatives. Each has just its indicated slot active, with all private, unused and unmentioned marker bits zero.

| Slot | Traces | Port and markers |
|---|---|---|
| $C(u)$ | $h(u)$ | any valid $u$, all $z$ equal $1-I(u)$ |
| $`T_j(u)`$ | $`h(u),h_j(f(u))`$ | $O(u)=1$, at $`T_0`$ all $e$ equal $1-I(u)$ |
| $`E_j(v)`$ | $`h_j(g(v)),h(v)`$ | $I(v)=1$ |

The third guard and the refresh equations force exactly the following adjacent pairs.

* From $C$ or from $`T_j`$ with $`j\lt d`$, the same valid $u$ persists on the left and has $O(u)=1$. The right prefix grows by its seed when present. In particular $`T_0`$ has a forced marker on departure even though its prefix is empty, since $`T_1`$ on the other side has the same $u$.
* From $`T_d`$ the full left word $u$ has $O(u)=1$. The right seed gives $`v=f(u)`$, so $v$ is valid, $I(v)=1$ and $g(v)=u$. This confirms the other seed and proves validity on the unguarded side at the change of full register.
* From $`E_j`$ with $`j\ge1`$ the full right word $v$ persists, with $I(v)=1$. The backward seed gives $g(v)$ in the left prefix. From $`E_0`$ the same $v$ passes to $C$. Every incoming flag there equals one, so the last backward activity equations and the zero arrival markers agree.

Conversely, for every valid open step $`u\to v`$, substituting the traces, seeds, activity and marker values makes both proposals agree on every link of

```math
 C(u)\to T_0(u)\to\cdots\to T_d(u)\to E_d(v)
 \to\cdots\to E_0(v)\to C(v).
```

All forbidden events vanish on its forward inputs. Every interior representative identifies just one step by its full word and port. Thus it has both neighbours, distinct steps have disjoint interiors and corruption on **either** side can never supply an extra endpoint. Every valid word has its representative even when both ports are shut. All unlisted words are isolated.

Put $`U=C(0)`$. It has just the $C$ activities and all $z$ bits set. The backward rows restore those activities through $z$, suppress the $`E_0`$ activities through $I(0)=0$, copy zero data and restore the markers. All inactive seeds are zero. Thus $G(U)=U$ regardless of $g(0)$. Its distinct successor $`T_0(0)`$ points back. Conjugate both proposals by XOR with $U$. The embedding is $`x\mapsto C(H(x))\oplus U`$ with the already translated inner hub $H(x)$. It maps zero to zero, leaves $x$ readable in the first $m$ bits, and moves the blank loop away from zero. The total stretch per original edge is $`(J+1)Q=O(\log(m+1))`$ for the $J$ in the first step. This length estimate is separate from the width, label and read guarantees.

## Physical and print costs

There are $`K=\binom Q2+Q(w+1+b)`$ events, so the exact width in this layout is

```math
 M=QL+2\sum_{j=0}^d L_j+QR+R+2K=O(m).
```

Count both proposals and every syntactic occurrence, including repetitions and ignored arguments.

| Input coordinate | Joint charge |
|---|---|
| Activity | Two shifts. Assign distinct first-half copies per slot to $Q-1$ conflicts, $w$ proxies, one port and at most $w$ seeds. This fits by choice of $R$. Use the second half for the $R/2$ marker reads at $C$ or $`T_1`$. |
| Markers | Each $z$ feeds two backward activity rows and one marker row. Each $e$ feeds one marker row. |
| Root | At most two direct transports and one buffer input. |
| Internal gate | At most two gate inputs in one direction and one copy in the other, or two copies. |
| Terminal | At most two copies and one external read. All flags used together are distinct leaves, including the return, marker and guard copies of $I$. Failure leaves have their own positions. |
| Private bits | Two uses of $s$, one of $t$. |

Indeed at $C$ and on the $T$ side, gate reads go forward only, with the full left register at $`T_d`$ copied both ways. On the $E$ side the full right register supplies forward gates, the left prefix backward gates. Each register thus pays for at most one direction of gate reads. This includes the middle and return links. Every row has at most two arguments.

At width $M$ there are $2M$ rows, at most $3M$ genuine names and at most $8M$ truth bits. Reserve two slots per row with a null code, $`4M\lceil\log_2(M+1)\rceil`$ bits, plus $4M$ arity bits and logarithmic framing. Null slots have no argument. Use constant padding for unused truth bits. The old input at width $m$ has at most $4m$ real names and $8m$ truth bits.

For fixed old arities and argument names, leave all gates unsimplified. In the first step each old truth position occurs in at most ten unary parameter gates. Its data argument is zero at the distinguished word even in an unselected branch. All wire offsets, therefore also the leaf decodings and the source mask, are independent of every truth parameter. Each such gate uses just **one** variable table bit. Its copies in the final print are refresh rows, at most two per link because there are at most two registers. Both XOR translations just permute or complement entries. Hence each old truth position feeds at most $20Q$ printed bits, as literals, with all routing and other bits fixed. This describes a bounded-repetition bit projection on the truth part.

For variable wiring, read the original print once into working storage if desired. In building the old trace, each argument position is passed to the two evaluations of its table. Group the resulting uses by name, build the copy trees, assign levels, scan the clock demands, try the powers of two and number the new coordinates. These are deterministic polynomial-time operations, including all indexing and table writes. The two references per old argument in that trace are **before** routing. There is no constant bound asserted on how many printed positions depend on an old address bit. One change may require rebuilding the print, with up to $`O(m\log(m+1))`$ positions charged. The [name capacity argument](names.md) excludes even unrestricted repetition in a fixed bit projection on the whole print at linear width. No decision about the colour of an input is needed.
