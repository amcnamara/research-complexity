# Exact description cost on a pair of matching graphs

**Unconditional result.** There are pairs of [matching graphs](support.md) of binary input length $`N=\Theta(L)`$ with $L$ independent wiring bits on each side. A deterministic writer can ask adaptive polynomial questions over $`\mathbb F_2`$ about **both entire printed descriptions**. Price a question by its degree. The minimum worst-case total degree needed to force the common label on this family is exactly $L$. This is a bound in a polynomial decision tree model, including arbitrary parity probes.

There is also a sharp size bound when the **printed output bits themselves** have degree at most $d$. Put $`q=\lceil L/d\rceil`$ for $`1\le d\le L`$. At locality two the optimal orders of growth on these inputs are

| Allowed to vary | Vertex bits $m$ | Printed bits |
|---|---|---|
| Tables and names | $`\Theta(q/\log(q+1))`$ | $`\Theta(q)`$ |
| Tables only, with fixed names | $`\Theta(q)`$ | $`\Theta(q\log(q+1))`$ |

Both upper bounds use precisely $q$ nonconstant printed positions, of total degree $L$. The first uses only wiring to carry the variable data. The second uses just one varying table entry per block. The lower bounds hold at any fixed positive locality, with constants depending on it. A separate oracle version below costs exponentially many probes in the hidden address length.

## Explicit source, including the address bits

Fix $`h\ge1`$, $`r=2^h`$, $L=rh$. Each source has $h+2$ vertex bits $(z,t,p)$, the matching setting the last bit to one in $S$ and zero in $P$, and the following two label circuits. Let $x,y$ be $L$-bit strings, split into $r$ addresses $`x_i,y_i`$ of $h$ bits each, indexed from zero. Write

```math
U_x(z)=[x_z\ne0],\qquad V_y(z)=[y_z\ne0],\qquad
L_1=t\land U_x(z),\quad L_2=\neg(t\land V_y(z)).
```

An address is read in binary. To realize $`U_x`$, number input wires from zero, pad with constant gates until wire $2r$, then place constant gates $`B_j=[j\ne0]`$ at $2r+j$ for $`0\le j\lt r`$. In row $i$ copy wire $`2r+x_i`$. Use the fixed second name zero and ignore it. A binary tree of $r-1$ multiplexers, three two-input gates each, selects row $z$. The final AND or NAND reads $t$ and that row. The second circuit is analogous. The input words cost $h+2$ wires each, and $S,P$ use copies and constants. Charge all gates, output references, padding and headers. With binary names of fixed width sufficient for the wires and four table bits per gate, this costs $`\Theta(r\log(r+1))=\Theta(L)`$ bits in total. Exactly the low $h$ positions of each copy name are free. They are $x$ and $y$ literally. Every setting is legal.

By the matching proof, on the punctured axis $(x,0)$ with $`x\ne0`$ the required answer is one. On $(0,y)$ with $`y\ne0`$ it is zero. All remaining cases are free, including $(0,0)$. In particular the support information is present in the public description. Reading all $L$ bits on just the first side suffices on this family. The direct access restriction lies in how the reader combines the bits for one charge.

## A transcript that must distinguish the axes

At each node a question returns one bit given by a polynomial over $`\mathbb F_2`$ in arbitrary input bits, with cost its multilinear degree. A question may be chosen after seeing previous answers. All other computation on known information is free. An ordinary deterministic writer in this model outputs a graph determined by the transcript and public length. The output itself may have any size. We charge that size separately. We allow nonuniform trees, require exact correctness, and allow arbitrary behaviour off promise within a finite tree. Free adversarial samples of input endpoints and their labels cannot help the lower bound. Fix every such sample to the known root neighbour.

Follow the transcript at $(0,0)$, of cost $D$. On each axis separately let $`f_i`$ be the restriction of the question at step $i$ on this transcript. It has degree at most the cost charged there. The indicator for taking that same transcript on the axis is

```math
H(a)=\prod_i(1+f_i(a)+f_i(0)).
```

Adaptive branch choices are fixed by earlier equalities, so this identity is exact. If $`D\lt L`$, every monomial in the expanded product omits at least one of the $L$ variables. Its sum over the binary cube vanishes in $`\mathbb F_2`$ by pairing the two settings of that variable. Since $H(0)=1$, a nonzero point also has value one. Apply this on each axis. Both promised sides now produce exactly the same description, impossible because a valid target has at least one answer and the two required colours differ. This proof never imposes a target promise at the origin.

This is the binary case of [Chevalley–Warning, as stated by Serre, Chapter I, Section 2.2, Theorem 3](https://www.math.purdue.edu/~jlipman/MA598/Serre-Course%20in%20Arithmetic.pdf#page=15). [Degree.lean](Degree.lean) applies the finite-field theorem to the two lists of shifted polynomials and proves the transcript bound with any output type whose promised images are disjoint. A finite prefix with cost strictly below $L$ also leaves points on both axes. Thus the first question reaching cost at least $L$ on the origin path is also reached on some promised input on **each** side. The lower bound survives charging only the worst promised path.

With individual degrees at most $d$, this takes at least $q$ questions. Partition $x$ into $q$ groups of at most $d$ bits. Ask their ORs and take their OR in free postprocessing. The polynomial for a nonempty group $J$ is $`1+\prod_{i\in J}(1+x_i)`$, of degree exactly $`\lvert J\rvert`$. This attains both bounds. After these observations even a fixed two-bit graph with one edge $`00\to01`$ or $`00\to10`$ and self proposals at missing ports suffices. This last step uses unrestricted postprocessing. Its output bits need not have degree at most $d$.

## Cost when the degree cap applies to the output

Now require each printed position itself to be a polynomial of the full source, in one fixed length and layout for the family. This is a nonadaptive list of questions, with no hidden output channel. In particular every varying input name, table bit or other field is charged. A width header is fixed. Constants cost zero degree but still take physical space. Equivalently one can charge minimum degrees of any polynomial extensions agreeing with each print bit on the promised descriptions. The proof permits arbitrary values elsewhere.

If the positions have degrees $`d_i`$, then $`\sum_i d_i\ge L`$. Even if every position can read the entire source, at least $q$ must vary under the cap. With locality $K$, use $`w=\lceil\log_2(m+1)\rceil`$ bits per zero-based name. The two maps occupy $`2m(Kw+2^K)`$ bits plus the fixed header. Hence $`m=\Omega_K(q/\log(q+1))`$. With fixed wiring at most $`2m\,2^K`$ positions can vary, giving $`m=\Omega_K(q)`$. This argument counts physical bits, including all the bits in an address. It neither charges a use of a wire as a fresh oracle nor charges by the number of terms in a polynomial.

## Sharp graphs at locality two

Adapt the [parity wiring proof](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/wiring.md) by using OR at the bank and at each accumulation step. Below are all records. Let $`c_1,\ldots,c_q`$ be the group ORs above. Choose one of two layouts.

* **Variable names.** Take the smallest $`k\ge1`$ with $`k2^k\ge q`$, let $`n=2^k`$, and divide the $c$ bits with trailing zero padding into $n$ addresses $`a_i`$ of $k$ bits each. Use bank coordinates $`B_j`$ numbered $n+j$ for $`0\le j\lt n`$. In $S$ set $`B'_j=[j\ne0]`$. Reading coordinate $`n+a_i`$ takes one name with constant high bits and $k$ literal low bits. Only these low bits vary.
* **Fixed names.** Set $n=q$, $`a_i=i-1`$ and add two last coordinates with constant-zero proposals in both directions. In $S$ let $`B'_j`$ read those two coordinates, with its table entry at $(0,0)$ equal to $`c_{j+1}`$ and the other three entries zero. Only that entry varies. Every tail and every head has the extra coordinates zero by mutuality.

Use $n$ accumulator bits ordered $`y_n,y_1,\ldots,y_{n-1}`$, then the $n$ bank bits, $2n+1$ clock bits $`t_0,\ldots,t_{2n}`$ and two bits $`h_i,r_i`$ per step $`1\le i\le n`$, followed by any extra coordinates. Take $`y_0=0`$ as a constant. The remaining rules for $S$ are

```math
\begin{aligned}
t'_0&=1,&t'_1&=t_0,&t'_{j+1}&=t_j\land t_{j-1}\quad(1\le j\lt 2n),\\[0pt]
h'_i&=t_{2i-2}\land y_{i-1},&r'_i&=t_{2i-2}\land B_{a_i},&
y'_i&=h_i\lor r_i .
\end{aligned}
```

Assign the bank stage zero, $`h_i,r_i`$ stage $2i-1$, and $`y_i`$ stage $2i$. In $P$ set $`\widehat t_{2n}=0`$ and $`\widehat t_j=t_{j+1}`$ for $`j\lt 2n`$. For a data bit $z$ at stage $s$ output $`\widehat z=z\land\widehat t_s`$, substituting the indicated old clock bit or constant. Pad constant and unary outputs with fixed unused names. No table reads a computed bit of the same proposal.

**All components.** The intended data consist of the bank values on zero extra coordinates, the successive pairs of operands, and their successive ORs. Let $`v_j`$ have a prefix of $j$ clock ones, the intended data at stages strictly below $j$, and all other bits zero, for $`0\le j\le2n+1`$. For $`j\le2n`$, the successor increases the prefix by one. Each operand pair first appears together and its OR previously read two zeros. The bank is set at the first step. Thus $`S(v_j)=v_{j+1}`$ and masking gives $`P(v_{j+1})=v_j`$. Also $P(0)=0$.

Conversely $P(S(v))=v$ forces $`t_{2n}=0`$ and $`t_i=t_i\land t_{i-1}`$ for $`1\le i\lt2n`$. The clock is a prefix of length at most $2n$. Inactive data and any extra bits are zero. Every active bit equals its recomputed value, and those values are forced by induction from the bank to each operand pair and accumulator. Hence these are all tails. Every head comes from one of those tails. There is one path and every other word is isolated. Its sole other endpoint has first bit $`y_n=\bigvee_j c_j`$. On the two promised axes this gives respectively one and zero. It is also well-defined in both free cases.

The variable layout has $m=6n+1$. Minimality of $k$ gives $`n=\Theta(q/\log(q+1))`$, including bounded $q$. Indeed $`q\le kn`$, and for $`k\ge2`$ one has $`(k-1)n/2\lt q`$, so $`k=\Theta(\log(q+1))`$. The fixed layout has $m=6q+3$. Both realize the claimed print bounds. Each nonempty group appears in exactly one position, so the sum of the degrees equals $L$. A uniform writer uses at most $L-q$ binary OR gates for the variable values, followed by copies and fixed bits. If those writer gates are themselves printed as an indexed circuit, their names and truth tables take $`O(L\log(L+1))`$ bits in addition to output references. The output graph prices above already include both complete maps. All layout and printing steps take polynomial time.

## What changes with hidden predicate values?

For comparison, let $U,V$ themselves be arbitrary oracle tables on $h$ bits. Here each bank has $`2^h`$ independently programmable values. The visible templates, including the matching circuits, are identical across settings. Suppose a writer can preprocess by probes and even leave probes inside a proposed output, provided a claimed answer including the failure convention of [the certificate proof](support.md) has a deterministic verifier. Charge the entire access along one verification, including preprocessing, validity checks and any calls made by target directions. All data depending on the hidden tables must be obtained through charged observations or the untrusted witness.

At two empty tables, fix **one** accepted witness and its bit. On the axis forcing the opposite bit, its accepting transcript has no nonzero point. The same polynomial argument on just that axis requires degree sum at least $`2^h`$. In particular some verification costs at least $`2^h`$ ordinary value probes, even if each probe reads a whole matching neighbour and its label. This is tight for these templates by reading the first table and using the constant-width graph for its OR. This cost applies to a verifier with arbitrary preprocessing and an arbitrary guessed witness. It cannot be multiplied into a time bound for programs seeing the actual gates of a succinct predicate. In the explicit family the bank length is already linear in the paid input size.
