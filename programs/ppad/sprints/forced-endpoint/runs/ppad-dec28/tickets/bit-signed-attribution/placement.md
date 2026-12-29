# What Section 4 already gives after a change of coordinates

[Alternative obligation](../../../../../../OBLIGATIONS.md) · [Lean](Placement.lean) · [Finite tests](placement.py) · [Board conventions](data.md#conventions)

**Deduction using an external preprint.** The signed endpoint bijection in Kontogiannis, Panageas, Pollatos and Yan (KPPY) already suffices for the graph-to-board direction with no port cap, no supplied face, constant box side and radius zero. One can keep the exact number of faces, with the answer obtained from side and sign. With succinct box side one can instead put **every** face in the literal answer half. Both conclusions need a uniform change to the input and boundary, given below. This is an alternative derivation for attribution. It does not verify the local layout proofs.

## Prior input

Use [KPPY, v3, 26 October 2026, Definition 2.4](https://arxiv.org/pdf/2609.23879v3#page=14) and [§4.1, pp. 19–23](https://arxiv.org/pdf/2609.23879v3#page=19), especially [Lemma 4.3, (20)–(21)](https://arxiv.org/pdf/2609.23879v3#page=23). This is an external preprint premise. The input has $`P(0)=P(S(0))=0\ne S(0)`$. The graph keeps reciprocal nonself arrows. Removing a mutual loop does not create an endpoint. The paper's search task asks for a forward failure. The geometric lemma lists **all** sinks and noncanonical sources of this graph, including disconnected components. This last property is the one used here.

For $L$ vertices, a power of two, put $`M=32L`$. Their Boolean colouring circuit on the square $`[0,M]^2`$ gives one full triangle per such endpoint and no others. Each cell has the northwest to southeast diagonal. At vertex $u$ set $`a=(9u+3,9u+3)`$. In colour order $`0,1,2`$ the coordinates are

```math
\begin{aligned}
\text{source:}\quad &a,\quad a+(-s,s),\quad a+(-s,0),\\[0pt]
\text{sink:}\quad &a,\quad a+(-s,s),\quad a+(0,s).
\end{aligned}
```

Here $`s\in\{-1,1\}`$ is the sign of the outgoing difference $`S(u)-u`$ for a source or the incoming difference $`u-P(u)`$ for a sink. Their [Lemmas 4.4–4.5, pp. 27–28](https://arxiv.org/pdf/2609.23879v3#page=28) turn this into a signed zero correspondence. In the original colour order the integer determinants are positive at sources and negative at sinks. The field index uses the opposite signs. We use only the discrete colouring. There is no appeal to an analytic degree computation.

Two conventions prevent direct substitution. All these points in the original square have both coordinates below $16L$, even for the largest index. Reading its midpoint side would always say the same thing. The original left edge also contains a whole string of labels $`0,1`$, while the printed rectangle has just two special exterior vertices.

## Specify a half before applying the colouring

Start from a [common-bit graph](https://github.com/amcnamara/research-complexity/blob/8ec3ec3ec14642002894a06d3b02284d30028c07/programs/ppad/CONTROL.md) on $`V=2^k`$ vertices, $`k\ge1`$. Let $E$ count other endpoints. Let $`\lambda(v)`$ be a circuit specifying the desired physical half for vertex $v$, right for one. Give zero index zero and set

```math
u(v)=\begin{cases}v& v\ne0,\ \lambda(v)=1,\\ V+v& v\ne0,\ \lambda(v)=0.\end{cases}
```

Take $`L=2V`$. Invert a candidate index by its low $k$ bits and check by re-encoding. Transport the two proposals on the image and use loops elsewhere. This preserves the exact endpoints and strict source. The map need never find an endpoint. It can evaluate a label on a candidate using its local proposals.

Set $`W=72L`$, $`r=W+9V`$ and $`l=r-M`$. Embed every old vertex by

```math
(i,j)\longmapsto (X,Y)=(r-j,i+2).
```

Rotate the square this way and swap labels zero and one, retaining two. Rotation sends the old diagonal to the required southwest to northeast diagonal. It preserves orientation, and the swap negates the determinant. Each sink therefore yields a positive face, each other source a negative one. At an endpoint $`9u+2\le j\le9u+4`$. Thus all its vertices have $`X\ge W+5`$ for $`u\lt V`$ and $`X\le W-2`$ for $`u\ge V`$. There is no ambiguity from cells on the seam.

## Match the inlet with one added row

Use the prescribed outer edge at $`(W-1,0),(W,0)`$. In row $`Y=1`$ on $`l\le X\le r`$ put zero for $`X\lt W`$ and one otherwise. Fill every remaining unassigned vertex with two.

* By [KPPY, (Coloring), pp. 22–23](https://arxiv.org/pdf/2609.23879v3#page=22), the row $`Y=2`$ on the same interval is binary, stepping from zero to one at $`r-3`$. This follows from $`i=0`$, where $`j\le3`$ was zero before the swap. Hence all cells between these rows within the interval use only two labels. At the ends the two rows have identical endpoint labels, so adjoining cells have at most two labels as well.
* Between rows zero and one, the two steps occur at the same column. The central cell is binary. To its left only zero and two occur, to its right only one and two. Neither end column is an outer vertical wall.
* On the other three edges of the old square the colour is two except at the two corners already used in row two. This follows from the route bounds and boundary cases in (Coloring). Each outside cell next to those three edges sees at most one non-background colour.

In particular the extra row does not create a triangle. All original faces survive and $`F=E`$. The entire square lies strictly between $`W-36L`$ and $`W+36L`$ horizontally, below height $36L$.

## Which promise is preserved?

1. **Literal half.** Set $`\lambda(v)`$ to the first bit. Choose $`S=36L`$, $`t=2`$, $`R=0`$. All full faces occupy a single box on the answer side, including every cancelling pair. Its charge is one by the total boundary. Hence $`d=b`$ for common bit $b$. Here the side alone works on every answer.
2. **Constant side with a decoder.** Use $`S=36`$, $`t=2L`$, $`R=0`$. Put each sink on its bit side and each nonzero source on the opposite side, by taking its bit XOR the local source indicator. Let $h$ count nonzero sources, so there are $`h+1`$ sinks. For $`b=1`$ all right faces are positive and $`d=h+1`$. For $`b=0`$ all right faces are negative and $`d=-h`$. Within each half every face has the same sign. Every occupied box is therefore charged, irrespective of the number of terminals that share it. On any full face, take its side XOR its negative-sign indicator. This recovers $b$, even when its literal half differs from the answer.
3. **A supplied negative face on a long side.** Use two copies, keeping the first zero as the source and reserving the second zero as a known noncanonical source. In the literal construction put the second zero on the left and both copies of every original nonzero vertex on their bit side. One explicit indexing uses $`V'=4V`$, $`L'=2V'`$ and copy names $`v,V+v`$ for every original $`v\ne0`$. Re-encode both names by the original bit of $v$ using the primed half threshold. Give the second zero index $`L'-1`$, greater than all other used indices, so its outgoing direction is always $`-1`$. Use loops on unused indices and the same rotation with the primed sizes. Equation (21) now specifies a fixed negative face to supply. With $`t=2`$, $`S=36L'`$, $`R=0`$ all faces in each half lie in one box. The charges are $`1-2b,2b`$ from left to right, with $`F=2E+1`$. At $`b=0`$ the right half is empty. At $`b=1`$ both boxes are charged. This is the two-copy observation of [the three-face case](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/small.md#what-three-faces-allow-on-a-long-side) with the same calculation for arbitrary $E$.

The third map constructs a board with a known input face. Its known face alone says nothing about the answer. A supplied-instance decision must work for **every** supplied full face. One efficiently supplied choice is enough for the hardness direction. The second map has no such choice in general. For polynomial box side and a large allowed radius, the [earlier tripling construction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#what-changes-when-a-face-must-be-supplied) also applies to item 2. Two forward copies and one reversal, joining the reversed zero to the second forward zero, leave at least one source other than zero and at least one sink. Retain the old bits as labels, using the new directions for placement. Both halves are charged. Add a fixed diagonal pair of opposite signs in the blank bottom right box at offsets $`(4,4),(5,5)`$ from $`(W+36L,0)`$ using the enlarged graph's $L$. This lies beyond the rotated square. Supply either face and use $`R=t-1`$ to cover the new neutral box. Then $`F=3E+2`$.

## A test the conversion fails

The same graph tests both the port cap and a literal local label. On $`V=16`$ take $`0\to8`$, $`11\to9`$, $`12\to10`$, with self defaults. Every answer has first bit one. In item 2 the three sinks have $`u=8,9,10`$ and all fall in the fine box with column $`W/36+1`$ and row $2$, numbered from zero. Its charge is three. It must have at least three perimeter ports. The first sink has positive incoming difference and the other two have negative incoming difference. The transformed sink offsets put label zero at the southwest vertex in the first case and one in the other two. Thus even this unanimous instance fails the literal southwest-label requirement. The [two-port layout](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md) supplies additional structure. This example concerns this change of coordinates only.

## Printed cost and verification

For graph and label circuits with $f$ binary gates and width $k$, the wrapper including the local colouring uses $`O(f+k+1)`$ gates. The bound uses the [unit-edge tests, switch and nearest-edge rule](https://arxiv.org/pdf/2609.23879v3#page=21). Each site inspects a constant stencil with a constant number of proposed incidences. Checking a candidate, re-encoding its neighbour and computing the original source indicator use constantly many circuit evaluations, with no recursive access to transformed labels. Division with remainder by fixed integers, shifts, comparison, addition and subtraction on $`O(k+1)`$ bits cost linear gates by digit recurrences. Squared distances here compare only bounded offsets. The geometry, gate indices and any supplied address cost $`O((f+k+1)\log(f+k+2))`$ bits in the [printed format](data.md#encoding-and-coverage). Explicit fixed-locality truth tables give $`f=O_K(k)`$ after expansion. The length calculation and boundary change are deductions here, conditional on the preprint's interior lemma.

[Placement.lean](Placement.lean) checks the two added strips for every column, the offset determinants, the footprint inequalities and the strict half tests. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` or subsets. [placement.py](placement.py) tests 261,704 strip triangles and 8,140 endpoint patterns from (21) at input widths one through nine, plus the three-sink example. Neither check establishes the preprint's interior construction, circuit cost or a linked proof verdict.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-attribution
python3 -B "$d/placement.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Placement.lean")
```
