# Normalising the crossing counts by subdivision alone

**Candidate for the [structure obligation](../../../../../../OBLIGATIONS.md).** Fix the input locality $`K\ge1`$ and the [mutual-edge convention](../../../../../../CONTROL.md). There is one deterministic polynomial printed projection into locality **two** that gives exactly a subdivision of the entire old mutual graph, plus isolated words. The old source maps to zero. Every embedded old label retains its colour and both incidence flags. Each old edge gets a directed path with private interior, with the usual closed path for a loop. No other edge occurs. In particular acyclic inputs remain acyclic.

For old width $m$, put $`h=2^{m-1}`$, $`k=\min(K,m-1)`$, $`s=h/2^k`$ and $`D_*=h-s`$. Write $`a,d`$ for the numbers of blue-to-red and red-to-blue edges, $`\delta=a-d`$. On **every** source-valid description, including mixed ones, the new counts are

```math
(a',d')=(D_*+\delta,D_*). \qquad (1)
```

All crossings are a matching even ignoring direction. Thus the signed blue-by-red matrix has entrywise absolute sum and rational rank $`2D_*+\delta`$. On promise $`\delta`$ equals the common answer bit. No answer, count, endpoint, witness or selection of a component is supplied. The construction uses the guaranteed existence of the edge out of zero.

The first edge has stretch $`O_K(2^m)`$ and every other edge has stretch $`O_K(\log(m+1))`$. The output width is $`O_K(m^2\log(m+1))`$ and the explicit print uses $`O_K(m^2\log^2(m+1))`$ bits, including wiring. In the fixed-width input format each old description bit has one distinct positive copy. The [stretch lower bound and affine comparison](stretch.md) show the best possible worst-case order of stretch already at old locality two, and optimality of (1) on the promised sides among affine count rules on the full domain.

## 1. Put all corrections on one edge

Colour is the first bit, blue zero. Select $k$ distinct suffix positions containing every suffix position named by the first output of $P$. Use the following fixed rule to fill any shortage. Take the named suffix positions in order, remove repetitions, then append the first $k$ suffix positions, again skipping repetitions, and truncate to $k$ positions. This selection is computed inside a circuit from the description, never used to choose the printer's wiring.

The blue labels with zeros at all selected positions form a subcube of size $s$. Each has $`P(x)_1=0`$ because $`P(0)=0`$. In particular no red-to-blue edge ends there. For each blue label $x$, define a bit

```math
r(x)=[x\ \text{outside the subcube}]
\land \neg\big([P(x)_1=1]\land [S(P(x))=x]\big).
```

There are exactly $`D_*-d`$ ones. Insert into the beginning of the first edge a blue passage with an excursion to red and back for each one. The underlying order will be a single chain through **all** the blue labels, including the zeros of $r$. This adds $`D_*-d`$ crossings in each direction. Preserve the old crossings on the rest of the subdivision, giving (1). Locality and disjointness of the crossing vertices still need proof.

Computing one whole trace sequentially for each blue label would multiply the stretch by the trace cost. Instead, let $B$ be the smallest power of two at least $`\lceil\log_2(m+1)\rceil`$. It divides $h$, since $`1\le B\le h`$ and both are powers of two. Put $`M=h/B`$. Partition the blue labels, in numeric order starting from zero, into $M$ blocks of $B$ consecutive labels. A block is named by its high suffix bits, possibly none. Compute all $B$ bits for a block in parallel and expose them one by one. We describe the graph defining these operations, with no iteration over the blocks in the printer.

## 2. The block and old labels

Use a tag and an $m$-bit field. Write $`X(x)`$ for the old tag carrying any $x$ and $`J(z)`$ for the other tag carrying a block number $`0\le z\lt M`$ with unused high bits zero. The latter restriction is checked. The first block label $`J(0)`$ is fixed. Consider the following partial arrows.

```math
\begin{aligned}
J(0)&\to J(1)\to\cdots\to J(M-1)\to X(0),\\[0pt]
X(x)&\to X(y)\quad\text{exactly when }S(x)=y,\ P(y)=x.
\end{aligned}
```

When $`M=1`$ there is just the block arrow to $`X(0)`$. No old edge can enter zero because $`P(0)=0`$ but $`S(0)\ne0`$. The new predecessor of $`X(0)`$ is therefore unambiguous. Labels $J$ are blue. The colour of $`X(x)`$ is $`x_1`$.

Use a fixed acyclic circuit with binary gates and levels $`1,\ldots,w`$ to form a trace $`A(v)`$ of any such label $v$. Level one is the primary label. The old description $t$ is an external parameter. The trace includes

- the two partial moves and their enable bits $`o,i`$ on this list, using a fixed default label at a missing port,
- the legal-label test, a first-block flag, the colour, and
- the $B$ bits $`r(zB+\ell)`$ for $`0\le\ell\lt B`$ on a block, using fixed defaults for the other tag.

Here $`o(X(x))=[P(S(x))=x]`$ and $`i(X(x))=[S(P(x))=x]\lor[x=0]`$. At blocks use $`o=1`$ and $`i=[z\ne0]`$. Both moves include the tag and distinguish the last block and zero cases. On their enabled domains they are inverses. The first block has no predecessor **in this list**.

For a size bound, take padded old records with a fixed number of name and table fields at fixed $K$, including explicit arity if variable. Each old map evaluation uses $`O_K(m^2)`$ gates and depth $`O_K(\log(m+1))`$. For each of $`O_K(m)`$ argument fields a balanced multiplexer selects a label bit from its name, followed by a bounded table lookup. Padding and arity are interpreted by the circuit. Compose a constant number of evaluations per circuit copy. The name selection for the subcube inspects at most $2K$ candidates, using binary equality tests and bounded selection, then selects the indicated bits of each blue label. Comparisons and increment or decrement of block numbers fit the same depth by balanced prefix tests for carries. All wires can be enumerated from the shape. Thus with $R$ trace bits,

```math
w=O_K(\log(m+1)),\qquad R=O_K(Bm^2).
```

Fixed old wiring permits $`R=O_K(Bm)`$ using the old names directly. A layer can have many gates. Its **entire** update takes one step below.

## 3. A diagram with bounded-input tests and moves

This stage specifies data words, their individual failure indicators, and two **flagged** moves. It does not declare any edge merely because two default proposals agree. Only after the next stage will we have two ordinary printed maps on the entire cube.

Use a separate primary colour bit, a constant-size phase, two trace arrays, a unary clock of length $w$, a $B$-bit row and a $B$-bit unary cursor. All unmentioned fields must be zero. Use different phases for $`O,Z,H,F,G,A,E`$ and reserve the all-zero word for $O$. The $A$ phase below is distinguished by its index from the trace function $`A(v)`$. A clock or cursor of value $j$ is $`1^j`$ followed by zeros. A partial trace $`A_j(v)`$ keeps levels through $j$ and sets the rest to zero. In particular $`A_0(v)`$ is blank.

**Prefix and hubs.** Start with

```math
O\to Z_0\to\cdots\to Z_w\to H(J(0)).
```

All are blue. A $`Z_j`$ holds $`A_j(J(0))`$ on the left and clock $j$. A hub $`H(v)`$ holds the full left trace $`A(v)`$, with the colour of $v$. Every enabled arrow $`v\to v'`$ from Section 2 has the following path, subject to the insertion below for a block tail.

```math
 H(v)\to F_0(v)\to\cdots\to F_w(v)\to
 G_w(v')\to\cdots\to G_0(v')\to H(v').
```

An $`F_j(v)`$ has left trace $`A(v)`$ with $`o(v)=1`$, right trace $`A_j(v')`$, clock $j$ and colour of $v$. A $`G_j(v')`$ has right trace $`A(v')`$ with $`i(v')=1`$, left trace $`A_j(v)`$, clock $j$ and colour of $`v'`$. The partial primaries are prescribed by the move on the full side. At the middle the two arrays agree across the switch by the inverse property. Requiring the appropriate flag even at an empty partial trace excludes half-paths on missing ports.

**Insertion at every block.** For $`v=J(z)`$ replace the step from $`H(v)`$ to $`F_0(v)`$ by

```math
H(v)\to A_0\to E_0\to A_1\to\cdots\to E_{B-1}\to A_B\to F_0(v).
```

Each inserted word retains the full left trace and has zero clock and blank right array. Write $`r_\ell=r(zB+\ell)`$. At cursor $j$, the row $b$ and colour are prescribed by

```math
 b_\ell=r_{(j+\ell)\bmod B},\qquad
 c(A_j)=0,\qquad c(E_j)=b_0 .
```

Require a block tag and rule out $`E_B`$. The $B$-bit row at the last $`A_B`$ equals the original row again. Thus the two entry moves into the insertion, one in either direction, can simply load the $B$ corresponding full-trace wires. The exit moves erase the row and cursor. On $`A_j\to E_j`$ read $`b_0`$ for colour. On $`E_j\to A_{j+1}`$ rotate left by one and advance the cursor. In reverse from $`A_{j+1}`$ rotate right, decrease the cursor and use the **old last bit** $`b_{B-1}`$ for colour. The reverse move from $`E_j`$ to $`A_j`$ just clears the colour. At both boundary phases use the appropriate empty or full cursor test. This works at $`B=1`$, when the rotation is the identity.

**Bounded tests.** Use individual failures for phase legality, clock and cursor shape, each required zero, primary validity, colour and flags. Check full traces by local gate equations with the label free and all gates above it forced. Check partial traces one position at a time, zero if absent, the prescribed label bit or gate equation if present. Induction on level gives exactly the stated traces. No independent copy of a partial label may be guessed. For the rotation check take cursor sentinels $`u_0=1,u_{B+1}=0`$. For every $`j=0,\ldots,B`$ and every $`\ell`$ require the row equation at that fixed pair of indices if $`u_j=1,u_{j+1}=0`$ and the phase is $A$ or $E$. There are $`O(B^2)`$ tests, each reading a constant number of bits. This tests the whole row, including the portion still to be used. It needs no variable-address lookup in a single test.

**Bounded moves.** Grow a prefix by shifting the unary clock with a leading one. Write each present destination position using the old parents, or its prescribed primary. Use zero for an absent position. All required parents of a newly written level are present already. Shrink by shifting the clock with a trailing zero and masking each old position by the new presence bit. The presence test at level $j$ therefore uses just clock position $`j-1`$ for growth or $`j+1`$ for shrinkage, with the boundary constants. Retain a full register. At $`G_0\to H`$ transfer right to left and clear right, and do the inverse transfer when entering $`G_0`$ backwards. At $`Z_w\to H`$ retain left and clear the clock, and use the first-block flag to reverse this move. At the middle retain both registers and change phase and colour. At block boundaries use the rules above.

Use flags $`1,0`$ at $O$, $`o,i\lor[v=J(0)]`$ at $`H(v)`$, and $`1,1`$ at other legal words. A disabled move has output $O$. In particular a hub with both ports absent stays isolated in the flagged relation. All rules extend to total functions on bit strings by fixed choices on unused cases. Each output coordinate branches on a constant number of phase bits, end bits and flags. In each case the destination bit uses only a fixed number of old positions, including at most two parents per particular gate update. The union over the fixed list of cases is bounded independently of $m$. There are $`O(R+w+B^2)`$ data bits and individual tests in total. No output reads a conjunction of those tests.

Every enabled forward move on legal data reaches legal data with the specified backward move. Conversely the same is true backwards, by the exact prefixes, the enabled full-side ports and the two rotations. Different blocks have different full traces, and both the phase and cursor are fixed at each step. Thus each legal interior word occurs on exactly its specified path. Each original label, including every old isolate, has its own hub.

## 4. Two printed maps

Use the [two-input construction with the nonempty test](occupancy.md) on the data words of Section 3. Here is why its resource and initial-value hypotheses apply.

Take one bounded-depth binary circuit on the data word for the individual failures, both moves and flags, and the XOR differences between the primary colour and the two proposed colours. Every output rule above has bounded support. The possibly deep old evaluations belong to the **stored** traces inside the diagram. Only their gate equations and individual updates occur in this circuit. Take $p$ to test a nonorigin phase. Supply each external bit through $`p\land t_i`$. At $O$ the only enabled move is to $`Z_0`$ with a blank register, both proposed colours are blue, and all tests pass regardless of $t$. Thus **every** gate offset at $O$ is fixed from the input shape. There is no need to evaluate an old proposal in the printer.

For circuit depth $`D=O_K(1)`$ the occupancy construction uses $`T=2D+5`$ ordinary locations. Its mutual edges are exactly the edge from the new initial $U$ to $`C(O)`$ and the $T$-step paths for the flagged moves. In particular both the old at-most-one checks and the new nonempty check apply. At any proposed mutual pair, failure on either side rejects the pair, the two shifted registers are forced level by level, the parameters and colours are forced and the interval fields have a unique extension. There is no empty loop and no other pair involving an illegal word. The fixed source mask gives $`P'(0)=0`$, $`S'(0)\ne0`$ and $`P'(S'(0))=0`$.

**Embedding.** Use $U$ after the mask for old zero and $`C(H(X(x)))`$ for every $`x\ne0`$. The former is followed by the prefix, the whole chain of blocks, and $`C(H(X(0)))`$, before continuing along the old first edge. All those words are private interior of **that edge**, which exists by source validity. The copy $`C(H(X(0)))`$ now has both ports. No old edge enters zero. Each other arrow follows its own displayed path between embedded labels. This gives the exact graph assertion, including loops, disconnected paths and cycles, and isolates. On the embedding, projecting the old primary label bits in the hub's left trace inside $C$ decodes each $x$ and gives zero at the source. All endpoint signs and colours are preserved.

**Counts.** Along each old move only the full switch can change colour. Within a block only $`A_j\to E_j\to A_{j+1}`$ can change it, with one of each sign exactly when $`r_j=1`$. Every other new move is blue-to-blue or retains its colour. The two-input construction realizes each changing move by one crossing at its own private middle. Even the two sides of a single red excursion therefore have disjoint crossing vertices. This proves (1) and the matching assertion. The signed matrix has one unit sign per crossing in distinct rows and columns, proving the variation and rank claims.

## 5. Exact stretch and cost

A normal label arrow has $`2w+3`$ steps before the two-input construction. A block arrow has $`2w+4+2B`$. The prefix has $`w+2`$ steps. Hence the lengths of the paths for each old edge are

```math
\begin{aligned}
L_{\mathrm{ordinary}}&=T(2w+3),\\[0pt]
L_{\mathrm{first}}&=1+T\big(w+2+M(2w+4+2B)+2w+3\big).
\end{aligned}
```

Since $`w=O_K(B)`$ and $`MB=h`$, these have the stated orders. No duration depends on which pulses fire. In fact the worst stretch is $`\Theta_K(2^m)`$ for **every fixed $`K\ge1`$**. Here is an improvement to the [short input comparison](stretch.md) that includes unary inputs. On the two high bits $`(c,d)`$ use $`S(c,d)=(\neg c,c)`$ and $`P(c,d)=(d,0)`$, copying any suffix. These proposals still give exactly the mutual path $`00\to10\to01`$ per suffix and isolate $11$. Each output reads at most one argument. With the same names and constant tables one can instead have a single blue edge by making all successors the word beginning $01$ with zero suffix and all predecessors zero. The packing argument therefore forces stretch at least $`2^m-1`$ for every $`m\ge2`$ even here.

A bounded number of copies of the shallow circuit, its guard triples, the interval fields and $t$ take $`n=O_K(R+w+B^2+|t|)`$ positions. With a fixed number of bits per name and two distinct names per row, the output costs $`2n(2\lceil\log_2 n\rceil+4)`$ bits plus a width header. Fold repeated fixed arguments and use reset dummies as needed. The width can be padded to a strictly increasing bound by coordinates set to zero by both maps. Such coordinates must vanish at **both** ends of any incidence. At fixed wiring the reduced trace cost gives $`O_K(m\log(m+1))`$ vertex bits and $`O_K(m\log^2(m+1))`$ printed bits.

For variable wiring take the entire old printout as $t$, even allowing a redundant length field with the width given by the shape. Use one successor table per parameter output with just its $00$ row on the two reset bits equal to that old bit, all other rows zero. The marker-controlled predecessor copy and the final source mask use fixed tables as in [occupancy.md](occupancy.md). Thus every variable printed bit is a positive copy at a distinct position. Every other printed bit, including each output name, is determined by the shape. The printer enumerates levels of the Boolean templates, individual tests, constant-size rules and their addresses, in polynomial time. It never enumerates the $M$ blocks or selects an answer. The locality bound concerns arguments per output coordinate. There is no bound of two on the number of uses of a vertex coordinate.

## 6. Verification and scope

[blocks.py](blocks.py) checks the complete **legal diagram** with representative trace depths and subdivision lengths. Starting at each old edge, it checks the designated head, the exact length, the absence of reused interior words and the exhaustion of all edges. It checks isolated words in the diagram, endpoint flags, both counts and the matching. Cases include the two width-one pairs, all 3,072 source-valid width-two pairs (336 mixed), the five sprint controls with an isolate the unary comparison pairs at widths two through nine and 63 other synthetic examples through width nine (23 mixed). It independently checks every one of 16,672 combinations of block bits, cursor, row, phase and colour for block sizes one, two and four. It does not enumerate the full printed cube. The [occupancy replay](occupancy.md) checks actual two-name tables of small interfaces separately.

[Pulses.lean](Pulses.lean) proves the forward and backward rotations, wrap, selected bits and the correction count in each direction for any list where a red arrival implies eligibility. That implication is the subcube property in Section 1. On Lean 4.19.0, `wrap` and `head` use `propext`. The other four printed declarations use `propext` and `Quot.sound`. The [interval](Occupancy.lean) and [packing](Stretch.lean) lemmas have their own coverage notes. The large template, its alignment with the two-input registers, incidence classification and complexity accounting are by hand.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-no-detours
python3 -B "$dir/blocks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Pulses.lean")
```

The structural consequence is that even excluding **all** added cycles and all other new components with incidences leaves the forced-bit problem on the image under a polynomial projection. The projection can be substituted into a separator on that image, including one restricted further to acyclic inputs when the old domain is acyclic. This does not reduce general instances to acyclic ones. A bit query costs at most one old bit query, and composition adds no gates with constants and free fan-out. The stretch lower bound concerns the encoding operation only. There is no reason here that an unrestricted separator must traverse the stretched path or even compute a crossing count.
