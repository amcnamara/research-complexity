# A late interval on a genuine path

Use the [map split and row layout](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md) with locality two. A printed pair has width $m$, length $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ and source $`0^m`$. Each row has arity, two one-based name fields and a four-bit table with unused fields zero. The first vertex bit is its colour. Require $`P(0)=0`$, $`S(0)\ne 0`$, $`P(S(0))=0`$ and exactly one other endpoint in the graph of **mutual** edges. A loop contributes one edge in each direction. An isolate has no endpoint bit to certify.

We construct legal prints in polynomial time for any fixed polynomial-space language. The input is a tuple of $n$ strings of length $`n\ge 2`$, repetitions allowed, a colour $`c\in\{0,1\}`$ and an array of choices defined below. Let $`0\le a\lt 2^n`$ be the integer with the $n$ membership answers as its bits in tuple order. The printer has no advice about these answers.

The colour is always $c$ and is readable from **one specified print pin**. The answer vector is instead available from any sufficiently late **index**, or from any path **word** in a preceding long interval. A large array of independent symbols appears only near the end. These properties concern the genuine path up to and including the sink. No probe beyond a broken edge is needed.

## Permutation and delay

Use a polynomial-space deterministic machine computing the vector with persistent halting configuration. By encoding its initial contents relative to the input, the starting configuration is zero. Reserve initially zero output bits. Its next move $Q$ has polynomial-size circuits on a configuration, with the tuple as parameters. Pick a polynomial $j$ with $`2^j`$ at least the configuration count. At that time the run has halted. Define

```math
 T=3^j,\qquad q=n,\qquad L=4(T+q+1).
```

Use [Bennett's recursive simulation](https://www.math.ucsd.edu/~sbuss/CourseWeb/Math268_2013W/Bennett_Tradeoffs.pdf#page=4) in the following gate form. The base permutation on distinct registers XORs $Q$ of the first into the second. To XOR $`Q^{2^r}(U)`$ into $V$, compute the midpoint from $U$ into a fresh zero register by the recursion for $`r-1`$, run that recursion from the midpoint into $V$, then reverse the first computation. All temporary registers are restored on clean data. Thus $T$ permutations implement the desired computation on a zero workspace using $`O(j+1)`$ configuration registers. The sequence is invertible on **every** workspace, including dirty data. A gate specified by its index is easy to apply. Descend the recursion by ternary digits, recording the two register names and direction at each level, reversing order and direction for an inverse. At the leaf apply one XOR update. Polynomial work includes all indexing, arithmetic and register selection.

Call the workspace $z$. Use a phase, an index and a first bit as well. The first bit is zero except in phase $E$, where it must equal $c$. Choose the code for $`A(0,0)`$ to be zero. For every initial workspace run this cycle.

| Phase | Indices | Transition |
| --- | --- | --- |
| $A$ | $`0,\ldots,T-1`$ | Apply the indexed permutation on departure. Next is the following $A$ or $`H(0)`$. |
| $H$ | $`0,\ldots,W-1`$ | Hold the finished workspace. Next is the following $H$ or $`B(0)`$. |
| $B$ | $`0,\ldots,T-1`$ | Apply the inverse sequence on departure. Next is the following $B$ or $`E(0)`$. |
| $E$ | $`0,\ldots,q-1`$ | Hold the restored workspace. Next is the following $E$ or $`A(0)`$. |

In $H$ the validity bound $W$ is $`(\mathrm{value}(z)+1)L`$, reading the designated finished output field even on dirty data. This is also how the predecessor of $`B(0)`$ finds the last $H$. Thus every well-formed state belongs to just one such cycle. The inverse at every other boundary follows from the phase and inverse operations. Every malformed state is fixed in both directions. Denote the resulting permutation by $F$. Arithmetic uses $`O(j+n)`$ bits, so $F$, its inverse and the predicates have polynomial circuits of fixed layout for each length.

Cut only the move into zero. Equivalently use forward proposal $F$, backward proposal $`F^{-1}`$ and flags $`D^+(x)=[F(x)\ne0]`$ and $`D^-(x)=[x\ne0]`$. Enabled moves are inverses, the only source is zero and the only sink is $`E(q-1,0)`$. On this path $`W=(a+1)L`$. The computation has been erased at the sink.

## Locality two with exact stretch

Here are the details of the [two-input trace construction](https://github.com/amcnamara/research-complexity/blob/ac81f0bd320c741d73f37078f42ad467de25d822/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/transfer.md#3-two-input-records) needed for arbitrary polynomial depth. The test and re-evaluation method are from [Lee, ``3–4](https://zenodo.org/records/25293698/files/Main.pdf#page=9). This version also works for any polynomial circuit graph with partial inverse moves, a known zero source and no incoming move there. Isolates can simply disable both moves.

Take a joint fan-in-two circuit for the proposals and flags, the nonzero predicate $p$, and the $q$ pulses $`[E(j)]`$, meaning a legal state of phase $E$ at index $j$. End each pulse in a unary copy. Include one unary table $`J(x)=c\land x_1`$, with the same live name for both colours. Inessential live names are permitted. Shift each gate by its value at zero, adjusting the input signs accordingly. This costs one evaluation by the printer. All shifted gates preserve zero. The primary bits are unchanged, and the true values are designated shifted bits with fixed optional inversions. Write $D$ for depth, $Z$ for the shifted trace, $`Z_j`$ for levels up to $j$, including primary bits at level zero. $`Z_{-1}`$ is empty. Each slot has its own activity and data. Here are the intended records with just one activity high and all other slots empty.

* $U$ has no data.
* $`C(x)`$ stores $`Z(x)`$ and tag $`b=[x=0]`$.
* $`L_j(x)`$ stores $`Z(x),Z_j(Fx)`$ for enabled forward moves.
* $`M_j(y)`$ stores $`Z_j(F^{-1}y),Z(y)`$ for enabled backward moves.

Both lists range over $`-1\le j\le D`$. For a partial inverse graph substitute its proposals for $F$ and $`F^{-1}`$ here and below. All rules read the old state. Write $`u_I`$ for slot $I$'s activity.

For each pair of activities both high, data bit high in an inactive slot (including the tag), active $L$ without the forward flag on the left, or active $M$ without the backward flag on the right, use a separate forbidden-event bit function $f$ of at most two coordinates. Allocate a triple with both maps updating it by

```math
 (y,u,v)\longmapsto (f,y\land\neg v,u).
```

A round trip restores a triple only when both tests vanish and both triples are zero. These tests run even on arbitrary malformed strings.

Re-evaluation means copying each primary and applying each shifted gate to parents in the corresponding sending trace. It works for level changes by one. When a primary is supplied by a proposal instead, AND its true bit with the sending activity. Inactive, empty slots then contribute zero.

1. In $S$, set the new $U$ activity to zero, the $C$ activity to $`u_U\lor u_{M_{-1}}`$ and the tag to $`u_U`$. Re-evaluate $C$ from the full trace of $`M_{-1}`$. In $P$, set the new $U$ activity to $`u_U\lor b`$, the $C$ activity to $`u_{L_{-1}}`$ and the tag to $`u_{L_{-1}}\land\neg p(L_{-1})`$. Re-evaluate $C$ from the full trace of $`L_{-1}`$.
2. Launch $`L_{-1}`$ from $C$ in $S$ and $`M_{-1}`$ from $C$ in $P$. AND each of the activity and trace bits separately with the corresponding true flag. No tag travels.
3. In $S$ go up the $L$ list, across to $`M_D`$, down the $M$ list. In $P$ reverse the order. Within a list pass activity and re-evaluate both traces. Supply all partial primary bits from the proposal of the full trace, including when the partial trace becomes full.
4. Across the middle pass activity and re-evaluate both traces. In $S$ copy left primaries and supply right primaries from the left forward proposal. In $P$ copy right primaries and supply left primaries from the right backward proposal.

Every destination row has at most two names. Coincident names can be identified in the table. No wire from the previous step needs combinational evaluation before a row reads it.

**Full graph check.** Before translating the source, the inactive zero vector has only its loop. Every other mutual pair has exactly one active slot at each end by the triple tests. A disabled launch into the inactive vector cannot be mutual. At $U$ the successor is exactly $`C(0)`$ and the predecessor proposal is $U$. At a launch, copying and reverse re-evaluation of the full trace force its exact value by induction on levels. The same argument applies when the launch direction is backward. The tag equals the origin test at a forward launch and is zero for an arrival from $M$, where the incoming move is enabled. Within a list the two full traces share primaries. Re-evaluation in both directions forces correctness simultaneously by level, then fixes the partial primary bits and both partial traces. At the middle, one direction identifies the left primaries and the other identifies the right primaries. Induction fixes all gates. The remaining equations require precisely an enabled mutual move. Conversely each indicated pair passes both maps and all tests. Since enabled moves are inverses, every legal intermediate slot has both neighbours, including on components disjoint from zero.

Conjugate both maps by flipping the $U$ activity. The source becomes zero with predecessor proposal zero. Place the first primary of $C$ first in the physical order, so every other endpoint keeps its colour. In the $C$ row for $J$ in $S$, the table entry on input one is exactly $c$. Neither input nor output of this row is shifted or conjugated. The width $K$ so far is polynomial, with $`O((D+1)|Z|+(D+1)^2)`$ coordinates including all triples. Every macro edge stretches to exactly $`R=2D+5`$ edges, with one additional initial edge from $U$.

## Copying the late symbols

Take $`M=K^2`$ fresh coordinates, so $`m=K+M`$. Given $`\theta\in\{0,\ldots,q-1\}^M`$, copy into coordinate $r$ **both** the $S$ and $P$ rows writing the $C$ pulse with index $`\theta_r`$, using the original names. No row reads a copy. For core word $x$, let $`w(x)`$ denote its chosen $C$ bits. The maps act by appending $`w(Sx)`$ and $`w(Px)`$, respectively, to the core proposals. Consequently every mutual pair is the unique extension of a core mutual pair with the right copies on both ends. All other strings are isolated. The source has zero copies. Both colour choices still give unique promised instances.

Use $t$ for the sink index and $`h,e,s`$ for the first principal $H,B,E$ positions respectively. Counting the moves gives

```math
\begin{aligned}
 h&=1+RT,& e&=h+(a+1)RL,\\[0pt]
 s&=e+RT,& t&=e+R(T+q-1).
\end{aligned}
```

Three consequences hold simultaneously for each tuple and either colour.

* The path prefix strictly before $s$ is independent of $`\theta`$. The last $q$ principal words, at $`s,s+R,\ldots,t`$, determine all of $`\theta`$ through their copies. No pulse is high at the origin, so its shift is zero. Since $`q=n`$ and $K$ is polynomial in $n$ with $`K\ge n`$, $`M\log_2 q=\Theta(N)`$.
* For $`e\le i\le t`$ the index gives $`a=\lfloor(i-h)/(RL)\rfloor-1`$ since $`T+q-1\lt L`$.
* For $`h\le k\le e`$ the genuine word has the answer field in the full primary trace. Use $C$, the left full trace of $L$ or the right full trace of $M$ according to activity. Even on entry into $`B(0)`$ these data have yet to be reversed.

Here $K$ denotes the core width only, and the locality remains two throughout. Width, layout, $h$ and $R$ can be fixed at each length by keeping the circuit shape fixed while varying literal bits, with no simplification dependent on the tuple. Printing all names and tables, including multiplexing among the $q$ pulse rows, takes polynomially many physical gates. The printer never computes $e$, $s$ or $t$ from the tuple.
