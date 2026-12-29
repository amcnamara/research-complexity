# A path construction with three banks

This is the intermediate graph for the three-copy projection. Each source argument will have three physical reads, two forward and one backward. The issue is to validate the entire computation on **every** mutual edge, including where the role of a bank changes. At such a change we need to know the departing read by fixed wiring, without printing its address again.

## 1. Interface

Use the [ordered circuit convention](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822`. The input has $`n\ge1`$ bits per label, $`s=2^k\ge3n`$ wires with inputs first and the $2n$ bits of $F,G$ last, and a two-input gate on earlier wires elsewhere. Let $D$ denote the four truth bits per gate. A mutual edge $`x\to y`$ means $F(x)=y$ and $G(y)=x$. Assume $G(0)=0$, $`F(0)\ne0`$, $G(F(0))=0$. We allow arbitrary further components.

The intermediate word $X$ contains three banks $A,B,C$. Each holds $s$ wire values $Q$ in circuit order and two stored operand bits per noninput gate. For each gate $i$, each argument position and each bank, let $j$ be the source name and let the bank have a mask bit $`a_i`$ for that gate. Both arguments use this mask. The corresponding external read parameter is

```math
 r(X)=a_i(X)\land Q(X)[j].
```

The term **read** below refers to one such parameter. Use the forward orientation for $B,C$ and the backward orientation for $A$. An additional bit $`v_i`$ enables using the reads of gate $i$. We will implement all checks and proposals by a fixed binary circuit on $X$, with external parameters $D$ and the read vector. The circuit has constant depth, $O(s)$ gates, and $O(s)$ separate failure outputs. It never refers to a source name. Its only access to a read is through $`v_i\land r`$. The bits $`v_i`$ and $`a_i`$ are explicit parts of $X$, with their syntax checked independently of reads.

We establish the following properties.

1. With the intended reads, legal words have inverse enabled moves $f,g$ in the two directions. The legal graph has a known origin $O$. Every source label has a principal word $Z(x)$. The origin enters $Z(0)$ by a path, and each mutual source edge becomes one path between its principal words. Every internal word is accounted for.
2. Even allowing arbitrary read parameters, on a move between words passing the syntax tests, a read whose mask is unchanged has equal **actual** masked values on the two words. A mask change has $`v_i=0`$ at both ends. In read orientation the old masked value on a change is either zero or a stored operand of a duplicated bank, hence available by fixed positions on legal moves.
3. On any word, a read with $`v_i=0`$ is irrelevant to its ordinary circuit trace. This includes computations of enabled flags, neighbour proposals and any additional control outputs defined from them. In particular the traces at the two ends of a legal move can be computed with either end's read vector.

The last two properties are for use with [the one-name channel](channel.md). Verifying the old read when the mask changes is kept separate from proving that the unchanged reads are accurate.

## 2. Populating one bank

Let $H(x)$ be the complete record on input $x$. It includes every wire and the two operand values used at every gate. An ordinary prefix $`T_j(x)`$ has the first $j$ wires and the corresponding operands, with all absent entries zero. At a present gate both the mask and use bit are one, and at an absent gate both are zero. The input $x$ for a growing bank is supplied by fixed positions of a full bank that stays unchanged, or by zeros. All present input bits are checked against it. Use the following chain.

* Start with $`T_0`$. For each input bit append its designated value in one move.
* For a gate $i$ (using zero-based wire indices), go from $`T_i`$ to an armed word with the same data and the mask for $i$ set to one. The use bit for $i$ stays zero.
* Go to a ready word by setting the use bit for $i$ to one. Keep the same zero entry and zero operands for the pending gate.
* From the ready word append the two current reads as operands and select the corresponding truth bit in $D$ as the wire value. This gives $`T_{i+1}`$.

At every present gate compare both stored operands with the two enabled reads and check the output against the table selected by those operands. Earlier names ensure that the wire values at the named positions are already present. Induction forces the unique intended prefix, including at the two extra phases. In the ready phase the pending reads are used in the extension and need no storage in the prefix. Reversal simply removes the new entries, changes the two control bits in order, or removes an input bit. Thus the same chain can be traversed in reverse. We grow $A$ only in the backward direction and $B,C$ only in the forward direction. Copying a duplicate below is a separate operation.

The unary prefix clock is part of the state. Adjacent tests enforce a block of ones followed by zeros, of length $j$. An input extension, a gate extension or completion is distinguished by the bits at the fixed input boundary and the end. The immediately preceding bit and the bit at a position identify the next entry, with a fixed boundary convention. This lets every coordinate decide its own update or check by a constant number of bits. In the extra phases require a pending gate and the appropriate mask and use pattern. A full checked bank uses the same tests as $`T_s`$, with its input unrestricted unless specified. An empty bank has everything zero.

## 3. Dropping the preceding evaluation and moving the other two

At a principal word $Z(x)$ the three full checked banks are

```math
 (H(G(x)),H(x),H(F(x))).
```

Require the two input matches bit by bit. The main copy of the label is the input of $B$. The following construction describes the inner part of the path for a mutual edge $`x\to y`$. The connections to principal words are in Section 4.

With $B=H(x)$ and $C=H(y)$ fixed, erase $A=H(G(x))$ using the reverse of Section 2. Require $F(x)=y$ and $G(y)=x$ by separate bit tests throughout this segment. Transfer the remaining records as follows. An upper-case letter in the table denotes a full checked record on that label. A lower-case letter denotes a full duplicate, required equal in every data and operand bit to the indicated upper-case record. Its masks stay one and its use bits are **zero**. A dash is empty.

| Stage | Bank $A$ | Bank $B$ | Bank $C$ | Operation to enter |
|---|---|---|---|---|
| 0 | – | $X$ | $Y$ | Empty preceding bank |
| 1 | $x$ | $X$ | $Y$ | Copy the centre to the left |
| 2 | $X$ | $x$ | $Y$ | Exchange which copy is checked |
| 3 | $X$ | – | $Y$ | Clear the centre |
| 4 | $X$ | $y$ | $Y$ | Copy the right bank to the centre |
| 5 | $X$ | $Y$ | $y$ | Exchange which copy is checked |
| 6 | $X$ | $Y$ | – | Clear the right bank |

Here $X,Y$ in the table stand for $H(x),H(y)$ respectively. In each row the two checked records must still satisfy the two mutuality equalities. Each step in either direction is a parallel copy, a clear or a change of control bits. The checked copy determines its duplicate, which proves reversibility on legal words even if $x=y$. Distinct stages have distinct codes.

After stage 6, grow $C=H(F(y))$ by Section 2, keeping $A=H(x),B=H(y)$ and the mutuality checks. The starting empty words of the two growth chains are identified with stages 0 and 6 respectively. Equivalently put in separate coded copies with identity data moves. The final triple is the one for $Z(y)$ because $G(y)=x$.

This part is independent of reachability from zero. The two checked labels of any legal inner state identify its unique ordered pair, so a detached component cannot contribute an unfinished segment.

## 4. Principal words, flags and the origin

At a complete triple define

```math
 o(x)=[G(F(x))=x],\qquad i(x)=[F(G(x))=x],\qquad z(x)=[x=0].
```

These flags require comparisons across $n$ bits. Store all three running conjunctions over the first $j$ bit positions. To make them from scratch, use a unary clock from zero to $n$ and append one triple per step, beginning with the empty conjunction true. The relevant pairs of bits come from fixed positions of the three full banks. Test every present recurrence separately and require absent entries zero. Deletion in the other direction needs only clearing. A principal word includes the complete histories.

Use three distinct types of such paths between the plain triple and a principal word.

* The **departure** path runs from the principal word down to empty histories and then to the start of the erasure in Section 3. Require the outgoing equalities for all bits at each word on this path.
* The **arrival** path runs from the end of the growth in Section 3 through increasing histories to the principal word. Require all incoming equalities.
* The **initial** path similarly increases histories for the triple with central input zero, checking that zero input bitwise.

Use separate phase codes for the three types. A step joining complete histories to the principal word, or an empty history to its adjoining segment, can keep all bank data unchanged. Thus no scan phase needs to branch on a global equality. At the principal word use the final stored flags. Enable $f$ precisely for $o(x)=1$, choosing departure. Enable $g$ precisely for $`i(x)\lor z(x)=1`$, choosing initial for zero and arrival otherwise. The alternatives are disjoint since $G(0)=0$ and $`F(0)\ne0`$. Use the all-zero proposal on a disabled direction.

The intermediate origin $O$ is the all-zero word. Place a separate nonzero blank phase immediately after $O$ with all banks still empty. From blank grow $B=H(0)$, next grow $C=H(F(0))$, then duplicate $B$ into $A$ as in stage 1. In the next step check all three banks in full. This is the initial triple since $G(0)=0$. Connect to the initial history path. Use separate phase codes for all these steps and check the indicated fixed inputs. The reverse moves exist, including removing the duplicate, because the two records at zero agree. At $O$ only $f$ is enabled and $g(O)=O$. Every other intermediate besides the principal words has both moves enabled.

The local tests force every described word to be the indicated one, by induction on prefixes and histories. Conversely all indicated words pass. Use distinct tags when identical data occur in distinct roles and prescribe zeros for every unused bit. Each chain step has the indicated inverse. Its boundary with a principal word agrees exactly with the enabled flag there, since a path with an incorrect port is rejected by a bitwise equality. This proves property 1. In particular $Z(0)$ is internal, and every other $Z(x)$ has the original two incidence flags. Isolated labels produce no answer.

## 5. Read and cost audit

Separate **syntax** from **read correctness**. Syntax includes all clock, phase, mask, use, equality of duplicates, fixed input and required-zero checks. All those tests can ignore the external reads completely. Consider even two syntactically correct words related by the prescribed update using arbitrary external read bits. The following facts use the prescribed positions of the changes, so they hold before proving the stored prefix values correct.

| Step | Effect on a read |
|---|---|
| Arm or disarm a pending gate | Only that mask changes. Both use bits for it are zero. In read order the old mask is zero. |
| Become ready or reverse this | No mask or data change. |
| Append or remove a wire | The bank changes at this wire alone. A gate with a common active mask reads a strictly earlier wire, including the pending gate itself when its value is being appended or removed. A later gate is still masked off. |
| Copy or clear a duplicate | Only the duplicate bank changes. It is unused on both sides, and the old record in read order is empty or a duplicate. |
| Exchange checks, scan flags, change a phase | No mask or bank data change. |

Thus for any unchanged mask the actual masked reads agree. For a changed mask neither side uses that read. If the old mask in read order is one, the stored operand of the old duplicate gives the old read once the corresponding checked record is valid. The two possible nonempty retirements in forward read order are clearing the duplicate in $B$ or $C$. In backward read order it is removing the duplicate in $A$, including at the initial copy. This also shows why we cannot just overwrite the bank whose data are still needed. There is a step with both copies present before changing which one is checked.

Implement each wire operation for all phases by a fixed finite selection among constant-size circuits. Gate comparisons and gate insertions select among four bits from $D$ by two operands. For any use of a read, including the extension rule, insert a separate gate $`v_i\land r`$ upstream. No shift of the read itself is needed. Take a primary bit $p$ for being outside $O$, check it against the phase and use $`p\land D_j`$ for every use of a truth bit. At $O$ no truth or read computation is needed. Ensure all use bits of $O$ are zero. The phase code alone and the zero tests enforce this state even on corrupt input. All values of the circuit at $O$ are independent of the parameters. This proves properties 2 and 3 including the full trace assertion.

For later control signals, the ordered fixed circuit can also output the following with constant extra depth and $O(s)$ added gates. Consider a step $`X\to Y=f(X)`$ with $X=g(Y)$. From $Y$ and its computed $g(Y)$ output the following bits.

* For every physical bank bit and mask, output the XOR of its two values.
* For each read output the mask XOR $u$. Also output $u$ AND the old mask in read order AND the old stored operand. In forward read order the old record is in $g(Y)$ and in backward read order it is in $Y$. Only the fixed operand position of this gate is needed.
* Output both indicators for each specified bit and its complement, gated by $p$, and likewise for the current and predecessor bank data and masks. Concretely the pair for $b$ is $`(p\land\neg b,p\land b)`$. Gate the raw control outputs by $p$ too. On a legal edge $`Y\ne O`$.

The same circuit at $X$ can output indicators for its own bank data and masks. All these signals are zero at $O$. There are $O(s)$ primary bits, flags, gates and separate tests, each on a bounded number of fixed positions or guarded parameters. Positions of prefixes, duplicates and the two kinds of scans have direct indices in wire or bit order. The depth and number of slots per wire are independent of $n,s$. Parameter fan-out in this **fixed** circuit is free to be large. The physical register implementing each parameter and its incidence on the actual printed maps are charged separately.

The use of local checks on partial traces follows [Rubinstein, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550v2#page=22) and my earlier [six-evaluation construction](../bit-map-cost/transfer.md#1-a-graph-with-local-legality-tests). The proposed change is the use of three banks with a direction per bank. The ordered circuit alone does not give the printed occurrence bound. In particular substituting the variable names into every check would lose it.

## 6. Checks

From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-copies/Banks.lean` with Lean 4.19.0. [Banks.lean](Banks.lean) checks all transitions of the seven-row table, including which copy is old in read order, and that one checked copy of each record is present in every row. Theorems `moves` and `anchors` report `propext`. Theorem `stable` verifies the ordered-parent argument for unchanged masks without a premise about the changed data value. It reports `propext` and `Quot.sound`. Theorem `guards` verifies agreement of both gated reads on substituting one end's parameters for the other, assuming disagreements disable both uses. It reports `propext`.

Run `python3 -B banks_check.py` here. [This replay](banks_check.py) uses two input bits, two buffer gates with repeated arguments and four output gates reading those buffers in both orders. It instantiates all 3,072 source-valid pairs of maps on four labels. Distinct intermediate tags include the phase and the length of the prefix or history. No extra identifier for an edge is included. The test checks the intended paths for conflicting neighbours, endpoint flags and colour, and compares active read values and corrections on each step in its assigned orientation. It checked 384,000 steps with 414,720 individual mask changes, including 52,224 departing ones. The paths include 384 source loops. This enumerates the intended paths only. Exhaustiveness on corrupted intermediate states uses the handwritten argument in Sections 2–5. The experiment is independent of the final two-input compiler.
