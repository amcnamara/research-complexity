# Two-input updates for the rotating blocks

This implements the [single-edge controller](singleton.md). The $kg$ data bits must stay out of the controller's replicated registers. Only two exposed blocks and a small control word occur in those registers. The proof is for every mutual incidence, including pairs involving malformed labels.

Use the following two pinned constructions for the fixed control logic.

- The [two-input register rules](../bit-blind-padding/two.md#locations-and-updates) at `098bfedf2764c27977cc3dcb255f67dc614680d4` with no input parameters.
- The [nonempty activity test](../bit-no-detours/occupancy.md#transport-a-check-for-nonempty-activity) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a`. Its recurrences apply to each finite depth $D$, costing $`T^2+3`$ bits here.

We specify the changes below. In particular we must recheck the argument for partial traces, since the controller cannot compute a fresh exposed block from its own word.

## 1. Centre data

Use $`k,g,D,T,u`$ and right rotation $`R_j`$ as in [the controller](singleton.md). Work modulo $k$ for block positions and modulo $T$ for the colour word. The centre primary data are

```math
        X=(W,a,b),\qquad a=Z_0,\qquad b=Z_T.
```

Include the mask $`m(W)`$ and colour word $`p(W)`$ as primary bits of $W$, with local checks for their correct values. To avoid confusion with the new first bit, keep the register construction's original colour and primary colour as internal bits, with the primary colour checked to equal zero. Its difference wires are always zero. The new physical colour will be separate.

The controller can check the finite state, tree index restrictions, declared mask and pattern, and zero requirements on the two declared blocks. It has enable bits for the two directions and a test distinguishing the origin. For a move to $`Y=(W',a',b')`$ it computes $`(W',b')`$ from $`(W,a)`$, and on the other side computes $`(W,a)`$ from $`(W',b')`$. Use zero on disabled moves. The two missing assignments are

```math
               a'=Z_{-T},\qquad b=Z'_{2T}.
```

These follow from $`Z'=R_T(Z[0\gets b'])`$ and $`T\ne0`$ modulo $k$. They use **unchanged** blocks. Only the position $0$ of the old ring is edited.

In the forward trace compute also the following differences. In the reverse trace compute the same differences from the other side.

```math
      d_Z=a\oplus b',\qquad
      d_m=m(W)_0\oplus m(W')_T,\qquad
      d_p=p(W)\oplus p(W').
```

These are bitwise. None needs either missing assignment. The one blank move from the origin and the disabled return there ensure that all these difference wires have **zero** offset in the shifted circuit convention of the register construction. Therefore reading a difference wire in an inactive location returns zero.

## 2. Trace locations and fresh reads

Call the extra initial location of the register construction $I$ (its original name is $U$). Distinguish it from the controller origin $O$. As there, use a centre $C$, left locations $`L_{-1},\ldots,L_D`$ and right locations $`M_D,\ldots,M_{-1}`$. The order is

```math
   I\to C(O),\qquad C(X)\to L_{-1}\to\cdots\to L_D
        \to M_D\to\cdots\to M_{-1}\to C(Y).
```

Count physical time $j$ from $`C(X)`$. The two middle locations occur at $`j=u,u+1`$. At the left locations keep the full primary and trace for $X$ and the trace for $Y$ up to the indicated level. On the right exchange the two roles. Level $`-1`$ has no register and level zero consists of primaries. At $C$ keep just its own full trace.

Use the pinned activity, enable, marker, gate, internal colour, occupancy and guard rules. Their physical tables still have at most two arguments each. Copy common primaries and generate primaries of the other side from the full side, as there, with just these changes to the generated rows.

- When generating $Y$ from a left sender at time $j$, write each bit of $`a'`$ by the sender activity AND the corresponding bit of the physical block at position $`j-T`$ of the sender.
- When generating $X$ from a right sender at time $j$, write each bit of $b$ by the sender activity AND the corresponding bit of the physical block at position $`T+j`$ of the sender.

These are fixed addresses because the sending location is fixed for each row. A copy of common primaries is unchanged. All nonprimary gates use their lower levels at the adjacent register, with the same fixed offsets as before. Where the unused output of a controller circuit would correspond to a fresh read, omit that output. No other gate needs it.

## 3. Bulk rows and two small rotating arrays

Use physical data $z$ with $k$ blocks, one mask bit $`s_i`$ per block and an array $v$ of $T$ colour bits, with $`v_0`$ the public first bit. At time $j$ the intended values are

```math
 (z,s,v)=
 \begin{cases}
    (R_j Z,R_j m(W),R_j p(W)) & 0\le j\le u,\\[0pt]
    (R_{j-T} Z',R_{j-T} m(W'),R_{j-T} p(W')) & u+1\le j\le T .
 \end{cases}
```

At $I$ all three arrays are zero. Write $`F,G`$ for the actual simultaneous successor and predecessor proposals. A difference with superscript $L$ is the corresponding wire at $`L_D`$ and one with superscript $M$ is at $`M_D`$. Each formula reads only the sending word.

For every block link $`i\to i+1`$ other than $`i=u`$ modulo $k$, use

```math
   F_{s_{i+1}}=s_i,\quad G_{s_i}=s_{i+1},\qquad
   F_{z_{i+1}}=z_i\land s_i,\quad G_{z_i}=z_{i+1}\land s_{i+1}.
```

The AND acts per bit. The mask is read through its equal copies in the [packed print](singleton.md#4-paying-for-all-the-literals). For the one exceptional link use

```math
 \begin{aligned}
 F_{s_{u+1}}&=s_u\oplus d_m^L,& G_{s_u}&=s_{u+1}\oplus d_m^M,\\[0pt]
 F_{z_{u+1}}&=z_u\oplus d_Z^L,& G_{z_u}&=z_{u+1}\oplus d_Z^M .
 \end{aligned}
```

At both fixed positions $`u,u+1`$ forbid any set data bit with its mask zero. This takes only $`O(g)`$ additional guard triples. For all colour indices $i$ use

```math
       F_{v_{i+1}}=v_i\oplus(d_p^L)_{i-u},\qquad
       G_{v_i}=v_{i+1}\oplus(d_p^M)_{i-u}.
```

The two directions read exactly the same pattern difference on a correct middle pair. At the middle the component at $i$ comes from centre index $`i-u`$, and the next component $`i+1`$ comes from the very same index of the next centre since the period is $T$. All other steps rotate without the difference.

## 4. Local enforcement at both endpoints

Use a private [three-bit guard](dense.md#larger-count) per forbidden predicate, as in the pinned rules. At $I$ forbid any set mask or colour-array bit by conjunction with its activity.

For each interior location check the following bits against the indicated full-side primaries. For a left location use offset $`e=j`$ from $X$. For a right location use $`e=j-T`$ from $Y$.

- Physical blocks $`z_e,z_{T+e}`$ must equal the full-side declarations in order.
- The mask and colour arrays must equal the full-side mask and pattern rotated by $e$.

Every check compares a **single** physical bit $x$ with one primary $`b_0`$ under location activity $`a_0`$. Give that check two bits for $`a_0\land b_0`$ and $`a_0\land\neg b_0`$. Both maps write them using the adjacent sender's activity and the corresponding primary on that same side. This primary is present even across the middle, since both sides there are full. The sender for an end location next to $C$ uses the aligned data of $C$. In the backward write from $C$ to $`M_{-1}`$ use the enabled-return flag at $C$ instead of activity, so neither bit is emitted on the return from $`C(O)`$ to $I$. That flag has zero offset. On a mutual incidence these rules force precisely the two indicated bits, including zero in inactive locations. Forbid the first bit with $`\neg x`$ and the second with $x$. This implements conditional equality by two-input rows. We do **not** require a third argument for an activity test on a comparison.

## 5. Exhausting the mutual edges

Work before conjugating the source. The guard and occupancy proofs first force a listed location adjacency with inactive registers zero. The altered primary rows do not enter those proofs. On any such edge the aligned full-side primaries agree by copying. Across the middle this holds on both sides. Induction on gate level now forces the corresponding full traces at both words. Thus full-side tests, enabled directions and all difference wires used in Section 3 are trustworthy. The conditional indicators are correct by this same agreement. The observations below use no assumption of a valid continuation beyond the given pair.

1. At an interior word the checks fix both exposed blocks, mask and pattern. At an ordinary link mutuality forces equal transmitted data, zero when either mask vanishes. At the exceptional link the explicit guards impose both zeros when required at their respective positions. On a step other than the middle its XORs vanish, so the whole ring and both auxiliary arrays merely rotate. Thus all inactive blocks at either end are zero. The same conclusion at $C$ follows by rotation from its interior neighbour. For $`I\to C(O)`$ the zero checks at $I$, the same masked links and exceptional guards force both tapes and both auxiliary arrays zero.
2. On the left of the middle, rotate back by the offset to recover a unique legal controller and ring at $`C(X)`$. The full word is enabled forward. The indicated macro move determines $Y$ including $`a'`$ from the unchanged neighbour. Whenever a partial $Y$ register occurs, the row generating its primaries reads that exact neighbour at $`j-T`$. The partial trace agrees by gate induction, including the first appearance of primaries against an empty register. The right side gives the inverse argument, using $`T+j`$ for the missing old declaration. Hence there are no free partial traces or detached unfinished moves.
3. On the middle pair, the full primary agreements and generated controller outputs give the required forward and inverse actions. By the checks the edited departing block is $a$ and the arriving block is $`b'`$. The exceptional XORs change exactly that block and its mask by the computed differences. Every other block is shifted intact. Rotating the right side back to its centre therefore gives exactly $`Z'=R_T(Z[0\gets b'])`$. In particular both fresh reads are of unchanged blocks and correct even on this single pair. The pattern equations give precisely the intended centre colours at all offsets.
4. At $C$ the marker and trace rules are unchanged. From either incident side the full registers and added arrays correspond to the same centre data. At $I$ the backward proposal fixes the word, and the forward one leads to $`C(O)`$. All extra indicators vanish on $I$, including the return written from $`C(O)`$. The stored differences used on the inactive locations vanish as well.

Conversely these equations hold on every indicated pair. New fields outside their active locations are zero, and updates within the active ones agree in both directions. A centre determines the complete label on its incident steps. An interior word recovers the appropriate centre and offset by its active location, full primary data and rotated ring. Thus there is no unintended identification of different steps. Distinct incidences fit together into exactly the controller path, with the initial edge added and no other nonisolated words.

Conjugate by the fixed activity and occupancy bits of $I$ as in the pinned construction. The first bit, the masks, their copies and the data are unchanged. All variable names still name the same ranges. The all-zero word now satisfies the full source convention.

## 6. Cost and verification

For $H$ wires in the controller trace and $T$ ordinary locations the original construction and the occupancy correction cost $`O(TH+T^2)`$ bits. The extra indicators and their guards cost $`O(T(g+k+T))`$. The exceptional link adds $`O(g)`$ guards. These bounds include both declarations. Only the $kg$ data bits are stored without a trace. The duplicates of the mask and the reset rows are charged separately in [the literal count](singleton.md#4-paying-for-all-the-literals).

[Tape.lean](Tape.lean) proves the two fresh equations and that an inverse action at the exposed port lifts to an inverse on the whole tape for any permutation of positions moving the port. The four permutation lemmas use `propext` and `Quot.sound`. The two local lemmas for a masked link and conditional equality use no axioms. The trace and controller constructions are by hand. The [replays](singleton.md#checks) test the port, storage and counting interfaces independently of the full physical compiler.
