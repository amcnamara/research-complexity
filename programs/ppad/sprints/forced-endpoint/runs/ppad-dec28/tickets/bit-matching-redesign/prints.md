# A family on which the forced bit varies

The [control](../../../../../../CONTROL.md) has source $s=0^m$, $P(s)=s$, $S(s)\ne s$, $P(S(s))=s$. Only edges $u\to v$ with $S(u)=v$ and $P(v)=u$ count. Write $E$ for vertices other than $s$ with exactly one of the two incident directions, including sources other than $s$. Loops and isolates give no answers. The bit is the first coordinate when all answers agree.

Here is a locality-two family of width $m=\Theta(r)$, for $r$ a growing power of four. Use the [full layout](../bit-growing-choice/transfer.md#domains-prices-and-the-width-change) with arity fields, two one-based names and four truth entries per output, zero padding and a unary header. Put $r=2^{2t}$, $t\ge1$. Its bit length is

```math
N=m+1+2m(6+2\lceil\log_2(m+1)\rceil)=\Theta(rt).
```

There are $r$ independent colour bits $x_i$ and $r$ independent addresses $a_i$, each address consisting of two groups of $t$ bits. The two group parities specify a state $z_i$, one of $`0,1,2,*`$ in that order in binary. Use the full set of address encodings, including all repetitions of a state. The colour will be $\bigoplus_i x_i$. No copy of that parity is supplied in the print.

## Signed words

A digit is one of $P_0,P_1,P_2,N_0,N_1$ with sign positive for $P$ and negative for $N$. At state $`e\in\{0,1,2\}`$ pair $P_e$ with $N_{e\bmod 2}$. At a star pair nothing. Denote the remaining digits by $D(e)$ or $`D(*)`$. In particular there is one more positive than negative at every state. Put

```math
U(z)=\prod_{i=1}^r D(z_i).
```

The following three facts will matter.

1. For fixed $x$, any two such products intersect. In each position at most two positive digits are forbidden between the two words of states.
2. Replacing nonstars by stars only enlarges the product. At $j$ stars it has $3^{r-j}5^j$ distinct elements.
3. Under a uniform nonstar state each fixed digit is free with probability at most $2/3$. For $N_0$ it is $1/3$.

The following implementation uses the [first matched coordinate construction](../bit-pair-advice/calibration.md#a-product-for-all-the-predicates-at-once) in the starting tree `a8c3aa767ee7c1027767af9206bd747020e4c59b`. The extra details here allow linear size and ensure that an answer word discloses no extra slot data through the compiler.

Sign a word by the product of its digit signs. On words outside $U(z)$ change the **first** paired digit to its mate. The operation reverses sign and is involutive since that position stays first. Insert the resulting edges from positive to negative. These are the only variable edges between word vertices.

Supply a second set of edges from negative to positive by changing the first digit different from $P_0$, swapping $P_1$ with $N_0$ and $P_2$ with $N_1$. Again this is a sign-reversing involution on its domain. It misses just the all-$P_0$ word. Add the edge from a fresh source to that word. **Subdivide every edge of the second set, including the new source edge, once.** Give its middle vertex the name of its positive head with a distinct tag. All moves through these middle vertices are fixed independently of the states.

Consequently every positive word has an incoming edge and every negative word an outgoing edge. A word has the other direction exactly outside $U(z)$. Give absent ports self proposals. Use a fixed tag for ordinary words, a different tag for middle vertices and all zeros for the source. Loop all unused encodings. This yields all three source conditions. The source head is internal. Cycles, including those created when the two involutions agree, have no effect on the answers.

For colour add a first bit equal to $\bigoplus_i x_i$ at every word vertex, zero at middle vertices and at the source. Use canonical copies for those rules, looping noncanonical names. This is an embedding of the directed graph fixing zero. It uses $O(r)$ binary gates. Compute the parity by a fixed XOR chain on $r$ designated constant gates with truth entries from $x$. The word operations require fixed tests per digit, running parity and a prefix test for the first eligible digit. No rank calculation is needed.

## Coding each slot by two groups of address bits

In one ordered circuit giving both proposals, reserve three lists of $r$ constant wires, before all their uses. List $e$ has entry $[D_0(a)=e]$ at offset $a$, where $D_0$ takes the two group parities. These are fixed constants across all input prints. At position $i$, for each $e$, take the wire of list $e$ at offset $a_i$ as one **argument** of a binary AND. The other argument is a fixed wire testing the word tag and whether digit $i$ is either of the two digits paired at $e$. It is zero on every middle vertex and at the source. Use the AND outputs to locate and change the first paired digit, including the reverse proposal in the same circuit. There is no gate copying a selected list entry by itself.

These products are all zero at any word in $U(z)$, and are all zero at every middle vertex. The fixed gates and $x$ alone then determine the entire ordered trace for a given such input. This is why the second matching uses middle vertices. The other neighbour of a free word is independent of the slot parameters and is itself a middle vertex. Each absent direction returns the word itself.

The joint ordered circuit has $O(r)$ wires including inputs. Put the output copies last and pad to a fixed power of two $s'$ of order $r$. Each constant list has a base divisible by $r$ in the zero-based ordering. Padding and the order are fixed independently of $x,a$. The only varying names are direct taps with the low $2t$ bits of a single address. All other names are fixed. The varying truth tables just write individual $x_i$.

## Preserving the answer names at locality two

Use [the ordered circuit projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6`, Sections 1–4, with the specialization below. We need more than a projection back to the original name. A separate copy gate reading a selected list entry could reveal a slot even at a free word.

In the notation there, the long trace $H(u)$ evaluates the ordered circuit at $u,S(u),P(u)$ and records the direction and source tests. The principal state $Z(u)$ contains this trace in one array and a zero second array. The short-depth circuit $J$ checks individual transitions and legality tests, including the recomputation of an ordered gate from its two argument positions in an array. Its primary inputs contain both arrays. The new graph stores a shifted trace $W$ of $J$.

Make the following change at **each** use of a variable-address AND when building $J$. Feed its two array positions directly to an AND gate in $J$, before any fixed tests or updates that need the value. Apply this in both arrays and in each evaluation block. Its parents are distinct primary positions since the digit test is outside the list. Do not form a separate wire for the variable argument or split this gate into two table rows. The table of this AND is fixed. At the zero origin both parents and the result are zero. This agrees with the gated rule there, and on every other legal state it performs exactly the old ordered gate evaluation. No intervening tap into a variable-address position is used for any other test. All further uses take this gate's output. For constant gates carrying $x_i$, use fixed parents and the original guarded table prescription.

The normalization mask of $J$ stays fixed. The output of the new AND on the zero primary input is zero for every address, and the other input-dependent rows still have the original zero guard. Pad levels if needed so that every receiving gate has its two parents strictly earlier. The bounded depth and linear number of gates are unchanged in order. Section 3 of the cited proof forces each pair of neighbouring traces to be exact by induction on those levels. The argument only uses reevaluation at the specified two earlier positions. The substitution keeps the zero-preserving property needed for inactive slots. The source shift changes no variable tap. In particular the unique compiled vertex above an original answer $u$ is still the shifted principal copy $C(Z(u))$ and includes $u$ in fixed primary positions. Invalid records supply no answers.

For an answer, the long trace is already independent of the addresses given $x,u$. At $Z(u)$ the new ANDs in $J$ are zero on the full array by the three evaluations just described, and on the other array because it is zero. Other gates have fixed parents and fixed tables or use $x_i$. Hence the **whole** compiled answer, including the extra registers, is a fixed function $w_x(v)$ of $x$ and the digit word $v$. It can be formed by setting every slot to a star for this evaluation. It has the same orientation as the word. Thus

```math
E(x,a)=\{w_x(v):v\in U(z)\}.
\qquad (1)
```

One can test the role of an arbitrary compiled word using only $x$, the word itself and one membership test in $U(z)$. Read the designated fields, reject invalid digit names, check that the entire string equals $w_x(v)$ and use the sign of $v$ on a hit. Test the distinguished source separately. This also covers corrupt input words to a helper.

In every stored primary block align the first position of each list at a **one-based** multiple of $r$. Equivalently align the whole ordered subarray this way. This is done after reserving the colour input at the physical front, with unused gaps forced zero as in Section 4. The first input moves by a fixed swap if necessary, outside the lists. There are constantly many blocks, so padding still costs $O(r)$. Every reevaluation of a variable AND now reads a name with fixed high bits and exactly the original address in its low bits. The other variable entries are individual truth bits from $x$, with fixed polarities. All bits of the complete locality-two print are fixed, single copied bits or their fixed complements. Every address has exposed low bits in a designated reevaluation, and every $x_i$ has an exposed guarded table entry. The layouts can be constructed in polynomial time and the finite family at a width is recognizable by extracting these fields, reprinting and comparing.

Choose fixed padding so that $m$ is a fixed multiple of $r$ and determines it. This proves the asserted length and (1). The forced colour really varies. Flipping an unseen $x_i$ changes the colour and alters none of the other input fields. Thus computing it needs at least $r$ individual probes and $r-1$ binary gates by input dependence, and $O(r)$ gates suffice. The argument below will even give away all of $x$.
