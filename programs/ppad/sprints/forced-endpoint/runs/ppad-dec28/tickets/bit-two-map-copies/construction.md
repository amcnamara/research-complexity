# Exact subdivision with a linear number of vertex bits

**Candidate for [structure](../../../../../../OBLIGATIONS.md).** Use [mutual directed edges](../../../../../../CONTROL.md) on $m$ bits, valid source zero and locality two. Take fixed record positions with binary names including variable wiring. At most two arguments are effective. As usual, fill unused name slots by legal names, using arity bits or repeated table values to ignore them. Use the first bit for colour, blue zero. Write $`a,d`$ for blue-to-red and red-to-blue counts and $`\delta=a-d`$. There is a uniform printed projection to locality two with

```math
 \begin{aligned}
 n&=O(m),&N&=O(m\log(m+1)),\\[0pt]
 (a',d')&=(2^{m-1}+\delta,\ 2^{m-1}),&
 \max_e \mathrm{stretch}(e)&=O(2^m).
 \end{aligned}
```

Every output position is a constant or a positive copy. Each input position occurs **at most once in each output map**. The graph is exactly a directed subdivision plus isolates. It preserves zero, all embedded colours and both incidence flags, and its crossings form a matching even without orientation. This works also off the common-colour promise and does not need a count or a distinguished answer. The choice of offset is part of the construction. [A variant](offset.md) achieves the smaller offset of [the earlier wider construction](../bit-no-detours/construction.md).

We first specify a graph with a fixed number of types of labels. We give the physical implementation in Sections 4–6. It is important to account for the validity test on **each** intermediate word. An instruction to follow an arbitrary long computation with no local check of its intermediate states would not suffice.

## 1. What a label can use

Use the two operand banks of [the compiler](compiler.md). Each bank has a predecessor word and a successor word in that order. For $`Q=(u,v)`$ the replies are the arrays of paired argument bits $`R(Q)=(D_P(u),D_S(v))`$. With the printed tables available separately one obtains $`P(u),S(v)`$ in bounded depth after the reads. Inactive operands are zero. All labels have a fixed type, $`O(m)`$ bits of fields and fixed defaults on unused fields.

Allow binary circuits of $`O(m)`$ size and $`O(\log(m+1))`$ depth for checking the label, generating its two neighbours and testing its ports. Each circuit has the **current** two replies, the label and the old tables as input. It cannot read names as bits or evaluate the replies of a third operand. A missing port has a fixed default. In the relation on legal labels all enabled moves must have their inverse. The following instructions will underlie our labels.

1. Change ordinary data or type with no change of operands.
2. Introduce a new value in one blank operand word, determined from the old record and replies. This is a **load** on the first bank. In a **refinement** replace a word by a finer value whose AND with the complement of the corresponding stationary word gives the old word. In both operations the data outside the changed operand are retained, apart from fixed changes of type. The second bank stays fixed. The wordwise version of the [compiler relation](compiler.md#1-diagram-interface) follows immediately by leaving all indicators for changing the other word off, requiring equality there, and using its ordinary transport. Each physical reply position belongs to one known word.
3. Exchange the banks by three XORs. On input $`A,B`$ replace the first by $`A\oplus B`$, the second by $`B\oplus(A\oplus B)=A`$ and the first by $`(A\oplus B)\oplus A=B`$. They use the forward, backward, forward versions of the compiler relation respectively, since XOR is its own inverse. Thus a load or refinement on either bank is possible by conjugation. Its directed reverse is also possible by exchanging the banks and using the reversed instruction. Keep the logical roles fixed by the intermediate types.

More precisely, a loading sequence is a chain with distinct intermediate types and one state at each type per admissible parameter. In a load the old word is recovered as zero, in a refinement by masking, and in an XOR by undoing the XOR. The **old replies** are recovered at the same time by applying the same pointwise operations to the new replies. Thus a test on a finer record can reconstruct the earlier one, check its admissibility, and check the update to the current operands. It can do this through a constant number of instructions. Conversely the earlier record can give the later label **without its new replies**. Where a sequence is used in reverse the parameterisation is still by this same chain. For a swap the intermediate image is tested by undoing the operations. This proves exact image tests and both neighbour rules without a record of the path history. A step changing data fields beyond the specified instructions is treated separately with fixed operands.

## 2. Hubs and the subdivision of an old edge

Give every old $x$ a hub carrying $x$ and the pair of operands

```math
              I(x)=(x,P(x)),\qquad O(x)=(S(x),x).
```

Check these equations by the direct replies and tables. The incoming and outgoing old port conditions are respectively $`S(P(x))=x`$ and $`P(S(x))=x`$. Each comparison takes a linear number of gates and logarithmic depth. Give zero one extra incoming port in place of its absent old one. Indeed $`P(0)=0`$ and $`S(0)\ne0`$ rule out an old incidence entering zero. The extra port is for the initial passage below. Hubs have their old colours.

For each old edge $`x\to y`$ the common operand $`E=O(x)=I(y)=(y,x)`$ by itself verifies $`S(x)=y`$ and $`P(y)=x`$. Use the following path.

- From the hub of $x$ drop $`I(x)`$, keeping $E$. This reverses the unique loading sequence from $E$ which first loads $x$ in the predecessor word and then $`P(x)`$ in the successor word. The latter is available after the first load. The data determining $`x,y`$ are already in $E$. At the hub only use the outgoing port when enabled.
- With just $E$ and a blank bank use distinct labels before and after the colour change from the colour of $x$ to that of $y$. Use swaps as needed for a fixed order. Now provide a start and a return label, each of colour $y$. If $x$ is red and $y$ blue, insert the interval specified in Section 3 between these labels. Otherwise connect them directly.
- Keeping $E$, build $`O(y)`$ by loading $y$ in its successor word and then $`S(y)`$ in its predecessor word. End at the hub of $y$ by its incoming port. The head is nonzero.

Outside the hubs every retained common operand verifies the **whole edge**. In particular there are no partial steps on an unsuccessful proposal. The field distinguishing the stages is separate even on a loop. All old isolates have their own hubs. At the extra arrival into zero, build $`I(0),O(0)`$ from two blank banks by the same two loads per pair. This special sequence has its own type, the sole parameter zero, and ends at the hub by its extra port.

## 3. A passage through the blocks, cut at the hits

Use [the selector groups and notation](groups.md). Write $`h=2^{m-1}`$. For each of the $`h/B`$ block indices there is a blue entrance and exit, initially with blank banks. Connect successive blocks in index order. The last exit leads to the special arrival from Section 2. Put a fixed blue beginning with blank banks before the first block. For each block obtain its coarse operands $`A=(H,P(H)\land\neg J)`$ and $`B_0=(U,J)`$ in the following order.

1. Generate the group mask $U$ and high word $H$ from the index. Load $U$, then the OR word $J$ of its predecessor replies, producing $`B_0`$.
2. Load $H$ and then $`P(H)\land\neg J`$ in the other bank. At the block exit reverse the sequence.

At a veto do **one passage of $B$ blue-red-blue pulses** with those same coarse operands. With an open block use the following directed paths. The exit choice in reverse uses the same veto bit. These choices are made by the labelled graph, never by the projection layout.

### Open blocks

Order the $B$ blue words of the block by their free bits. Use two blue labels $`G_i^+,G_i^-`$ at each gap $`0\le i\le B`$, carrying the block index, the indicated gap and the coarse operands. The entrance with its completed operands goes to $`G_0^+`$ and $`G_0^-`$ goes to the exit sequence. Turn $`G_B^+\to G_B^-`$ at the far end.

For word $x$ at position $i$ with $`0\le i\lt B`$, give four blue ports $`L_i^+,L_i^-,R_i^+,R_i^-`$ the **fine** operands $`V=(x,P(x))`$ and $`B_0`$. The following arrows denote tagged paths.

```math
 \begin{aligned}
 G_i^+&\to L_i^+,& L_i^-&\to G_i^-,\\[0pt]
 R_i^+&\to G_{i+1}^+,&G_{i+1}^-&\to R_i^- .
 \end{aligned}
```

On the left and right use the corresponding gap rule to determine $i$. To go from coarse to fine first refine $H$ to $x$, then the masked predecessor word to $`P(x)`$ using the current predecessor replies. Both refinements are valid by [identity (1)](groups.md#an-inexpensive-test-for-an-entire-block). Reverse for fine to coarse. The coarse test, including openness, is recoverable everywhere. This is essential even between the two refinements. Each complete fine label also checks $x$ against the block and index and checks its predecessor word directly.

Now take exactly one of two branches based on $`P(x)`$ being red and $`S(P(x))=x`$, using the fine replies.

- At a miss connect $`L_i^+`$ through a red label to $`R_i^+`$ and connect $`R_i^-`$ directly to $`L_i^-`$. This makes one pulse.
- At a hit turn $`L_i^+\to L_i^-`$. The old edge $`P(x)\to x`$ has common operand **exactly** $V$. From its blue start label build $`B_0`$ while keeping $V$, and enter $`R_i^+`$. Go from $`R_i^-`$ to its return label by reversing that build. The index and position are decoded from $x$ by the group swap. At every stage of the build, the hit is checked by $V$ alone, and guarantees the block is open.

No state carries the identity of a starting hit through a variable number of steps. On the outward passage one crosses a miss or turns at the next hit or the far end. The return passage crosses precisely those misses backwards and exits at the starting boundary. Equivalently number the gaps by how many earlier hits there are. Equal numbers form one consecutive interval. Number zero belongs to the entrance and each later number to its preceding hit. Every gap belongs to exactly one interval, even for consecutive hits or for a hit at the last position. The four ports of a hit split between the ending and starting intervals. This partitions all these steps into the promised insertions. In particular the two directions do not form a detached cycle.

All label tests and move rules here fit Section 1. They use type and range tests, a fixed number of gathers **already in the two replies**, table applications, pointwise operations, the group conversion, index arithmetic, logical reductions and constant-depth selections between the fixed types. The visits are roles of labels in one circuit template. There is no copy of that circuit per index. The only unbounded repetition of a fixed instruction within a vetoed block will use the separate cursor implementation below.

## 4. Giving a change of operands a local proof

Here and in the next section we reduce to the exact bounded-input interface of [the compiler](compiler.md#1-diagram-interface). The details avoid assuming that a declaration of a new lookup can simply appear where its value is still unavailable.

Split each instruction which changes a bank into three arrows, inserting two special labels. Describe the operation first in the direction of a load, refinement or forward XOR, reversing the whole description and exchanging bank roles if necessary. Use the following common payload $z$ on the special labels.

- Keep the label before the operation, both **declared** reply arrays at that label, and the specified operation type. They determine the target label and its operands **without the new replies**. Use a circuit to validate that old label and departure with those declarations, and generate both boundary labels including their operands. Include the instruction tag and require the specified type of departure. Any redundant data are checked.
- On the first special label take the old operands. Require both declared arrays equal to actual replies. On the second use the generated operands and check the same declarations by recovering the old replies. For an unchanged word compare directly. For a load require old zeros and leave the new replies free of direct comparisons. For a refinement require old zero where the stationary reply is one and compare to the new bit elsewhere. For XOR require the new reply equal to the declared XOR. In every case compare the stationary declaration to its actual reply. Use the direct comparison indicators of the compiler. Conditions involving only the declarations can go into the common circuit.

The common circuit has **no live read**. Its stored trace is identical on both special labels. It computes the flags, marks, operand words and direct requirements needed for either side. The only change of operands is the middle arrow. Across it keep the payload and trace, select the other side's fields, and use the corresponding compiler mark. Requests there are zero. The two outer arrows have fixed operands along each arrow. To enter the first special label from the old one, supply the old replies from the live reads. To enter the second from the new boundary in reverse, reconstruct the earlier data from the new label and its replies by the inverse rule of Section 1. Each special label generates its ordinary neighbour from the common circuit.

For an actual operation both sets of comparisons hold by the pointwise identities. Conversely passing the comparisons on **either** side implies that all declarations in the payload are true for the old operands. Thus the checked departure exists and the other side is valid too. The checks fix a unique payload for either incident boundary with the stated port. In particular the special labels cannot create a separate path on a false claim about a masked value. This reasoning applies also when the instruction is used in reverse. The inserted labels keep the same colour as the instruction, which is always monochromatic.

## 5. Turning the remaining circuits into bounded-input moves

We detail the depth cost. Use the [prefix construction](../bit-no-detours/construction.md#3-a-diagram-with-bounded-input-tests-and-moves) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a` with the following conventions. Include in a trace the primary record at level one, then the circuit wires in binary levels through $`w=O(\log(m+1))`$. For ordinary labels include the two operands in the record, with all defining equations checked. Insert buffers for the external reply bits of each bank. They carry the live values on ordinary labels and are set to zero in the common circuit for a special payload. This can be implemented in one fixed trace template, with unused parts of the computation evaluated on fixed defaults. It has $`O(m)`$ wires. For the special case store its side outside the common trace, including that side wherever the label itself must be specified. Compare the side when the primary of a partial label is prescribed.

A central word for a label carries its full trace. On a nonswitch arrow $`v\to u`$ use

```math
 H(v)\to F_0\to\cdots\to F_w\to
 G_w\to\cdots\to G_0\to H(u).
```

At $`F_j`$ keep the entire trace of $v$ on the left, require its enabled ordinary outgoing port, and keep the trace through level $j$ of the prescribed $u$ on the right. At $`G_j`$ keep the entire right trace of $u$ with its enabled ordinary incoming port, and the left through level $j$ for the prescribed $v$. Use zero above the cutoff, including the empty trace at zero. Use the designated full label's colour. The two arrays match across the middle because the moves are inverse. The central word can receive by copying the sole full register to its designated side. For a switch use just the direct arrow between its two central words as specified in Section 4. The switch never goes into these prefix phases.

At every word give the bounded-input compiler explicit primary copies of the operands of the designated full label. Also expose the requests, marks and direct comparison indicators. Require each such field to equal its designated trace bit or the selection of a constant number of such bits by phase. A discrepancy is an individual failure. In prefix phases marks are ordinary and requests can be on for both banks, including when the full side is special and an ordinary partial neighbour needs a reply. At a special centre use no request. Direct requirements for a special full side hold throughout its prefix phases too. At a centre the only possible mark is on the special port itself. On the switch the shared circuit supplies each updated primary without a live read. On all other steps the physical operands are unchanged, so copy them. Requests and marks of the target are fixed by phase and full-side type, already available at the sender. When changing designation at the middle, both traces are present. The same observation supplies the target's direct comparisons. Thus no update needs a function of a new circuit trace before it has been built.

Use a unary prefix clock, checked by adjacent bits and phase boundaries. Testing each wire equation, buffer, unused field, prescribed partial primary, legal flag and colour is a separate bounded-input test. To grow by one level, each position uses the new presence bit from the preceding clock cell and its parents in the sending word. To shrink, mask by the next clock cell. End cells use constants. Primaries come from the full-side move. Keep the full side fixed between switches. Thus a bounded number of inputs suffices per test and per output. Induction on levels gives precisely the stated words. The full-side checks and ordinary enable flags ensure each partial trace refers to a genuine neighbour, including at cutoff zero. This also proves the reverse moves and excludes half-paths. The union of cases for each coordinate has constant size because the phases and label types are fixed. A stage or block index is data, never a choice among an increasing number of cases in an output rule.

At a vetoed block use an ordinary arrow from the veto entrance to its exit with the retained coarse operands, but insert the $B$ pulses **before** growing the other trace. At this central word the full trace already contains a true veto. Keep the trace and operands unchanged in the insertion and test that same veto, the type, a blank second trace and the fixed unused fields at every step. Use a unary cursor at blue positions $`0,\ldots,B`$ and red positions $`0,\ldots,B-1`$. From blue at $`j\lt B`$ go to red at $j$ and thence to blue at $`j+1`$. From the last blue go to the empty-prefix step. For the reverse entry load the all-one cursor, and for the forward entry the all-zero cursor. Clear it on leaving. These are adjacent shifts and first and last bit tests. The ordinary launch in both directions is determined by the retained type and veto. This costs $`O(B)`$ **total** extra moves for the block, with $`O(B)`$ fields, and no extra evaluation of a deep trace per pulse.

Begin with an all-zero source phase and a distinct blank blue next phase. Use a prefix from empty to full for the first fixed entrance label with blank operands and block index zero. Grow and shrink it as above, prescribing that one primary. No other port enters this label. The two initial phases have no requests, operation data, direct requirements or nonzero operands. The only enabled move from the source goes to the blank next phase independently of all old tables. The reverse proposal at the source is zero. External table bits are masked there by the nonorigin phase test. Thus the zero-offset and initial conditions in the compiler hold.

## 6. Result on the full cube and costs

Apply [the two-bank compiler](compiler.md) to this bounded-input diagram. For each old nonzero word embed its hub at the corresponding central location of the compiler. Embed old zero **at the new initial source** after the fixed source mask. Include the initial edge, the initial prefix, the passages belonging to block entrances, the special arrival into the zero hub and that hub itself in the subdivision of the guaranteed old edge out of zero. It exists, and no old edge enters zero. Reading the old word at an ordinary hub in a separate primary field can decode it, with these bits blank at the new source.

Sections 2 and 3 partition the legal arrows into individual old edges, with private interiors. Sections 4 and 5 expand these arrows using deterministic full or partial records and separate types, preserving that partition. The compiler's incidence proof rules out every additional edge, including an empty loop. Hence paths, cycles, loops and every extra source or sink of the input are covered. Every unused word is isolated. At an old isolate the prescribed encoding is isolated too. No auxiliary path or cycle is allowed to absorb a correction.

Only the designated old change and the pulses change colour. Every miss contributes exactly one pulse, whether in a vetoed block or in an open interval. There are $`h-d`$ misses. Thus the final counts are

```math
                (a+h-d,\ d+h-d)=(h+\delta,\ h).
```

The compiler places every change on a private middle edge, making even adjacent changes a matching. In particular signs and common colours are unchanged. No promise test occurs.

Each fixed number of instructions costs $`O(\log(m+1))`$ final steps, since there are only constantly many special labels per instruction and the last compiler has constant stretch. The ordinary edges without a hit interval need only this amount. Each hit edge takes at most $`O((B+1)\log(m+1))`$ steps. On the first edge the block overhead is $`O((h/B)(B+\log(m+1)))`$. By [the open miss bound](groups.md#few-open-misses) the other visits charged to it cost $`O(h)`$ in total. Thus the worst stretch is $`O(2^m)`$, with no logarithmic factor. The [single-edge comparison](../bit-no-detours/construction.md#5-exact-stretch-and-cost) already forces order $`2^m`$ with a matching. That comparison does not depend on copy count.

The number of fields, gates and individual checks at the bounded-input stage is $`O(m)`$. In particular a partial trace has just **one** cell for each of its circuit wires, regardless of its depth. The [printed layout](compiler.md#6-printed-layout-and-checks) therefore gives $`O(m)`$ vertex bits. The predecessor and successor each contain exactly one positive literal of every variable old name bit. Truth tables can use one positive copy overall. At width one take constant legal dummy reads for the single old coordinate and the same table decoding. Including the printed binary names, all constant entries, arity metadata if present and the header, the full length is $`O(m\log(m+1))`$. All shapes, gate levels, offsets and physical addresses are computable in polynomial time from the width. No block or edge enumeration is used to decide any printed bit. The use limit is per **description position**. There is no limit on physical fan-out of a vertex coordinate.

## 7. Verification

[Owners.lean](Owners.lean) proves for any finite hit pattern that the gap numbers have the stated length, cover the exact consecutive range, and are nondecreasing. It bounds the initial interval by one plus the number of misses. Lean 4.19.0 gives `propext` on `length`, `propext` and `Quot.sound` on `cost` and these two plus `Classical.choice` on `cover` and `order`. The gap interpretation in the graph is by hand.

[lanes.py](lanes.py) exhausts the 1,022 binary patterns of lengths one through nine. It builds the two directions, follows every interval to its specified return, checks the exact pulse owners and rejects any leftover edge. It then checks 3,132 table pairs from [the group tests](partition.py), including 355 mixed instances, 388 old loops and 124,162 old isolates in total. It checks 949,630 operand word changes and 305,218 swaps. For the graph check it collapses constant instruction chains, retains both directions and all turns, and uses private middle vertices for the colour changes. It checks incidence flags and colours, matching, counts and exact exhaustion along the old edges on 273,513 arrows before private subdivision. The traversal verifies a construction against known small source graphs. It does not find the promised answer for general inputs.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-map-copies
python3 -B "$d/lanes.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Owners.lean")
```

The [group checks](groups.md#checks) and [compiler checks](compiler.md#6-printed-layout-and-checks) cover different stages. The proof of uniformity, legal states across stages and asymptotic resource bounds is by hand. There is no end-to-end formalisation or independent review.
