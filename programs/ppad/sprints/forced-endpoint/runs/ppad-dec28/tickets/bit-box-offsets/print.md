# How many bits does a verifier read?

We count direct probes to individual bits **of the actual printed description** as well as label queries. The circuit may not be evaluated for free in arbitrary new ways. A label query returns the ternary value at one vertex and costs just one probe. Direct reads may target any gate table, wire index, header, or supplied address. A certificate is free to inspect, and preprocessing counts toward the probe budget. Between observations the computation can be arbitrary. The verifier may even be different for every public size and proposed bit. There must be a successful certificate for the true bit and none for the false bit on every legal instance.

For infinitely many lengths $N$, on ordinary synthetic prints of [the radius problem](https://github.com/amcnamara/research-complexity/blob/0891b35777fbaeb0070ab46fb7572ec47b7efce5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin/result.md#promise-and-length), we give the following obstruction. Set $`n=2^j`$ for sufficiently large $j$. There are families with

```math
 t=2^n,\qquad R=2^{j^2}=2^{(\log_2\log_2 t)^2},\qquad S=36,\qquad
 N=\Theta(nj^6)
```

on which **any** such verifier using at most $n$ probes in total requires at least

```math
 m\ \ge\ 2j^2-7j-45
```

certificate bits of fixed length. Allowing every shorter string costs at most one more bit in this bound. Thus even $`\Theta(N/\log^6 N)`$ probes can require $`2\log R-O(\log N)`$ certificate bits. These are ordinary gate lists with no external oracles. A polynomial-time verifier reading the whole print can in fact recover the answer **on this family** without a certificate.

## Geometry and the scale of the lower bound

Use the [integer current comparison](currents.md) and [the box routing](tiles.md#hidden-positions-on-the-fixed-board) with the following integer parameters.

```math
 \begin{aligned}
 Q&=4n,\qquad K=32Q^2,\qquad B=8K,\qquad D=8B,\\[0pt]
 r&=R/(2D)=2^{j^2-2j-16},\qquad J=t/(2R).
 \end{aligned}
```

For $`j\ge10`$ we have $`r^2\ge8Q(2Q+1)^2`$ and $`J\ge1`$. The public header is legal. Each label costs at most four current queries, since a single block's inward counts suffice. The graph part of the board has just two field types even with $J$ copies. In particular the address and local labels of the neutral supplied pair do not depend on the decision or hidden site.

Suppose for now that the extra print probes can be simulated independently of the currents, as justified below. If there are $M$ certificate words, the query bound gives

```math
 \begin{aligned}
 r^2&\le16M Q(2Q+1)^2\le 2^{13}Mn^3,\\[0pt]
 R^2&=(2^{16}n^2)^2r^2\le2^{45}Mn^7.
 \end{aligned}
```

Setting $`M=2^m`$ gives the claim. The [actual full population](tiles.md#hidden-positions-on-the-fixed-board) is $`2J+3`$, with exactly one dissenting vote. Its deficit $`2/(2J+3)`$ is smaller than $`2^{-N^\alpha}`$ for each fixed rational $`0\lt\alpha\lt1`$ at sufficiently large $j$, since $`\log J=n-j^2-1`$ and $`N^\alpha=o(n)`$. In particular any fixed margin below unanimity or the specified inverse-polynomial threshold holds. For a constant margin at most $`3/5`$ one can instead take $`J=1`$ and exactly five full faces.

## Small descriptions realizing the current transcripts

Use two separate interpolation arguments. The first shrinks the height data. The second controls what direct probes can learn from the fields of the gate list. The fields used in the arithmetic are ordinary finite fields of characteristic two. We require only their existence and the elementary interpolation property. A polynomial basis uses one fixed monic irreducible polynomial for each required degree. These choices are public, the same for every board at that size. The lower bound needs a family of input prints, with no uniform construction assumption on the verifier. All arithmetic is expanded into ordinary Boolean gates.

Set $`s=2j^2+5`$ and assign distinct elements of the field of size $`2^s`$ to the interior dual corners of the two types. Concatenate the type and padded corner indices. Boundary heights are always zero. There are fewer than $`4r^2`$ interior variables, and the field also accommodates $`4K`$ distinct low-bit patterns.

Take a polynomial of degree below $`2Q`$ with $`2Q`$ independent uniform coefficients in this field. On any $`u\le2Q`$ distinct corner addresses the evaluations are independent uniform field elements. Indeed fixing the higher coefficients arbitrarily, the first $u$ coefficients uniquely realize any prescribed vector by interpolation on those addresses. Compare [Servedio, 27 February 2024, Section 2.3, Claim 4](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4).

Use one mode bit in the variable data.

* For the proposed side draw the coefficients as above and output $K$ plus the low $`\log K`$ bits of each evaluation. Every source prefix has the required probability since it touches at most $`2Q`$ distinct interior heights.
* For an opposite input allow the low $`\log(4K)`$ bits as the height. Every reference prefix from [the comparison](currents.md#count-a-prefix-before-it-hits) can be realized exactly because its specified heights fit this range. Interpolate arbitrary field elements with these low bits at the touched corners. All untouched heights are then legal. No joint realization of different reference traces by one polynomial is needed for soundness.

Both modes use the same circuit template. In either case the current field is legal at **all** positions. The mode is independent of the bit in the definition of legal prints. Either proposed bit can be the one tested by this argument.

For a given vertex, division by 36, fixed shifts, subtraction of the seam position, comparisons with the active intervals and decoding of the strip use $`O(n+\mathrm{poly}(j))`$ gates. The strip height and all block and array widths are powers of two. Compare the strip index to zero and $J$ without enumerating strips. For a queried primal edge the base paths have one horizontal and one vertical segment, so comparisons with the hidden coordinates give its base value. A constant number of evaluations of the height polynomial gives the four currents. Horner evaluation costs $`O(Qs^2)`$ binary gates by schoolbook multiplication and reduction in the fixed polynomial basis. The [block arithmetic](tiles.md#a-block-with-four-signed-port-counts) can use linear-size adders and comparisons on $`O(\log K)`$ bits. These steps use $`O(nj^4)`$ gates overall. The variable data consist of the $`2Q`$ coefficients, two coordinates, bit and mode, at most $`2Qs+2j^2+2`$ bits.

## Which bits of the print can vary?

Let $`v=2^d`$ be the least power of two at least $`256n(j+1)`$. In a second field of size $v$, put the variable data in coefficients of degrees $`v/2,\ldots,v-1`$ of a polynomial $P$ of degree below $v$, padding unused positions with zeros. Indeed $`dv/2\ge2Qs+2j^2+2`$. Draw the lower $`v/2`$ coefficients uniformly and independently. The only varying fields in the entire print are constants for the evaluations $`P(a)`$ in a fixed order over field elements $a$. Print each bit as the first entry of a binary gate table on two constant-zero wires, with other entries fixed. Use the gate outputs in the circuit below. Do not specialize, reorder or simplify the gates using their values. Thus lengths, indices and all other truth-table entries are fixed. The observer may know the template.

Conditional on **all** variable board data, any at most $`v/2`$ distinct printed evaluation symbols are independent uniform elements. The same interpolation argument applies to the low coefficients. This holds for every fixed board and is enough even when print probes and vertex probes alternate.

Here are the quantifiers for that last step.

1. Give each tree at most $n$ total probes. For this tree alone simulate direct reads by answering public bits and drawing an independent random field symbol for each new evaluation address. Reuse symbols on repeat reads. Conditional on the board data this gives exactly the real transcript distribution. Each fixed prefix asks about at most $`n\le v/2`$ symbols, and label answers are deterministic given the board data.
2. Fix these simulated symbols in advance. The remaining tree has at most $Q$ current probes. An opposite reference prefix on a putative accepting leaf still extends to a real opposite print. First choose its heights by the previous interpolation. Then choose the lower coefficients of $P$ to realize the at most $n$ observed symbols with those data in the high coefficients. The print and all label responses are now simultaneous. Thus every such simulated tree is sound.
3. The first-hit estimate applies for each fixing. Averaging over the symbols bounds the acceptance probability of each real tree. **Completeness is used on the original joint distribution of real prints.** The sum of the real marginal probabilities over words is at least one for each hidden address. There is no need to make the independently simulated trees jointly complete. The same bound on $M$ follows.

A shared prefix of preprocessing probes can be charged to every tree. Unlimited free preprocessing of the print would invalidate step one.

## Paying for interpolation in the circuit

We include the gate bound to avoid assuming an inexpensive decoding operation. Use ordinary interpolation on affine subspaces in characteristic two. This uses established polynomial arithmetic. Compare [Cantor, 1989](https://doi.org/10.1016/0097-3165(89)90020-4) and the [survey of additive transforms in Coxon, Section 1](https://arxiv.org/pdf/1807.07785#page=2). The following elementary implementation suffices here.

For an affine subspace $A$ of the $d$-bit vector space define

```math
 Z_A(X)=\prod_{a\in A}(X-a),\qquad
 U_A(X)=\sum_{a\in A}P(a)\prod_{b\in A\setminus\{a\}}(X-b).
```

A singleton gives $`U_A=P(a)`$. Split into two affine halves $`B,C`$ using a fixed basis. Then $`U_A=U_B Z_C+U_C Z_B`$. The polynomial $`Z_A`$ has only a possible constant and powers with exponents $`1,2,4,\ldots,2^d`$. For a linear space this follows by starting with $X$ and adjoining a new direction $c$ to a subspace $B$. The inductive polynomial is additive, so

```math
 Z_{B\oplus\langle c\rangle}=Z_B(X)Z_B(X-c)=Z_B(X)^2+Z_B(c)Z_B(X).
```

Translation of a linear space changes only the constant. At the root $`Z_A=X^v-X`$ has derivative one in characteristic two, so $`U_A`$ evaluates to $P$ at every field element and has degree below $v$. Its coefficients are exactly the sought coefficients.

The $Z$ polynomials are fixed. At a level the sum of the sizes of the affine pieces is $v$. Schoolbook multiplication by the sparse fixed factors uses $`O(vd)`$ field operations per level, with $d$ levels. Each costs $`O(d^2)`$ Boolean gates in a polynomial basis. The interpolation circuit therefore uses $`O(vd^4)=O(nj^5)`$ binary gates. All constant pins and linear rewiring are included.

Anyone allowed to read the evaluation table can perform the same computation in polynomial time and read $b$ on this template. For a uniform way to find that output, let the last gate in the print be a fixed copy gate from the reconstructed bit wire, with the two labeller outputs specified separately. Its table and wire indices are independent of all variable data. A full reader can evaluate the gate list on zero coordinates and read this last internal value, even without constructing either field basis. An observation of one printed bit gives no such internal evaluation.

Use [the printed format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with binary length $`\ell`$, $`i=\ell(2W)+\ell(W)`$, $`W=36t`$, $g$ gates and index width $`w=\lceil\log(i+g+2)\rceil`$. The optional address is present. The complete length is

```math
 N=2(\ell(36)+\ell(t)+\ell(R))+3+i+g+2+g(4+2w)+2w+i+1.
```

We may add $`nj^5`$ fixed unused gates to keep the format size uniform at this scale. Then $`g=\Theta(nj^5)`$, $`w=\Theta(j)`$, $`N=\Theta(nj^6)`$. The upper bound on $N$ alone suffices for the obstruction. In particular $`O(\log N)=O(j)`$ cannot absorb the gap between one offset of $`j^2+O(1)`$ bits and the lower bound. No bound here charges arbitrary polynomial-time access as if it were restricted to $n$ observations.

## Verification

[Adaptive.lean](Adaptive.lean) checks the first-hit induction on a binary query tree given the far-prefix bound and soundness. A multiway reply can be split into binary branches. On a far node each partial branch is a union of full replies so the same domination holds. On a near node stop before the first answer. The file also checks the numerical conversion from the current inequality to the bound on bits and the plurality mistake calculation used in the comparison with whole descriptions. All five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`.

[packing.py](packing.py) checks interpolation via the displayed recursion on fields of sizes four and eight, testing the sparse factors and the coefficient vector. For the tested high coefficients it enumerates every lower vector and verifies uniformity on every half-size projection. It also checks the parameter inequalities for $`10\le j\le80`$ without expanding the boards. These are 506 interpolations, 446 uniformity checks and 71 width checks. The general circuit and distribution arguments are hand proofs.
