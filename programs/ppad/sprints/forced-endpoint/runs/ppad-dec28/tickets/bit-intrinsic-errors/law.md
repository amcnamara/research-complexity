# One equivariant gate law can charge an entire print to its own gates

**Candidate for [unrestricted circuits](../../../../../../OBLIGATIONS.md).** The law below uses no designated tag positions in its input. It allows **every** syntactically valid promised print as a target, including one fixed by the entire renaming group. One gate works on whole Boolean columns. The construction spends polynomially many queries to other rows per output bit.

Use the [full promise](../../../../../../CONTROL.md) and the [ordered print](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#printed-bits) at locality two. Take $`m=2^w\ge4`$ vertex coordinates $`V=\{0,\ldots,m-1\}`$ with colour coordinate zero. The header contains $w$ ones, a zero and the $w$ bits of $`m-1`$. Print the $m$ successor records followed by the $m$ predecessor records. Each has two arity bits, two ordered $w$-bit names and four truth bits, zero-padding unused fields. Write

```math
N=2w+1+2m(2w+6).
```

On the promised domain $D$ of length $N$, let $f$ be the forced bit. Write $`C_N`$ for its exact size over all completions and $`H_N`$ for the directed size using the single law below. For every sufficiently large $`m_0=2^{w_0}`$, taking $`m=8m_0`$ and $`N_0`$ the corresponding smaller length, we get

```math
C_{N_0}\le H_N\le C_N,\qquad N/N_0\longrightarrow 8. \qquad (1)
```

The main mechanism applies **at the original length**. Outside an invariant set $T$ of simple one-edge prints, an $s$-gate DAG can have a local error on **at most** $`\lfloor s/(m+1)\rfloor`$ rows. In the other direction each individual row admits a local error from at most $`18m+1=O(N/\log N)`$ gates. The bound on the number of errors holds without assuming a directed witness, and for any labels. Neither the rule nor its probes depend on those labels.

## What commutes and what is charged

A permutation $`\pi`$ of $V$ fixing zero moves both lists of output records and replaces every used name $i$ by the binary encoding of $`\pi i`$. Slot order, tables, arities, header and zero padding are preserved. In particular, this action on words need not permute individual bit positions. It simultaneously conjugates both proposals. Every mutual edge and both endpoint tests move with the vertices, preserving the source, colour and mixed cases.

Take all Boolean columns on $D$, with action $`(\pi a)(x)=a(\pi^{-1}x)`$. For both binary gate types $g$ the same algorithm defines a commutative operation satisfying

```math
\widehat g(\pi a,\pi b)=\pi\widehat g(a,b).
```

NOT is exact. There is **no** symmetry requirement on the circuit. Its terminals are the actual raw bit columns and constants. A transported name-bit column may lie outside the list of terminals. The identity above applies to arbitrary operands, including those columns.

Use the [directed convention](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/replay.md#domain-witness-and-price). Charge each physical AND, OR and NOT once. Raw bits, constants and fan-out are free. One nonuniform rooted DAG works on every promised row in every topological order, with no constraint on mixed rows. Form approximate columns recursively. A local error at a binary gate is disagreement with its ordinary operation on the **same approximate parents** on that row. Freeze gates successively to their approximate values, evaluating all other gates exactly. If the final root is wrong, some step must change it from right to wrong. In particular a row without local errors has an entirely exact trace by induction, so any passing circuit is ordinarily correct there, even if allowed to choose its order per row. An ordinary exact separator passes in every order, proving the upper bound.

## A set of probes closed under all renamings

All probes use nullary zero predecessor records. Their successors are nonzero at the origin, so the only mutual edge goes from the origin to its successor. These rows are specified syntactically.

We need $17$ copies of $V$ and four copies of $`V\times V`$ for bits of a state, three fixed rows for recognizing states, one further fixed row where binary gates always err, and one row $`t_i`$ for each noncolour coordinate $i$. Here is an explicit injection of these indices into distinct prints that respects the group action.

* For $`t_i`$ the successor is constant $`e_i`$, with nullary records. The raw first truth entry of successor record $i$ is one exactly at $`t_i`$ among these rows.
* In the other probes all noncolour successor records $k$ use the **same** one of the sixteen functions of $`(x_k,x_0)`$. Print only essential arguments, in this order. These sixteen choices are ordered by the four truth bits before removing inessential arguments. For a fixed row the colour record is constant one or negated colour. This gives $32$ fixed rows. Reserve the following three in order for recognition, writing the colour rule first and the common remaining rule second. They are $`(1,0)`$, $`(\neg x_0,0)`$ and $`(\neg x_0,1)`$. Use $`(1,1)`$ as the further fixed row.
* For a row indexed by a single noncolour $i$ the colour rule is either $`\neg x_i`$ or NAND on $`(x_0,x_i)`$. This gives $32$ choices per $i$. For an ordered pair of distinct noncolour coordinates $`(i,j)`$ use implication on $`(x_i,x_j)`$, giving sixteen choices per pair.
* The needed numbers of remaining fixed, single and ordered-pair choices are $`17+4=21`$, $`17+3\cdot4=29`$ and four, respectively. Indeed the fixed pair is $`(0,0)`$ and the single-name pairs are $`(0,i),(i,0),(i,i)`$. Assign the unary copies first, then the binary copies by layer and within each by the listed pattern. In each category take available choices in the indicated order of colour rule, then table. These orders involve no sorting of coordinate names.

This defines $T$, of size $`4m^2+18m+3`$. The $`t_i`$ are blue and the other probes red. All binary operations query only $T$ and the row where the bit is requested.

## The single binary rule

A state stores the two records at each coordinate in sixteen fields per coordinate, successor first and then predecessor. Each record contains two arity bits, two **names as elements of** $V$ and four table bits. Thus twelve unary layers store the bit fields. Four binary layers store the graphs of the name fields, one bit for every possible output and input coordinate. A written name has exactly one selected value, including for zero. Write a padded name as zero. Unwritten fields are all zero, including all entries of an unwritten relation.

Five unary layers store the binary status at each coordinate. Zero denotes untouched. Status $`j=1,\ldots,16`$ means the next write is to field $j$. Status $17$ means complete, and $18$ means complete and marked. During filling, at most one coordinate can be pending and no marks are present. Once every coordinate is complete, arbitrary subsets may be marked. Check these format conditions, unused fields and the selected name counts when reading a state. Even a nonsensical data record is allowed during filling or marking. The full word it describes includes the fixed header. Equality to a queried promised word automatically enforces the actual printing conventions.

A column encodes a state when the three recognition bits read $010$ and the layers parse as above. Other bits are ignored. Neither a terminal nor its complement can be a state. Between the first two recognition rows only the colour successor record changes, and between the last two only the noncolour successor records change. No raw bit can change twice. Nor can the complement of an encoded state be valid.

At either binary gate start with the ordinary operation on the two operand columns. Compute one emitted state by the following rule.

1. If exactly one input encodes a state, use that state and decode a coordinate from the other input. Its values on $`t_i`$ select $i$ if exactly one is set and select zero otherwise. If the number of valid states differs from one, emit the empty state.
2. If a field is pending, fill it and advance the status by one. For a bit use zero for AND and one for OR. For a name use the decoded coordinate. If no field is pending and there are untouched coordinates, start the decoded coordinate at status one if untouched.
3. If all records are complete, mark just the decoded coordinate if still unmarked. A disallowed step resets to the empty state.

Write the emitted state on the layers and the three recognition bits. Write zero at each $`t_i`$. On the further fixed row complement the ordinary result. Outside $T$, complement the ordinary result exactly when **all** coordinates in the emitted state are marked and the described word equals the queried row. Otherwise retain the ordinary result.

The test for one state is symmetric in the operands. The procedure is equivariant. In the probe dictionary the coordinate indices move by $`\pi`$, so the layers move as unary and binary relations. Selection of a unique name commutes with this action, including the fixed default zero. Every state transition commutes, as do the validity checks and the comparison with the whole word after re-encoding names. Invalid arities or padding cannot match a promised print, and the zero/nonzero distinction for a padded name is preserved. The pointwise operations and the exceptional fixed row commute as well. A gate uses at most $`|T|+1`$ lookups per operand, with polynomial work even if all probe addresses are freshly printed per output bit. This is random access to a column by printed word. The circuit has no such lookup gate. Nothing requires a promise oracle, solution test, random bits or advice table.

## Individual versus simultaneous errors

Every binary application is inexact on the further fixed row. The gates $`0\land0`$ and $`1\lor1`$ emit the same empty state, so between them they hit all of $T$. To hit an arbitrary other row, start with the first gate. For each coordinate in any order spend one gate to start it and sixteen to supply its fields. Select a nonzero name $i$ by the indicated raw truth bit on $`t_i`$ and select zero by a constant. All these signals are invalid as states. Use one more gate per coordinate to mark them all. The last gate errs at the chosen row. Earlier gates are exact at that row so this also creates an error relative to ordinary circuit evaluation.

For a symmetry test take nullary successor outputs, zero on colour and one everywhere else, and the nullary zero predecessor. This is a promised blue print fixed by **every** renaming, with all noncolour inputs unused. It misses $T$. For a red fixed print outside $T$, use the constant all-ones successor, colour predecessor zero and noncolour predecessor $`P_i(y)=y_i\land\neg y_0`$. The only possible head is all ones and its predecessor is zero. There is no equivariant deterministic choice of a noncolour coordinate from either print, since a transposition could move the choice while fixing the print. The gate law acts on a supplied operand. A circuit witnessing an individual error may supply names in any order.

Now retain at each physical gate only the fully written word $x$ and the set $A$ of marks, or nothing if incomplete. For this accounting allow either sign of an encoded state. The recognition bits preclude ambiguity. NOT may keep this information but cannot create it from a terminal. Binary gates always emit a positive code. A completed word first appears unmarked. A nonempty set of marks has to come from the same word on an earlier gate, either retained or with a single mark added. Arbitrary operands cannot use the coordinate channel to inject a marked state.

If a row $`x\notin T`$ has a local error, some gate therefore carries $`(x,V)`$. Following earlier references gives a gate for each score $`(x,k)`$ with $`0\le k\le m`$. A gate has only one score, regardless of its consumers. Thus for the set $E$ of outside rows with any violation,

```math
(m+1)|E|\le s. \qquad (2)
```

In particular, if $k$ specified rows outside $T$ must all be hit, their minimum simultaneous generation cost allowing spare gates lies between $`(m+1)k`$ and $`(18m+1)k`$ by the disjoint constructions. This count takes place before any order is chosen.

## Transfer to a smaller print

Fix the base on the first $`m_0`$ coordinates and zero-extend old names. On the $`d=7m_0`$ new coordinates take a single chain in any of its $`d!`$ linear orders. Its first successor output copies its own coordinate, each later one copies its predecessor in the chain, and every added predecessor output is zero. Use genuine unary copies. These are all renamings of **one** extension. No field records an auxiliary tag and the law never tests for this extension.

The proposals take the form $`(S_0(v),F(z))`$ and $`(P_0(v),0)`$ with $`F(0)=0`$. A mutual tail has added part zero and then so does its head. Conversely all old edges lift with zero added part. This preserves the source, both endpoint tests, loops, cycles, disconnected components, colours and mixed instances. Each fixed embedding uses constants and projections only. All images miss $T$ since some noncolour successor depends on a different noncolour name. The images of the smaller domain are disjoint for different orders by reading the chain from the self-copy.

For sufficiently large $`m_0`$,

```math
d!\ge m_0^{6m_0}\gt 3N_0\,2^{N_0}\ge C_{N_0}.
```

The middle inequality uses $`N_0=(4+o(1))m_0\log_2 m_0`$. The last is the disjunction of point indicators. A directed witness of size below $`d!`$ misses one entire copy by (2). On that copy its ordinary output is exact. Hardwiring that one order works for the whole smaller promise and does not increase size. Larger witnesses already satisfy (1). This transfer is nonuniform. It does not require finding a clean order efficiently.

## Proof coverage

[MarkAudit.lean](MarkAudit.lean) proves (2) for a physical gate list given the retained-state transitions and issuance of each fully marked word. Extracting those hypotheses from the gate law, equivariance on printed inputs, accessibility and (1) are hand proofs. Run from the repository root with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/MarkAudit.lean"
```

Lean 4.19.0 reports `propext` and `Quot.sound` for `levels`, adding `Classical.choice` for `charge`. The [prefix rule](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/prefix.md) used a chosen order of raw positions. The [permutation construction](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/permute.md) used dedicated positions and logarithmic closed groups. Here the record assembly and accounting apply independently of any padding. The cost is a quadratic number of probe rows in $m$. The earlier five-gate upper bound at smaller length is not claimed for this law.
