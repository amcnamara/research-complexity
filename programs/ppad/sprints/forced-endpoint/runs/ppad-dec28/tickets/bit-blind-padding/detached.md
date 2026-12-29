# Normalisation with the entire old graph left in place

There is also a **pure padding** version of [the crossing theorem](balance.md). Keep every old vertex $x$ as $`(x,0,\ldots,0)`$ and preserve both proposals there. Add only detached cycles, loops and isolated words. This stricter requirement still permits both directional counts and signed entrywise variation to depend only on length and $b$. The rational signed rank can even be made **independent of the answer**. The longer cycles here are important to the construction. No bound on their length is assumed.

In the fixed-arity layout below, each old table bit occurs at exactly two distinct printed positions. All positions are constants or positive copies of single input bits. The same bound holds for variable names. The locality is at most $`K+24`$ and the width is $`O_K(m^2)`$, or $`O_K(m)`$ with wiring fixed. Initialisation, mixed inputs and endpoint conventions are as in [CONTROL](../../../../../../CONTROL.md).

## What the short cycles miss

Use $`a,d,\delta,h,V,R`$ from [the direct proof](balance.md). Delete the noncrossing edges temporarily. In the directed crossing graph let $C$ count cycles **including reciprocal pairs**, $q$ count just reciprocal pairs and $p$ count odd-length paths starting blue. Isolated vertices contribute nothing. Then

```math
V=2d+\delta-2q,\qquad R=d+p-C. \qquad (2)
```

Indeed opposite crossings cancel exactly on reciprocal pairs. A path of $s$ edges has rank $`\lceil s/2\rceil`$. Pair successive vertices from its initial end to obtain a triangular minor of that size with diagonal entries of absolute value one, and use the smaller side for the upper bound. This gives the red-to-blue count plus one exactly on odd paths starting blue, and the red-to-blue count otherwise. A consistently directed cycle of $2j$ edges has matrix $I$ minus a cyclic shift up to order and sign, with constant vectors as kernel. This includes the zero matrix at $`j=1`$. Disjoint components have disjoint rows and columns. Compare [the supplied-tuple result, Section 1](../bit-padding/realization.md) at `c5dac19b9a617aac75e8936e5da1e9f6b2f37308`.

At each old red vertex classify its mutual crossing exit as missing, present without a reverse crossing, or reciprocal. Use these additions on separate labels, with each word listing colours of distinct vertices in cyclic order.

| Exit | Added cycles | Increment to $`(a,d,V,R)`$ |
|---|---|---|
| Missing | `BR`, `BBRR`, `BRR` | $`(3,3,4,3)`$ |
| Present without reverse | `BR`, `BBRR` | $`(2,2,2,2)`$ |
| Reciprocal | `BRR` twice | $`(2,2,4,2)`$ |

The triangle's two crossings share a row. The four-cycle's two crossings are disjoint. The two-cycle cancels. There are respectively $`h-d,d-q,q`$ such red labels. Including the original graph, this gives

```math
(3h+\delta,\ 3h,\ 4h+\delta,\ 3h+p-C). \qquad (3)
```

The tests are local on a verified trace, including $`S(P(v))`$ and $`P(S(v))`$ as needed. Formula (3) would already answer the count and variation questions. To cancel the rank defect we next make a difference of ranks by changing which of two fixed sets of marks share a cycle.

## Two sets of marks

Use

```math
L=4h,\quad Q=2L,\quad W=LQ,\quad J=L(Q-1).
```

For **each blue label** $x$ use two modes. These are vertex fields of a single template. A state $`(v,\sigma)`$ consists of any old label and a direction $`+`$ or $`-`$. There are $L$ states. Define $T$ to take the forward crossing step for $`+`$, or the backward crossing step for $`-`$. When the required crossing is missing, keep $v$ and flip the sign. If $I$ flips the sign then $`ITI=T^{-1}`$ by mutuality, including the reflection cases.

Extend to $W$ packets by adjoining $z$ modulo $Q$. The step in a mode with event $E$ is the permutation

```math
F(v,\sigma,z)=\big(T(v,\sigma),\ z+[E(v)]\bmod Q\big).
```

Invert the state first, then subtract its event. The events refer to the crossing graph only.

- **Minimum mode.** $`E(v)`$ holds if $`v\lt x`$ in numeric order or $v$ has no forward crossing.
- **Path mode.** $`E(v)`$ holds if $x$ has no backward crossing and $v$ is red with no forward crossing.

Take stages $`0,\ldots,2L-1`$ cyclically. Every edge increments the stage and applies $F$ for departing stages below $L$, then $`F^{-1}`$ for the rest. This gives $W$ disjoint directed cycles of length $2L$ since the product is the identity and the stage must return. Start with even stages blue and odd stages red. Recolour the following vertices red.

1. At stage zero mark just the seed $`(x,+,0)`$.
2. At stage $L$ mark every packet with $`z\ne 0`$, hence exactly $J$ packets.

Write $`\eta`$ for one if the seed's cycle also receives a second mark, zero otherwise. Precisely $`1+J-\eta`$ cycles are touched. The seed counter cannot wrap in $L$ steps, so the overlap is equivalent to seeing the event at least once in those departure states.

In minimum mode every path, even a singleton, encounters a missing forward crossing starting in the positive direction. Every cycle visits all its labels in at most $L$ steps. Thus $`\eta=0`$ exactly when $x$ is the least label of a crossing cycle. The least label is blue, and each cycle has one. In path mode only a start can have an event. From a start the walk reaches its terminal and reflects, staying in its component. It sees a red terminal exactly on an odd path. A terminal is reached in at most $`2h-1`$ steps, early enough to **test** it before the last step. The sum over all $2h$ choices of seed and mode is therefore

```math
\sum\eta=h-C+p. \qquad (4)
```

These orbit statements count components of a specified graph. The printer only lays out one step and its inverse, a stage comparison, and the two mark tests. In particular it never runs $L$ steps or identifies an old path or cycle.

## Local expansion with controlled rank

An edge between stages can involve several old-map evaluations and arithmetic on $`O(m)`$ bits. Use a fan-in-two acyclic trace of width $w$ including the primary fields for $x$, mode, stage and packet. It contains both next and previous full primary fields and the current colour after recolouring. For the inverse subtract one stage first and consult the step scheduled there. Use binary comparisons, addition and subtraction, with wrap by discarding the carry. The field sizes are powers-of-two ranges. All primary assignments are valid. The same $w$ works for every seed, mode and table assignment at the given length.

Compile this permutation by the $`H,F_j,G_j`$ portion of [the direct trace diagram](balance.md), using both ports at every hub. Here $`F_j`$ denotes a phase, distinct from the packet permutation $F$. Use the forward and inverse primary fields at the two growths. Keep only these three phases, full and partial trace checks, clock and private guard triples. There is no initial path. Both full traces agree with the prescribed moves at the middle. Each step becomes a path of length $`s=2w+3`$. Give a hub its trace's colour. At $`F_j`$ use the tail colour XOR the parity of $`j+1`$, and at $`G_j`$ the head colour XOR the parity of $`j+1`$. Verify those colours against the appropriate full trace.

This choice is local. Add one bit for the parity of $j$. For each position $i$ of the unary clock $u$, with sentinels $`u_0=1,u_{w+1}=0`$, reject $`u_i\lt u_{i+1}`$ and reject a wrong parity of $i$ when $`u_i=1,u_{i+1}=0`$. Include both boundary positions. Toggle parity on growth or shrinkage by one, preserve it at the full switch, and reset it at hubs and empty launches. The phase and two clock ends distinguish these cases. For a colour update toggle the old colour along each ordinary crossing within a half, including the adjacent hub step. On a full switch use the opposite trace's colour XOR the fixed parity of $`w+1`$. The checks and updates of the direct proof now give exactly these cycles with no other incident words in this part.

Every edge of a path for an originally alternating step crosses. For an equal-colour step only the middle fails to cross. All such steps are between reds. Each mark accounts for **two** such steps, disjoint as steps for different marks, because $`L\ge4`$. At every omitted middle the two colours are the same fixed bit $`1\oplus((w+1)\bmod 2)`$. Consequently every remaining crossing run on a touched cycle has even length. Untouched cycles still alternate. None of these large cycles contains a reciprocal pair.

Write $`D=LWs-1-J`$. Of the $2LWs$ expanded edges in one seed and mode, $`2(1+J)`$ do not cross. The closed cycles balance signs, giving $D$ crossings each way and variation $2D$. By (2) the rank is

```math
D-W+1+J-\eta=LWs-W-\eta.
```

Adding this over the $2h$ choices and using (3) and (4) gives the promised joint tuple

```math
\boxed{\big(3h+2hD+\delta,\quad 3h+2hD,\quad
4h+4hD+\delta,\quad 2h(1+LWs-W)\big)}. \qquad (5)
```

This holds without the colour promise. On promise replace $`\delta`$ by $b$. The directed ranks are still the directional counts since each directed block is a partial matching. Vertex divergence variation remains the number of old endpoints.

## One printout for all the layers

Here are the selector details. They ensure in particular that evaluating old tables elsewhere never needs to branch in the printer on a table value.

- Keep the $m$ old positions first, with physical colour at position zero. Preserve one selector bit in both directions. At zero apply the original maps and reset **all** auxiliary positions to zero. The unique possible mutual words on this part have zero extra bits. In particular the known source and its two proposals are unchanged with zeros appended.
- At selector one reset the old suffix, keep three further tag bits, and use one external parameter word $t$ for all auxiliary tags. The successor loads the old description, one position per bit. The predecessor copies the parameter word. Thus any mutual edge on this part has the true word at both ends. Use separate blocks for short and long cycles, resetting unused fields in both maps. Unused tags can reset every payload to zero, giving only a blue loop each.
- Four tags implement the small cycles. Use one for `BR`, one for `BBRR`, one for a first `BRR` and one for a second. Their respective enable predicates are nonreciprocal (including missing), nonreciprocal, missing or reciprocal, and reciprocal. Use a free red index with $`m-1`$ bits and a fan-in-two trace of the predicate from that index and the parameters. The successor copies the index, trace and one further bit $u$. The predecessor copies the index, recomputes every gate from the old stored parents and sets $u$ to zero if enabled, to $`\neg u`$ otherwise. Mutuality requires exactly a fixed assignment. Gate order forces the unique true trace and there is just the one value $`u=0`$ when enabled, none otherwise. Independently cycle the two payload bits (colour and one index bit) in the prescribed order and invert for the predecessor, fixing unused values. This is the fixed-assignment argument of [Section 4](../bit-padding/realization.md), with a Boolean predicate in place of a threshold.
- One tag contains all the large cycles above. Every test has its own triple, hence a failing word at either end prevents the edge. With the parameters forced, a legal interior word uses a full trace of a bijective step and an exact prefix of its other trace. Thus it has both neighbours, even at an empty prefix. Illegal words have no incidence.
- In both auxiliary blocks use a **separate stored colour** in the rules just given. Write the physical colour identically to the next stored colour on each update in either direction. No rule on these tags consults the physical colour. Hence a mutual pair forces equality at both ends. This avoids adding a possibly duplicate old colour name to the base table. Extra loops from unused payloads have zero divergence and do not cross.

Use a fixed-width layout with fixed arities and distinct named arguments, for example exactly $`\min(K,m)`$ names per old record with all truth rows present. Redundant arguments are allowed. Name fields are zero-based binary. On this domain the following **projection** specifies the whole printer.

1. In every old output record keep the old ordered name fields, with constant high padding, then add the selector and any auxiliary names required for the other branch. All additional names are outside the old positions. At selector zero put each old truth bit only in the row with every extra input zero. Use fixed zero for other selector-zero rows. This extension is harmless because both proposals reset every extra position on that branch. Selector-one rows are fixed rules, independent of the old input values. With fixed wiring the same prescription works at each specified list of arities.
2. For each variable position of the old printout use exactly one more copy, the successor load row at selector one for its parameter coordinate. The predecessor copies at selector one and resets at zero. The parameter word supplies even the variable names to fixed universal evaluators, as in [balance.md](balance.md). There are a constant number of old evaluations and $`O(m)`$ further arithmetic gates, hence $`w=O_K(m^2)`$. At fixed wiring one can omit the constant names from the parameter word, use the specified wires directly and take $`w=O_K(m)`$. No numerical counts are used to choose the printed layout.
3. A bound of $`K+24`$ on the union of inputs suffices. The three-phase updates and tests use at most ten names before adding parity, including colour and the full trace colour outputs where needed. For example a colour update reads two phase bits, two clock ends, old stored colour and the two trace colours. A parity check reads the parity and two neighbouring clock bits. Each small-block output needs at most two local arguments before selecting the tag. The physical colour combines the old names, four selector and tag positions, at most two small payload bits and at most eleven large-block arguments. The other rules use only one block or just the selector. If a fixed common arity is desired, add enough dummy coordinates reset on every word and fill unused argument slots with distinct dummies. A variable output row is used only at all-zero filler values. Dummy outputs can be constant on every row.
4. All tests, traces, triples and padding occupy $`n=O_K(w+m+|t|)`$ positions. Print two records per position, each with at most $`(K+24)\lceil\log_2 n\rceil+2^{K+24}`$ bits in the common-arity format, plus one length header for the instance. Filling the constant rules and routing copies takes polynomial time at fixed $K$. Every variable old name or truth bit has exactly two copies in the variable-wiring layout. This measures occurrences in the printout. The use of a vertex coordinate by other local tables can be unbounded.

The two-copy result for fixed arities does not assume a read-once translation of arbitrary variable-arity encodings into that format. For those encodings the direct and two-input versions with subdivision already allow a universal evaluator. For pure padding one can fix the wiring and arities before varying table entries, or reprint a bounded-arity record with redundant arguments in polynomial time and charge those extra copies.

## Checks and limitations

[detached.py](detached.py) uses exact integer row operations to test rational rank, including reciprocal cancellation. It checks all 4 and 49 crossing graphs with one and two labels per colour, respectively, and ten selected four-per-colour examples. These test a larger domain than source-valid inputs. For every seed and mode it tests both permutation identities on all packets, forms the cycles and measures the tuple at the stage level and after expansions with $`w=1,2,6`$. Those are tests of the colour pattern for representative lengths. It also checks all 2,044 clock and parity words of clock widths one through nine.

[Marks.lean](Marks.lean) proves for an arbitrary state permutation and Boolean event the counter identity, no wrap from zero at fewer steps than the modulus, and the exact cardinality of the union of the seed with the pulled-back second mark set. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report `propext` and `Quot.sound`, plus `Classical.choice` for the cardinality lemma. The classification of the two events, component ranks, compiler and their composition are hand proofs. The checks do not enumerate exponential graphs of auxiliary words or certify a compiler implementation.

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-blind-padding
python3 -B "$dir/detached.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Marks.lean")
```

The original graph remains visible. A method sensitive to its labelled subcube can still inspect it, and a proof using a different observable need not factor through (5). This is a structural restriction result only. Independent verification and priority remain open.
