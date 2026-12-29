# A single positive print copy with three physical reads

For the full variable-name print, the following implication separates the lookup cost from the physical compilation. Let $D$ be the old ordered print, of length $`L=O(m\log(m+1))`$, with $m$-bit proposal lists $S,P$, fixed fields for up to two binary names, four entries per table and optional constant-size arity fields. Require the [old source conditions](../../../../../../CONTROL.md). We use the convention that entry zero gives the value on all-zero arguments at every arity. The same proof permits any fixed Boolean decoder of the constant-size table and arity fields, with the small amendment below.

Let $T(m)$ bound the gate count of a polynomial-time uniformly constructible fan-in-two Boolean circuit that takes an $m$-bit array and $2m$ simultaneous binary addresses and returns the $2m$ selected bits. Its topology depends on $m$ only. Repeated addresses are allowed. Put $`s=m+L+T(m)`$.

**Claim.** There is a fixed positive bit projection to width $M=O(s)$ at binary locality. It preserves the exact mutual graph by uniform subdivision plus isolates and one loop and keeps zero, orientation and the first $m$ label coordinates. Each vertex bit appears at most three times in both argument lists together. All new names are constant. Each source print bit is used **once forward and zero times backward**, including every bit of every old name. The cost is at most $3M$ genuine names and $8M$ truth entries or $`O(s\log(s+1))`$ printed bits with framing. These estimates hold on arbitrary components, also on mixed instances.

### A fixed lookup network

For example take $`T(m)=O(m\log^2(m+1))`$. Use the [uniform sorting network bound, Holmgren and Rothblum, CCC 2024, Lemma 8, p. 11:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6) with $`O(m\log(m+1))`$ comparators. Sort the data records and requests by address with data first at each address, retaining request serial numbers. Scan the sorted array, updating a bit on data and writing it on requests. Sort back by request serial number with data out of the way. Every request sees the right bit even if all $2m$ requests coincide. A comparison and conditional exchange of these records takes $`O(\log(m+1))`$ binary gates by scanning bits and switching each payload bit. This is the sorting option in [the ordered-circuit comparison](../bit-single-copy/upper.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6`. An unused slot can have its address replaced by zero by fixed gates. No printer computes any address on the instance.

This gives $`M=O(m\log^2(m+1))`$ and $`O(m\log^3(m+1))`$ printed bits. A linear-size circuit in the **entire** lookup input length would instead give the asked $`M=O(m\log(m+1))`$ and $`O(m\log^2(m+1))`$ printed bits. Such a circuit is an extra sufficient condition.

## 1. Fixed traces before copying the parameters

We use the [inner interface](../bit-linear-uses/interface.md) and [compiler](../bit-linear-uses/compiler.md), both at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34`. Their symbols $A,L,B$ for the old trace and registers will be referred to as the trace and its left and right registers, to reserve $L$ for print length. Here are the changes and the properties needed from those constructions.

Use binary uniform circuits for each old evaluation, with **the parameter bits as data inputs**. Multiplex the selected arguments' table entry and handle any arity flags using fixed gates. As before, compute $`N=[x\ne0]`$ on the original $x$ and use the parameter vector $`N\land D`$ in both stages of the evaluations. Force each evaluation's output to zero under $N=0$ by a final AND per bit even if the masked parameter vector is not a legal print. With input $x$ and the two compositions, this computes the old open-port tests on $`x\ne0`$. At zero use the same flags as in the interface, outgoing true and incoming false. The predecessor data at zero are already correct. Recover $`S_l(0)`$ when growing or checking a right root by the two separately enabled occurrences of its entry-zero bit, exactly as in the interface. With another constant-size encoding, feed copies of the enabled metadata into a fixed decoder and AND its result with the enable. This does not increase the asymptotic size.

Include $s$ terminal copies each of $N$ and of the incoming flag. Make all gate fan-outs at most two by balanced trees. The total wire count is $O(s)$, including the four evaluations, and depth $`D_0`$ is at most the wire count. We need no logarithmic depth estimate. Run the same two registers with the prefix clock of length $`J=2D_0+2`$. The table of valid words consists of every hub $H(x)$ and the growing and shrinking prefixes on each mutual edge. Each valid open step has its inverse. Clock demand includes all new uses. Both clock scans, comparisons and moves still have $O(s)$ total size and bounded fan-out as $J=O(s)$.

In addition to the flags and individual failure tests supply $s$ separate versions of

```math
                  Z=\neg c_1\land\neg N(\text{left}).
```

Use separate clock copies and terminal copies of $N$ in these versions. On a valid inner word this is exactly the test for the translated zero hub. Use the fixed translation by the raw $H(0)$ throughout. This mask is independent of the print. Every parameter occurrence in the local circuit is of the form $`b\mapsto b\land D_i`$ where $b$ is zero at that hub, including in the unselected branches. The number of such gates is $O(L)$ with constant multiplicity per print position. Indeed a broadcast of $`N\land D_i`$ in the old trace only needs one parameter gate there, evaluated once per register for validation and once per register for growth. Entry-zero recovery costs two additional uses per indicated bit. Further copies use ordinary buffers.

**Robust zero test.** Allow every parameter gate of a full local evaluation to use an independently wrong parameter. The gates supplying $Z$ still read only the input word. If all failure tests vanish and even one version of $Z$ holds, the word must be the translated zero hub. The clock checks force the hub phase. The right register vanishes and the left is full. The checks on the OR tree and its buffers force $x=0$. Thus every masked parameter input in this trace is zero. Induction now determines the full trace as the ordinary trace at zero. The entry-zero enables are off. This also proves that every local-circuit wire at zero has its intended value regardless of those parameter settings.

## 2. One occurrence of each literal

The earlier compiler builds a shifted trace $h$ of the constant-depth local circuit with roots on level one, disjoint terminal leaves, one root buffer and gate fan-out at most two. Its full and prefix registers occupy the cyclic sequence

```math
           C,\ T_0,\ldots,T_d,\ E_d,\ldots,E_0,
           \qquad Q=2d+3.
```

Here $d$ is the depth of $h$. It refreshes one direction of each register from its parents and copies the reverse direction. The seeds, markers and directed guards are unchanged. Parameter gates only occur in **refresh rows**, at most two per link per such gate of $h$. The argument $b$ of every parameter gate has offset zero, as does its output. We choose a constant $H$ as in Section 4. Delay every parameter gate by a chain of $H+2$ buffers on its input, so its level is at least $H+3$. Include $`d\ge H+2`$ by extra zero gates if needed.

For each print bit $`D_i`$ add a full binary tree of coordinates of depth $H$, with one root at depth zero. Assign a distinct leaf to every refresh occurrence of this bit. In place of the old unary parameter table use the binary AND of $b$ and that leaf. For a node $v$ of depth $l$ use the following rows before the final source translation, with $p(v)$ denoting its parent.

```math
\begin{aligned}
 F(v)&\gets D_i &&\text{at the root},\\[0pt]
 F(v)&\gets p(v) &&\text{otherwise},\\[0pt]
 G(v)&\gets v\land\neg b_v &&\text{at every node}.
\end{aligned}
```

The root is a zero-argument table with one printed entry. Reserve one marker $`b_v`$ in slot $`T_l`$ per node of depth $l$. Put $`p_0=C`$ and $`p_l=T_{l-1}`$ for $`l\ge1`$. Its two rows read full traces and fresh activity copies as follows.

```math
           F(b_v)\gets a_{p_l}\land Z_{p_l},\qquad
           G(b_v)\gets a_{T_{l+1}}\land Z_{T_{l+1}} .
```

Use a separate terminal $Z$ leaf per such external read in a slot. Decode its offset within that binary table. These marker rows never read the trees. No marker is stored at $C$ in addition to the earlier $z$ markers.

## 3. Every reciprocal pair

Suppose $Y=F(X)$ and $X=G(Y)$. First use just the earlier activity equations, conflict guards and reverse copies. They force either no activity or one slot advancing to its successor. On each link the refreshed trace is exact on its own roots even if all its parameter gates are given unrelated values from the sending word. The reverse copy identifies every shared earlier wire. Induction in the refreshed register uses these actual parameter settings. In particular all proxy and $Z$ leaves are exact. Inactive roots vanish by the proxy guards and inactive seeds vanish by activity. On zero roots all refreshed gates give zero shifted values irrespective of the extra inputs. Every failure test in the active full register of $X$ must pass by the directed guards.

If a marker $`b_v(Y)`$ is set, its slot is $`T_l`$ and $X$ has slot $`p_l`$ active. The full left register there is refreshed forward and copied back. A true $Z$ on those roots, with all tests passed, forces the inner word to be zero by the robust test. All versions agree. Hence either no new marker is set in $Y$, or exactly the markers at one depth $l$ are set, with $X$ at $`p_l`$ on zero.

For a node of depth $j$, the tree equations on this pair give

```math
 Y_v=D_i\prod_{u\text{ strict ancestor of }v}(1-b_u(Y)),\qquad
 X_v=Y_v(1-b_v(Y)).
```

The formula follows from the root downward and leaves no private choices. Without a marker in $Y$ both trees hold $`D_i`$ everywhere. With the marker at depth $l$, all nodes at depths strictly less than $l$ hold $`D_i`$ on both sides. Depth $l$ holds zero in $X$ and $`D_i`$ in $Y$, and all greater depths hold zero in both. In particular the leaves may be wrong only on the early links on zero.

On such a link the left trace has zero roots, so every parameter read there has argument zero. The growing right prefix reaches at most level $`l\le H`$, below every parameter gate. Other links are inactive. We can therefore substitute the true program in **both** proposals on the entire core without changing this pair. In the other case the trees are already correct. The original proof now classifies the core pair with exactly the promised incidences.

For completeness define a unique extension on all canonical words. Set $`b_v`$ just at $`T_l(0)`$ for nodes of depth $l$. In the tree for $`D_i`$ a node at depth $j$ holds zero at $C(0)$ and at $`T_l(0)`$ for $`0\le l\lt j`$. It holds $`D_i`$ everywhere else. Equivalently the tree fills one level per step from $C(0)$ through $`T_H(0)`$. A blank loop has a full program. The formula above is precisely this extension on each adjacent pair. The old source has no incoming edge, so no other link enters the start of the fill. The $G$ marker row fixes the marker in $X$ since only the next $T$ slot on that same zero input enables it. Conversely substituting these extensions reproduces both proposals on every old core edge. Thus every incident word is accounted for on both sides and the only additional loop is still the blank loop. Give each embedded isolate the indicated full program and zero markers as well.

At $C(0)$ all the new bits vanish. The backward tree rows return zero and the backward marker rows have inactive arguments there. The backward core rows are unchanged because only zero traces can require refreshing there and the zero-input parameter gates vanish. The predecessor of this source is itself and its distinct successor points back. The earlier XOR translation to make it physical zero changes none of the new bits and leaves the label intact.

## 4. Charging all coordinates and resolving the constants

The earlier bound on the core pays for all old uses. Each new marker is read once. A tree coordinate is read by its own backward row and at most two children, or by its own backward row and one parameter gate. The latter replaces an old unary row by a binary one with exactly the same old argument. Charging every real argument across both maps therefore still gives three per coordinate.

Write $w=O(s)$ for the inner width and $`B_*=L(2^{H+1}-1)`$ for the number of tree nodes. There are also $`B_*`$ new markers. Reserve $`2B_*`$ extra $Z$ terminals in $h$ to cover all external reads per slot. Distribute the terminal demand over the $s$ inner versions. At most $`2B_*`$ additional first-half activity reads are needed per slot. For a provisional $H$ take a power of two $R$ by rounding up $`2(2w+2B_*+s+H+1)`$, and supply the usual $`1+3R/2`$ incoming terminals by splitting the $s$ incoming channels evenly. All full-trace terminals are disjoint, including markers, guards and seeds. The depth bound after fan-out buffering is

```math
 d=O(1+H+\log(1+R/s)+\log(1+B_*/s))=O(1+H).
```

The parameter buffer chains add at most a constant times $H+2$ to the depth, and the local circuit before these chains has constant depth. If necessary increase the constant multiplier of $R$ to ensure $`R/2\ge 2w+2B_*+Q`$. This is possible uniformly since increasing the multiplier increases $Q$ only logarithmically. It still leaves $Q=O(1+H)$. In particular the total number of required leaves for a given old bit is at most a constant times $2Q$. Thus $`2^H`$ suffices for all sufficiently large **constant** $H$. One uniform choice is to try $`H=1,2,\ldots`$, at each stage doubling $R$ until the activity inequality holds, then checking leaf demands. The constants just proved bound the trials independent of $m$. All tests concern a length-only circuit, with no input-dependent packing.

The new full trace, the old slot data and guard system, and the two added banks each have $O(s)$ bits. On padding the print, use two name slots per row with a null code and two arity bits, padding unused entries with constants. This costs $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus logarithmic framing. The only varying positions are the single entries of the forward roots. Their zero-source masks vanish. The total number of print copies is $L$ forward and zero backward. A source header predetermined by length may instead be fixed entirely or carried by otherwise unused trees. The new physical names are independent of all old address values.

The proof uses the program register idea in [the earlier comparison](../bit-single-copy/upper.md). Its single register per bit can supply many readers and its source has a special launch. Here a depth-dependent marker and the delayed gates give a bounded-use tree without changing the central zero or adding a launch edge. The added fill is internal to already present links.
