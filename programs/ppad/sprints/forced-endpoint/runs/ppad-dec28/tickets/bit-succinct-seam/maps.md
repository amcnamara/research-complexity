# Printed signed degree and strict circuit majority

With no bound on perimeter length, the printed promise decision in [the box construction](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#printed-decision) is **PP-complete under deterministic polynomial-time many-one reductions**. Hardness holds for each fixed $t\ge2$ and $R=0$. The input can include any one full triangle. In the hard family every full triangle address is independent of the circuit's truth table. Even the distinguished path is fixed and consists of just one edge.

For a promise, completeness here means that one total language in PP agrees on both promised sides, and every language in PP maps yes and no instances into those respective sides. We impose no test of the geometric promise on the separator. We prove both directions with explicit gate counts. A cap on the signed count has a different effect from a cap on a geometric size.

## Inputs and conventions

Set $S=36m$, $W=tS$ with $m\ge1$, $t\ge2$ and $0\le R\le t-1$, all integers. Use vertices of $`[0,2W]\times[0,W]`$, all unit diagonals southwest to northeast. Override exterior labels to $2$ except $`(W-1,0),(W,0)`$ labelled $0,1$ respectively. On an interior vertex a circuit's outputs $`(h,l)`$ encode $2$ if $h=1$, otherwise $l$. Use coordinate widths $`p=\ell(2W)`$ and $`q=\ell(W)`$ where $`\ell(v)`$ is the ordinary binary length, including one bit for zero. Thus $p=q+1$. Wires for the horizontal coordinate precede the vertical ones, low bit first within each.

Triangles with three distinct labels are *full*. Counterclockwise cyclic order $012$ gives sign $+1$ and $102$ gives $-1$. Nonfull faces contribute zero. Partition cells into $`S\times S`$ boxes from the origin, assigning a triangle to the box of its cell. A box is occupied if it contains a full triangle and charged if its sum is nonzero. In each half all charged boxes must agree in sign, and each occupied box must have a charged one in the same half within Chebyshev distance $R$ in box indices. The decision is $`[d\gt0]`$ for the right sum $d$. In the supplied-answer version a further promise gives the address of **any** full face, with no restriction to the source path.

A gate list has $i$ input wires plus two fixed wires numbered zero and one for the Boolean constants. There are $g$ topologically ordered gates, each with a four-bit truth table in order $00,01,10,11$ and two indices of earlier wires. Repeated inputs and unrestricted fan-out are allowed. For $o$ output indices define

```math
\begin{aligned}
w(i,g)&=\lceil\log_2(i+g+2)\rceil,\\[0pt]
B(i,g,o)&=i+g+2+g(4+2w(i,g))+o\,w(i,g).
\end{aligned}
```

These are exact index width and length with $i,g$ in unary each followed by a zero, all indices in fixed width and $o$ determined by the problem. This explicitly charges even unused inputs. Print each of $S,t,R$ by its unary binary-length prefix, a zero and its binary digits. The geometry header costs $`H=2(\ell(S)+\ell(t)+\ell(R))+3`$, counting all fields. The complete length is $N=H+B(p+q,g,2)$, plus $p+q+1$ bits if a cell and triangle index are supplied. A syntax error may map to a constant no instance. Labels at out-of-range addresses are immaterial.

The source is an explicit list of length $B(n,f,1)$ for a Boolean circuit $C$ on $n$ bits. Put $`M=2^n`$, let $A$ count accepting words and write $G=2A-M$. Strict majority accepts exactly for $G\gt0$, including rejection of ties. This circuit problem is PP-complete directly from polynomially many fair bits and a deterministic polynomial-time acceptance test. One direction evaluates a random word. For the other, fix the input of a PP machine, pad to its polynomial coin bound ignoring unused bits and unroll its deterministic test as a Boolean circuit on the coins. For example, a bounded tape array can update every cell from a fixed neighborhood for each step, carrying the head and state and freezing halted configurations. This is a uniform polynomial-size construction. Unused coins multiply both counts equally. Zero input bits also make sense, with a single empty word.

## From a circuit to two occupied boxes

Choose $S=36M$, $R=0$ and any fixed $t\ge2$. Give every interior vertex label $2$ except the following pairs at $x=W$. Use heights $4i+2,4i+3$ in increasing order.

| Slot | Labels upward | Contribution on the right |
|---|---|---|
| $`0\le i\lt 3M`$ | $`z,1-z`$ with $`z=C(i\bmod M)`$ | $2z-1$ |
| $i=3M$ | $0,1$ | $-1$ |

The two intervening labels between successive pairs are $2$. The first pair lies above row one and the last height $12M+3$ is strictly below $S$. No pair reaches a horizontal box boundary. The only nonconstant exterior edge with labels $0,1$ goes into the lower triangle of cell $`(W-1,0)`$. Its third vertex has label $2$, so this face is a fixed positive answer in the left half. No other edge from that exterior pair has both labels $0,1$.

Every other edge with both labels $0,1$ is a vertical pair just specified. Write $y=4i+2$. Its adjacent faces in counterclockwise order are

* the lower triangle of $`(W-1,y)`$ with word $`(2,z,1-z)`$ on the left,
* the upper triangle of $`(W,y)`$ with word $`(z,2,1-z)`$ on the right.

Use $z=0$ on the last pair. The signs are opposite. These two faces form one directed arc from negative to positive under the [oriented crossing rule](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#implication-to-ordinary-directed-search). A full triangle must contain such an edge, so the list is exhaustive. There are $6M+3$ full faces. Each of the two occupied boxes touches the bottom of the seam, with indices $`(t-1,0)`$ and $`(t,0)`$. Even the bottom corner contributes only the stated left answer. All other boxes are empty.

```math
d=3G-1,\qquad 1-d=2-3G.
```

For $G\le0$ these totals are respectively at most $-1$ and at least $2$. For $G\ge1$ they are at least $2$ and at most $-1$. Both boxes are charged on every input. The target is one exactly for strict majority. Using the unshifted gap would leave the right box neutral at a tie and the left neutral at $G=1$ whenever both boxes are occupied. The three copies and fixed bias also handle a constant circuit on the empty word.

**Printing cost.** A test for equality of a $u$-bit variable to a constant uses $u$ gates. Start at true and conjoin agreement with each bit by one truth table. Strict comparison to a constant also uses $u$ gates. Scan low bits first starting at false. For a new bit $x$ update the old flag $a$ to $`a\land\neg x`$ at a constant zero and $`a\lor\neg x`$ at a constant one. The highest differing bit decides.

Use $`i=\lfloor y/4\rfloor`$ by wiring. Copy $C$ once on the low $n$ bits of $i$. Let $`D=[i\lt3M]`$, $`T=[i\lt3M+1]`$ and $E=[x=W]$. These constants fit their widths. With $`y_j`$ denoting bit $j$ of $y$, print

```math
h=\neg((E\land y_1)\land T),\qquad l=(D\land C(i\bmod M))\mathbin{\oplus} y_0.
```

This uses $`g=f+p+2(q-2)+4=f+p+2q`$ gates and exactly $H+B(p+q,g,2)$ bits before the optional address. In particular $`q=n+\ell(36t)`$. The same input wires serve all three copies in the grid. No truth table of size $M$ is printed. The complete construction only computes binary constants, copies records, substitutes indices and emits the listed gates.

## From any gate list to strict majority

Give a directed edge weight one for $01$, minus one for $10$ and zero otherwise. The counterclockwise triangle sum equals its sign. Interior contributions cancel in pairs, so on the right the sole possible net contribution is from traversing the seam **down**. This argument holds on every syntactically valid board without either box promise. For the upward pair at heights $j,j+1$ let $`e_j`$ be $+1$ on $10$, $-1$ on $01$ and zero otherwise. Pad $`e_j=0`$ for $j\ge W$. Thus

```math
d=\sum_{j=0}^{2^q-1} e_j.
```

Use $q$ input bits for $j$ and one for a coin $u$. When the effective labels are both binary and different on a live row $j\lt W$, return the lower label. Otherwise return $u$. Exactly $`1+e_j`$ of the two coin settings accept. There are $`2^q+d`$ accepting words out of $`2^{q+1}`$. The gap is exactly $2d$, including a rejecting tie when $d=0$. In particular a true right total one accepts. The promised address may be ignored.

Here is the gate count for this circuit on $q+1$ inputs.

| Operation | Gates |
|---|---|
| Increment $j$ modulo $`2^q`$ with one XOR per bit and all but the last carry | $2q-1$ |
| Evaluate at $`(W,j)`$ and $`(W,j+1)`$ by two copies, substituting constants | $2g$ |
| Test $`j\lt W`$, $j=0$ and $j=W-1$ | $3q$ |
| At zero force the lower high bit off and low bit on. On the last live row force the upper high bit on | $3$ |
| Conjoin liveness with two high bits off and the XOR of the low bits | $4$ |
| Select the effective lower low bit or $u$ by two gated terms and an OR | $3$ |

All extra evaluations on padded rows are masked, including overflow. The result has $2g+5q+9$ gates and $B(q+1,2g+5q+9,1)$ bits. Since $q$ is bounded by the binary lengths of $S,t$ together, this is uniform polynomial time on the printed input. The total extension uses the seam test after syntax checks and rejects malformed strings.

## Which observations change the result?

* **Printed extraction.** A polynomial-time separator can ignore the supplied answer. Conversely the forward map can supply the lower triangle of the bottom exterior cell, including its labels, orientation and complete one-edge path. Its address and labels depend only on public geometry. Thus a procedure correct for every supplied answer would decide strict circuit majority. Even the address of either face of any prescribed seam pair works in the reduction. If its labels are required, evaluating $C$ on one word suffices. The argument proves PP-hardness for all-answer extraction. It makes no claim about a cooperative choice of endpoint encoding extra information.
* **Oracle extraction on the image.** Remove the list and charge one query for each vertex label, including preprocessing. All Boolean tables on the $M$ words occur. Each query reveals at most one selected table bit or its complement. The bottom answer is fixed. Reading the lower label of one copy per word suffices. For the lower bound give consistent replies on repeats, and on the first $M-1$ distinct table bits reveal exactly $`\lfloor M/2\rfloor`$ ones in a preset order. At each earlier prefix both completions of the final bit remain possible by continuing this sequence. Those two choices give opposite decisions. Hence the exact deterministic worst-case cost on the image is $M$, also with the fixed path supplied. This decision-tree argument says nothing about reading the circuit.
* **Printed price of an arbitrary answer.** Validity of a given address costs at most three label evaluations, with the exterior override. Finding a valid answer on the forward family is immediate. Reading a vote by scanning the corresponding perimeter can cost exponential time in coordinate width. The PP classification comes from the two maps, independently of this scan.

## A restriction on the count

Consider total languages reducible by polynomial-time maps whose outputs always satisfy the promise. If the outputs must additionally have $`d\in\{-1,2\}`$, the resulting class of languages is exactly **SPP**. The same characterization holds with $`\lvert d\rvert\le N^c`$ instead, for any fixed positive integer $c$. Both assertions allow the optional supplied answer. This concerns the languages reducing into the promise. It does not assert the existence of a total SPP separator for all instances of that promise.

To prove the upper direction, the signed edge sum above is a GapP function, the difference of two counts of polynomial-time predicates. After composing with the reduction, it has polynomially bounded absolute value on *every* source string. Shift by a polynomial bound $B$ on that absolute value to put it in $`[0,2B]`$, and test whether it exceeds $B$. This is Gap-Few, equal to SPP by [Fenner, Fortnow and Kurtz, Theorem 5.9, pp. 17–18](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=17). Equivalently use their binomial indicator on p. 10 for each accepting value and sum. Applying that argument directly to all board descriptions would lose the range guarantee on off-promise inputs.

Conversely, for a language in SPP take a GapP function equal to its characteristic bit, as in [Definition 5.1](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=14). Write it as the sum of a polynomial-time function on fixed-length words taking values $-1,0,1$. For example, encode computation branches with one designated padding of each shorter branch and give invalid encodings value zero. Unroll the predicate as above with output bits $z$ for positive and $a$ for active. In every data slot omit the pair entirely when $a=0$, leaving both labels $2$. Keep the bias. The same computation gives $d=3G-1$, now with $G$ the signed sum in $`\{0,1\}`$. The two charged boxes and the exterior answer persist. If the signed circuit has $f$ gates and two outputs, substitute $`T\land(\neg D\lor a)`$ for $T$ at a cost of two gates. This map uses $f+p+2q+2$ gates with the same header. It proves the lower direction already for fixed $t$ and $R=0$.

## Finite replay

Run `python3 -B replay.py` in this directory. [The check](replay.py) serializes and reparses the gate lists, checks their lengths, evaluates every seam coin pair and inspects every unit face. It covers all Boolean tables on zero through two input bits and all signed tables on zero or one bit at $t=2$, with the empty-word cases repeated at $t=3$. The 24 Boolean boards have 528 full faces and eight ties. The 15 signed boards have 141 full faces and five ties. Another 75 reverse controls include raw code $11$, totals zero and one, and padding. These computations audit the formulas on small inputs. The two general reductions are hand proofs.
