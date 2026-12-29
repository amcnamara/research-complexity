# Independent check of the signed threshold on a succinct grid

CHECK · [Alternative obligation](../../../../../../OBLIGATIONS.md) · [Pinned parent](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md#L5-L18) `bit-succinct-seam` at `c0b6412568df691ae070706fa38f1510439fa803`

| Claim | Verdict | Scope |
| --- | --- | --- |
| (i) Unrestricted signed count | **Confirmed** | There is a total $`\mathrm{PP}`$ language agreeing on the promise. Every total $`\mathrm{PP}`$ language maps into the promise, already at $t=2$ and $R=0$ with a fixed valid supplied face at each length if required. |
| (ii) $`d\in\{-1,2\}`$ | **Confirmed** | The total languages admitting promise-preserving maps are exactly $`\mathrm{SPP}`$. A single cubic binomial coefficient suffices for the upper inclusion. |
| (iii) $`\lvert d\rvert\le N^c`$ | **Confirmed for every fixed positive integer $c$** | The total languages admitting promise-preserving maps are again exactly $`\mathrm{SPP}`$. The bound applies on the entire image of each such map. |

Each row covers **both** the bare board and the board with any valid full triangle supplied. Maps are deterministic, uniform, polynomial-time many-one maps. No box promise needs to be recognized. In (ii) and (iii) the characteristic gap is for the reducing language. The proof gives no total $`\mathrm{SPP}`$ extension on all board strings.

**Independent test.** Before disclosure I recorded earlier exposure to the sprint, the endpoint model, agreement, locality two, shared parity, ordered gates, unary mass, the three-to-one bound and general signed counting. I did not recall seeing a proof of these assertions. I tested the sign against directed box perimeters, concentrated on the exceptional corner and ties, and checked the range conversions by counting signed tuples and taking integer differences. The assignment covers the first two rows of the parent's table. The separate reductions involving polynomial box side, graph routing and locality are outside this verdict.

## (i) A total extension and a promised image

Use the [printed conventions](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#L7-L24). The grid has $2W$ by $W$ cells, $W=tS$, $S=36m$, with $`m\ge1`$, $`t\ge2`$ and $`0\le R\lt t`$. Every cell is cut southwest to northeast. Its two triangles belong to its box of side $S$ in the partition from the origin. A full triangle has three distinct colours and contributes $+1$ for counterclockwise cyclic order $012$, otherwise $-1$. Other triangles contribute zero. The left and right halves meet at column $W$. In each half the nonzero box sums must agree in sign. Every box containing a full triangle must have a box of nonzero sum in its own half at Chebyshev distance at most $R$ in box indices. The question is whether the right sum $d$ is positive. Set $`p=\ell(2W)`$ and $`q=\ell(W)`$ for ordinary binary lengths, with $`\ell(0)=1`$.

**Direct upper check.** Reject malformed encodings. For a syntactically valid input choose two $q$-bit offsets and a triangle bit, giving $`2^{2q+1}`$ equally likely addresses. If either offset is at least $W$, give the address weight zero. Otherwise evaluate the triangle in the cell with those offsets from $`(W,0)`$. Apply exterior overrides, interpret both $10$ and $11$ as colour two, and take the oriented sign, zero if nonfull. This sum is precisely $d$. It is a $`\mathrm{GapP}`$ function since the positive and negative addresses are separately checkable in polynomial time by three circuit evaluations. Set the gap to zero on syntax errors.

Take one extra fair bit. Accept on a positive address, reject on a negative address and use the bit on a zero. The accepting count is $`2^{2q+1}+d`$ out of $`2^{2q+2}`$. This tests strict positivity, including rejection at zero. It ignores any supplied answer after parsing. The coordinate widths, number of wire indices and cost of checking each gate are polynomial in $N$, even when the number of cells is exponential.

**Sign audit.** Give a directed edge weight $+1$ for $01$, $-1$ for $10$ and zero otherwise. On a counterclockwise triangle the sum equals its sign by the six full orders and cancellation on repeated labels. Both sides of a shared diagonal or internal edge traverse it oppositely. Hence a box sum is its counterclockwise perimeter weight. This is the two-dimensional case of [Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5).

The exterior is two except for zero at $`(W-1,0)`$ and one at $`(W,0)`$. Thus the whole sum is one. The right perimeter traverses the seam **downward**, and the other three sides of that perimeter have weight zero. An upward pair $10$ adds one on the right. The [pinned reverse map](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#L60-L81) therefore works too. Among two coin settings per $q$-bit row there are two acceptances on $10$, zero on $01$, one otherwise, including padded rows. The bottom and top overrides respectively force the lower colour one and upper colour two on the incident rows. This gives gap $2d$ even when the last binary increment wraps on a padded row. For a board with $g$ gates, the increment costs $2q-1$ gates, the two evaluations $2g$ and three comparisons $3q$. The overrides use three gates, the enable test four and the selection three, giving $2g+5q+9$ gates overall.

### Hardness, including the optional address

A machine for a total $`\mathrm{PP}`$ language uses at most $n$ coins for a length-dependent polynomial $n$. Unroll the bounded deterministic test on its coins with the source string hardwired. Fixing the tape and time bounds gives a uniform polynomial number of cell updates with constant-size logic per update. Unused coins are ignored, preserving the acceptance probability. Over the $`M=2^n`$ words use value $+1$ for acceptance and $-1$ for rejection. If $A$ words accept, then $G=2A-M$ is positive exactly on yes inputs. Below the same printer also allows value zero, in which case $G$ is the sum of all word values.

Take $S=36M$, $t=2$, $R=0$. In the interior keep background two except at column $W$. For slot $i$, use heights $4i+2,4i+3$. The first $3M$ slots take the value of word $`i\bmod M`$. Add one final slot of value $-1$. Use ascending labels $10$ for positive, $01$ for negative and $22$ for zero. The final height $12M+3$ is below $S$ even at $M=1$. Row one and the two intervening rows between successive slots are background.

A full face needs an edge joining zero and one. The bottom exceptional edge has exactly the lower triangle in cell $`(W-1,0)`$, with counterclockwise labels $012$. In particular no diagonal from the exceptional vertices reaches a slot. Every other such edge is vertical in an active slot. If its upward labels are $a,b$ and lower height is $y$, the two counterclockwise words are $`(2,a,b)`$ in the lower triangle at $`(W-1,y)`$ and $`(a,2,b)`$ in the upper triangle at $`(W,y)`$. Their signs are minus the slot value and the slot value respectively. No inactive slot adds either face. This accounts for the seam on a vertical box boundary and rules out full faces in all other boxes.

The only occupied boxes have indices $`(t-1,0)`$ and $`(t,0)`$. Their sums are

```math
d_{\mathrm{left}}=2-3G,\qquad d=3G-1.
```

For $`G\le0`$ the left sum is at least two and the right at most minus one. For $`G\ge1`$ the left sum is at most minus one and the right at least two. In each half the sole occupied box has nonzero sum and covers itself at radius zero. Removing both the tripling and the final slot can violate coverage on the right at $G=0$ and on the left at $G=1$. The anchor at the bottom remains a valid supplied face even when the decision changes. Its validity suffices because a reduction chooses the supplied address and the upper test works for **every** valid one.

### Printing the labels

I checked the [compiler](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#L26-L58) with a fixed circuit shape for each source length. Let $f$ be the number of gates in the word test. Write $z$ for its positive bit and $a$ for nonzero activity, constant one for the Boolean test. For coordinate $y$ take $`i=\lfloor y/4\rfloor`$ by wiring. Feed the low $n$ bits of $i$ to one copy of the test. With $E=[x=W]$, $`D=[i\lt3M]`$ and $`T=[i\lt3M+1]`$, the two output bits are

```math
h=\neg\big((E\land y_1)\land T\land(\neg D\lor a)\big),\qquad l=(D\land z)\mathbin{\oplus}y_0.
```

The low bits $`y_1,y_0`$ select the two heights and reverse the low colour on the second. In the last slot $D$ is false, so activity cannot erase the bias. Outside the enabled rows $h=1$ masks the low bit. Here $q=n+7$ and $p=q+1$, so both limits fit in $q-2$ bits, including the empty word case.

One two-input gate per scanned bit suffices for equality or comparison to a constant. For a low-to-high comparison, a new more significant differing bit determines the answer, and equality retains the previous flag. Thus $E,D,T$ cost $p+2(q-2)$ gates together. With $a=1$, use an AND and NAND for $h$, and an AND and XOR for $l$. Including the copied test gives $g=f+p+2q$. For signed words combine $T$ with the implication from $D$ to $a$ using two additional gates. There is no loop over words in the printer.

With $`i_0=p+q`$ inputs, $g$ gates and two constant wires, an index uses $`w=\lceil\log_2(i_0+g+2)\rceil`$ bits. Two unary size fields with terminators, the gate records, two output indices, the three length-prefixed integers and optional address give

```math
N=i_0+g+2+g(4+2w)+2w+2(\ell(S)+\ell(t)+\ell(R))+3+\epsilon(i_0+1),
```

where $`\epsilon`$ indicates a supplied address. This is polynomial in the original length. The printer substitutes constants for source bits without simplifying the circuit. Its geometry and the address $`(W-1,0,\text{lower})`$ are fixed for each source length. Choose strictly increasing coin bounds and nondecreasing unrolling sizes to ensure a fixed address at each output length as well.

## (ii) The two specified sums

A total language in $`\mathrm{SPP}`$ has a $`\mathrm{GapP}`$ function equal to its characteristic bit, as in [Fenner, Fortnow and Kurtz, Definition 5.1](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=14). Take a polynomial-time predicate on fixed-width words with values $-1,0,1$ summing to this function. In a computation-tree description, encode each branch once, forcing unused choice bits to zero and assigning weight zero to invalid or noncanonical encodings. Ignoring all trailing bits as for probability can change the gap. Unroll this signed predicate with the same length discipline as above. Its sum $G$ is either zero or one. The signed printer therefore gives the promised $d=-1$ or $d=2$, with the very same fixed bottom answer. This proves hardness in both modes.

Conversely, let a total language map into this promise and write $d$ for the right sum **after composition**. It is a gap on every source string by the address test. Add a single positive tag and count ordered selections of size three by the signed rule below. Their gap is

```math
\binom{d+1}{3}=\begin{cases}0&d=-1,\\[0pt]1&d=2.\end{cases}
```

This gives a characteristic gap without assuming closure under division by three.

### Why the signed rule works

Treat each nonzero address as a distinct tag, with a disjoint range of tags for any added positive constants. A term of order $j$ is a list of $j$ tags in nondecreasing order of their codes. Positive tags can occur only once, negative tags can repeat. Its sign is the product of the selected signs. All validity tests are local to this list, including recomputing a tag's sign. There is no need to find consecutive valid addresses or rank them. One empty list contributes one.

With $P$ positive and $Q$ negative tags including constants, the generating series for these counts is

```math
(1+X)^P(1-X+X^2-X^3+\cdots)^Q=(1+X)^{P-Q}.
```

This is a formal identity through any requested degree. Each positive tag has two choices and each negative tag has one choice per multiplicity. Sorting gives each choice exactly one representation. At nonnegative net count the coefficient is the ordinary binomial coefficient, even when the two populations are individually enormous. For example, four positives and one negative should give coefficient one in degree three. Requiring negative tags also to be distinct gives $4-6=-2$.

For polynomial $j$ a tag needs only a type and a polynomial-width index. Use fixed-width fields and a unique padding for unused fields. Invalid strings contribute zero. Such a signed sum is a gap, since positive and negative codes are separately checkable. Equivalently a nondeterministic counting machine gives a neutral code one accepting and one rejecting continuation.

## (iii) A polynomial bound on the absolute sum

Fix any positive integer $c$. Hardness follows from (ii), since the printed boards there have $`N\ge2`$. For the upper inclusion let $r$ map a total language into this version. For source length $`n_0`$ take an integer polynomial upper bound $`L(n_0)\ge1`$ on the output length. Set $`B=L(n_0)^c`$. Then **every** source string satisfies $`-B\le d(r(x))\le B`$. Use $B$ new positive tags to obtain $`u=B+d(r(x))`$ between zero and $2B$.

On the integer interval from zero to $2B$ define $`F(i)=[i\gt B]`$. Form successive forward differences by subtracting adjacent entries, with $`\Delta F(i)=F(i+1)-F(i)`$. The coefficients $`a_j=\Delta^j F(0)`$ are integers of absolute value at most $`2^j`$ by induction. The table takes $`O(B^2)`$ additions or subtractions on $`O(B+1)`$ bits. The shift by one equals the identity plus the difference operator, so its $u$-th power at zero gives

```math
F(u)=\sum_{j=0}^{2B}a_j\binom{u}{j}.
```

Terms above $u$ vanish. Apply the signed rule to order $j$, choose $j$ by a unique binary field and include an extra unsigned index smaller than $`\lvert a_j\rvert`$. Multiply the sign by the sign of $`a_j`$. Rejected indices and unused fields with nonzero padding have weight zero. A term uses at most $2B$ tags and $2B+1$ bits for the multiplicity index. Everything fits in polynomial length and is checked in polynomial time, including computing $r(x)$. Thus the right side is a characteristic gap.

For $B=1$ the resulting polynomial takes value three at $d=2$, outside that range. The range guarantee is essential to this argument. This is precisely the distinction in the [pinned bounded-count claim](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#L89-L95).

## Checks, sources and remaining scope

The class framework agrees with [Fenner, Fortnow and Kurtz, Proposition 4.2](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=11) for positivity and [Definitions 5.1–5.2](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=14) and [Theorem 5.9, pp. 17–18](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=17) for bounded gaps. I checked those pages and the [binomial indicators on p. 10](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=10) in the authors' copy. The finite-difference proof above verifies the needed special case independently. I checked the signed boundary convention in the cited v1 of the geometric paper. These comparisons use those versions and establish no priority.

The local search covered signed degree, seam, majority, binomial counting and gap classes. Program and history search found the parent and other counting comparisons. The history and DOI vector indexes reported staleness. Semantic paper results supplied no premise. The title and citation checks used arXiv 316 with updates through 25 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, and Crossref links from July 2026. The [1991 conference record](https://doi.org/10.1109/SCT.1991.160241) had 26 citing records and no local references. The [1994 journal DOI](https://doi.org/10.1016/S0022-0000(05)80024-8) did not resolve locally. Neither the [Sperner preprint](https://arxiv.org/abs/quant-ph/0505185) nor its [journal identifier](https://doi.org/10.1007/s00224-008-9121-2) yielded citation edges. This leaves historical coverage incomplete.

* [Box tests](boxes.py) compare face determinants with every directed box perimeter. All 96 signed boards passed, including all ternary word tables through two input bits at $t=2$, plus the empty-word cases at $t=3$. There were ten additional boundary controls, two failed unshifted examples and 576 coordinate checks up to 2,000 input bits. On general legal boards changing the vertex just above the bottom corner can move the sole answer to the right. The fixed answer claim is restricted to the constructed images.
* [Tuple tests](signed.py) explicitly enumerate the lists. There were 39 two-value tests and 461 bounded tests checking 2,741 coefficients. The controls distinguish repeated negative choices, canonical padding and out-of-range evaluation.
* [Boundary.lean](Boundary.lean) verifies the oriented triangle and rectangle identities, the right perimeter, and, given the background and bottom conditions in `Shape`, both face formulas, the anchor, the box indices and the two bottom sums in terms of the vertical edge count.
* [Signed.lean](Signed.lean) verifies inverse coefficient updates for tags of opposite signs, cancellation to a Pascal row under a nonnegative shifted count, the cubic test, finite differences, their coefficient bound and the bounded threshold identity. The axiom reports across both files use at most `propext` and `Quot.sound`.
* I replayed the [parent list proof](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/Seam.lean) and [gate checks](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/replay.py) at the pin. Lean checked slot aggregation and the reverse majority arithmetic using at most `propext`, `Quot.sound` and `Classical.choice`. The script passed 75 reverse controls, 24 Boolean boards with 528 full faces and 15 signed boards with 141 full faces. The printed compiler, its connection to the grid and list hypotheses, the interpretation of list coefficients by polynomial-time predicates and the complexity-class quantifiers remain hand arguments.

Run the independent checks and the two relevant pinned checks from the repository root.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-seam
python3 -B "$here/boxes.py"
python3 -B "$here/signed.py"
for file in Boundary Signed
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$file.lean"
done
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam
pin=c0b6412568df691ae070706fa38f1510439fa803
git show "$pin:$parent/Seam.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
git show "$pin:$parent/replay.py" | python3 -B -
```

**Decision.** Retain the three classification statements under `alternative`. A bound on the net count leaves the perimeter and the number of cancelling faces unrestricted. A transfer to a decision decoded from every endpoint would still need a construction proving that all those endpoints give the required answer. This review establishes no such transfer or class separation.
