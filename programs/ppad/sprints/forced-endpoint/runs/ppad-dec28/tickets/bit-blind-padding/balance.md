# Normalising the crossings without knowing any counts

**Claim for [structure](../../../../../../OBLIGATIONS.md).** Fix the [exact mutual-edge convention](../../../../../../CONTROL.md) at `4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2`. There is one deterministic uniform transformation of the printed maps. It preserves the full list of genuine endpoints by a colour- and direction-preserving bijection, with the distinguished source still zero. It uses no supplied answer, witness or statistics. It works on mixed inputs too. It may subdivide old edges and add isolated vertices, loops and detached cycles.

Write $m$ for the original width, $`h=2^{m-1}`$, and $`a,d`$ for the numbers of blue-to-red and red-to-blue edges. Put $`\delta=a-d`$. Index **both** crossing matrices by blue rows and red columns. Let $V$ be the sum of the absolute entries of their difference, and $R$ its rational rank. The new statistics are

```math
(a',d',V',R')=(h+\delta,\ h,\ 2h+\delta,\ 2h+\delta). \qquad (1)
```

In fact the crossing edges form a matching, even forgetting direction. Thus the variation retaining directions is also $`2h+\delta`$ and the separate ranks are $`a',d'`$. On promise $`\delta=b`$, the common endpoint bit. Indeed red divergence equals the cut sum, the known blue source contributes $`-1`$ to total divergence, and all other endpoints together contribute $1$. This uses every component.

This note gives a direct construction at locality at most ten. For the usual fixed-width format at any fixed input locality $K$, use $`O_K(m^2)`$ vertex bits and $`O_K(m^2\log(m+1))`$ printed bits. For each input length all output positions are fixed constants except for **one distinct copy of each input bit**, including variable wiring. Under fixed wiring the construction can instead use $`O_K(m)`$ vertex bits with one copy of each variable table bit. Size and scope are detailed below.

## Counting by complements

Replace each mutual edge by a path with a private interior. Give the first half of the interior its tail colour, the second half its head colour. There is just one crossing on a path for an old crossing, and none otherwise. In particular, even a reciprocal pair now has different vertices for its two crossings.

For each red vertex $v$ use precisely one detached directed four-cycle with colours $`B,B,R,R`$ in that order **if**

```math
P(S(v))\ne v\quad\text{or}\quad S(v)_1=1.
```

This is the complement of a mutual red-to-blue exit. Exactly $`h-d`$ cycles occur. They add one crossing of each sign on separate vertices. That proves the count in (1), with no computation of $d$. All crossing edges use disjoint vertices. After permutations the signed matrix is a diagonal of $`a'+d'`$ unit signs padded with zeros, proving the remaining assertions. This controls even the signed matrix up to independent permutations of the blue and red labels. Those permutations need not respect the printed wiring.

The earlier [supplied-count construction](../bit-padding/realization.md) at `c5dac19b9a617aac75e8936e5da1e9f6b2f37308` chose multiplicities using the tuple. Here the graph tests a predicate locally on a trace. Neither the decision to include an individual cycle nor any global statistic is a field of the printout.

## A graph described by local tests

Let $t$ stand for the input description bits. Use a fixed acyclic Boolean circuit on $`t,x`$ with fan-in at most two, with a trace $`A(x)`$ of $w$ bits. The first $m$ trace positions hold $x$, and $t$ is held separately. Include $`S(x),P(x)`$, their two opposite compositions and flags

```math
o(x)=[P(S(x))=x],\qquad i(x)=[S(P(x))=x],\qquad z(x)=[x=0].
```

A separate circuit is not built for each $x$. One template serves all labels. With a fixed $K$ and ordered fixed-width records use a binary multiplexer with $`O(m)`$ gates for each of the $`O_K(m)`$ input names, followed by a bounded table selector. Use fixed defaults for padded positions, decoding arities inside the circuit. The same rule handles the two compositions. Thus $`w=O_K(m^2)`$ including comparisons and zero tests. When names and arities are fixed, use the specified argument wires directly and $`w=O_K(m)`$. In this version $t$ contains just the table bits. No old table bit chooses a name in either version.

Use a physical first bit for colour, a three-bit phase, two $w$-bit arrays $`L,Q`$, a unary clock $`1^j0^{w-j}`$, and the parameter word. The following table specifies legal data. Write $`A_j`$ for the prefix of length $j$ padded by zeros. A blank array is zero. The phase codes are distinct, with $O$ coded by zero. The four-cycle phases $`D_k`$ have $`k\in\{0,1\}`$ and an independent colour $`c\in\{0,1\}`$. Here $`0\le j\le w`$.

| State | Clock | $L$ | $Q$ | Colour | Additional condition |
|---|---|---|---|---|---|
| $O$ | $0$ | blank | blank | $0$ | parameter word zero |
| $`Z_j`$ | $j$ | $`A_j(0)`$ | blank | $0$ | |
| $`H(x)`$ | $0$ | $`A(x)`$ | blank | $`x_1`$ | |
| $`F_j(x)`$ | $j$ | $`A(x)`$ | $`A_j(S(x))`$ | $`x_1`$ | $`o(x)=1`$ |
| $`G_j(y)`$ | $j$ | $`A_j(P(y))`$ | $`A(y)`$ | $`y_1`$ | $`i(y)=1`$ |
| $`D_k(v,c)`$ | $0$ | $`A(v)`$ | blank | $c$ | $v$ red, $`o(v)=0`$ or $`S(v)_1=1`$ |

The intended parameter word is $t$ except at $O$. Initially the tests only require that the traces be correct **relative to the stored word**. Check the phase, clock shape, blanks, conditions, colour and origin bits separately. A full trace has free input positions. Check all later gates against their two arguments. For a partial trace each position must equal zero if its clock bit is zero, and otherwise the gate on the stored parents or the prescribed input. Those inputs are zero for $Z$, successor bits from $L$ for $F$, predecessor bits from $Q$ for $G$. Gate order proves uniqueness. Each test uses at most seven bits, including the phase, with $`O(w+|t|)`$ tests. No conjunction over all tests is a single coordinate.

On legal states the proposals follow these arrows in opposite directions.

```math
\begin{aligned}
O&\to Z_0\to\cdots\to Z_w\to H(0),\\[0pt]
H(x)&\to F_0(x)\to\cdots\to F_w(x)\to G_w(y)\to\cdots\to G_0(y)\to H(y)
\quad (S(x)=y,\ P(y)=x).
\end{aligned}
```

At $D$ increment $`(c,k)`$ as a two-bit integer modulo four, or decrement for the reverse. On a missing port stay at the hub. At $O$ the backward proposal is $O$. A hub with both ports absent becomes a loop. With only one absent the self proposal cannot be mutual. Every interior has both neighbours since its full trace certifies a mutual edge even when the partial one is blank. The two full arrays agree at the middle switch. Each old loop becomes a cycle. The new blue initial path makes $`H(0)`$ internal by source validity.

## Direct printing and exclusion of spurious edges

All updates below are simultaneous. Extend each rule to illegal data using the same expressions, with fixed defaults for the unused phase. To grow a prefix, shift the clock right with a leading one. Write each newly present or retained position using the **old** gate arguments or prescribed input, and zero the others. The new presence bit for position $r$ is the old clock bit $`r-1`$, with bit zero taken as one. Every required parent was already present. For shrinking, shift left with a trailing zero and mask each old position by clock bit $`r+1`$, with bit $`w+1`$ taken as zero. Re-growing a full prefix reproduces it. Shrinking an empty one keeps it empty.

The forward rules grow $L$ at $Z$ and $Q$ at $F$, and shrink $L$ at $G$. Backward, shrink $L$ at $Z$ and $Q$ at $F$, and grow $L$ at $G$. The diagram supplies the boundary cases. At $`G_0\to H`$ transfer $Q$ to $L$ and clear $Q$. In reverse transfer $L$ to $Q$ and clear $L$ on $`i=1`$, using $`H(0)\to Z_w`$ in the backward map when $`z=1`$. In that last move keep $L$ and fill the clock. At $`Z_w\to H`$ clear the clock. On a full middle switch keep the arrays and clock. Set colour to the opposite full array's first input on that switch, toggle it according to the cycle rule at $D$, and otherwise retain it.

For clarity, bounds on the **union** of named arguments per output are as follows. The forward $`L_r`$ rule uses the three phase bits, $`L_r,Q_r`$, clock bits $`1,r+1,r-1`$, and up to two parents for the $Z$ growth. A prescribed input for that growth is constant zero. This is ten names. Forward $`Q_r`$ needs only its own bit, phase, clock bits $`1,r-1`$ and its growth arguments. Backward $`L_r`$ needs phase, its old bit, the incoming flag at $H$, clock bits $`r+1,r-1`$ and the growth arguments. Backward $`Q_r`$ uses phase, $`L_r,Q_r`$, the incoming flag and clock bit $`r+1`$. Phase, clock, colour and parameter updates each use at most ten names by inspection of the phase, clock ends, a neighbouring clock bit and the relevant flags or data bits. No extra test of a full clock is needed on array outputs.

**Loading only one copy of each printed bit.** Use two dummy coordinates reset by both maps. Each parameter output in the successor uses just those two names. Place the corresponding input bit in row $00$, with the other rows zero. The predecessor copies the stored parameter bit except at $O$ and $`Z_0`$, where it resets it. The latter condition uses phase and the first clock bit. Every other printed position is constant for this layout.

**Testing both ends.** For every failing-test indicator $e$ use a private triple updated by both maps as in [Lee, Lemma 3.1](https://zenodo.org/records/25293698/files/Main.pdf#page=9),

```math
T_e(y,u,v)=(e,y\land\neg v,u).
```

If the two words have failure bits $`e,f`$ and their proposals are mutual, then $`T_f(T_e(y,u,v))=(y,u,v)`$. In particular $`u=e\land\neg u`$ forces $`e=u=0`$. Swapping the words gives $`f=0`$ and the other middle bit zero. All triple bits vanish. Conversely two passing words with zero triples pass these coordinates. This rejects even one-sided incidents at an inconsistent trace. There is no dependence of the data on the triples.

Now on any mutual edge the dummies are zero at both ends. Its head has the true stored word. On passing phases no forward move targets $O$, and only $O$ can target $`Z_0`$. Thus the tail has the true word unless it is the origin, where it has zero. This last argument does not presume correct traces on the wrong parameter word. The full list of mutual edges consequently is the diagram, the specified loops and the detached cycles. The all-zero word has predecessor itself, successor $`Z_0`$ distinct from zero and returned by the inverse step. Apart from that source, the genuine endpoints are exactly the encoded old nonzero endpoints $`H(x)`$ with their orientations. Selecting their first $m$ input positions in $L$ also decodes the new source to zero.

With $`n=O(w+|t|)`$ coordinates including all check triples and $`J=10`$, a fixed-width record scheme costs at most

```math
2n\big(J\lceil\log_2(n+1)\rceil+2^J+\lceil\log_2(J+1)\rceil\big)
```

bits plus a length header. Fill unused slots by constants. Take the original layout at fixed $K$ with fixed-width records and width header, so the printed length determines $m$. Equivalently fix the shape before the transformation. Build the circuit and enumerate phase, gate, guard and row indices using only that shape. Evaluating a local rule on at most $`2^{10}`$ patterns per coordinate determines all fixed entries. The variable rows are pure copies. This takes polynomial time including names and placement. A sequential implementation can rescan the input once per copied position. The graph can have unbounded use of a coordinate. Neither the encoder nor this accounting follows a path or tests a global property of the old graph.

## Adverse tests and scope

A single bit of a full vertex table changes only one tail in $S$ or one head in $P$. It therefore affects at most one of the two directional counts. Equal promised answers force equal differences and hence both counts stay fixed in this particular test. In contrast a single row of a shorter table affects many vertices.

On three bits in integer order take the following proposals, with $`e\in\{0,1\}`$.

```math
\begin{aligned}
S&=(1,1,6+e,2+e,5,5,6+e,2+e),\\[0pt]
P&=(0,0,2,7,4,5,6,2).
\end{aligned}
```

The low successor bit reads just the middle bit, with rows $`1,e`$. All other tables are fixed. Flipping $e$ adds the path $`2\to7\to3`$ and removes a loop at six. The answer stays blue. The old counts go from $`(0,0)`$ to $`(1,1)`$ and both printed images have $`(4,4,8,8)`$ in (1). Their encodings differ in exactly one bit. The vertex divergence variation including the source goes from two to four. **That variation cannot be normalised under a genuine endpoint bijection**, since it counts all genuine endpoints. The red-only version is similarly obstructed by one versus three red answers. Mixed controls can give the same $`\delta`$ as a promised input and remain mixed.

[Finite replay](balance.py) tests all 3,072 source-valid pairs on two bits and their 15,872 unordered single-entry neighbours, including 1,173 opposite-promise pairs, 1,592 mixed–promised pairs and 916 mixed–mixed pairs. It also checks the shared-row example, the five controls and all 256 failure-bit and triple pairs. The incidence test uses representative prefix lengths and compares the entire signed endpoint set and crossing matching, including an additional subdivision with private interior labels. It does not enumerate the full auxiliary cube.

[Balance.lean](Balance.lean) proves the two directional counts from paired exit indicators and the rational rank and variation of the signed matching from the injective row and column maps. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`, `Classical.choice` and `Quot.sound` for all three printed declarations. The incidence proof, compiler and input-cost statements are by hand. Replay from the root using the checkout's sibling Mathlib cache or an equivalent library path.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding
python3 -B "$dir/balance.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Balance.lean")
```

I had worked on the supplied-count case and knew the detached-component test before predicting complement counts and private crossing vertices. For the trace construction compare [bit-agreement](../bit-agreement/traces.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185` and [bit-map-cost](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`. The blue initialization, colour on both halves, detached cycles and parameter placement above specify the hypotheses needed here. The result is a restriction of the promise problem to normalised crossing statistics. It supplies no cost lower bound or separator. Priority and independent review are open.
