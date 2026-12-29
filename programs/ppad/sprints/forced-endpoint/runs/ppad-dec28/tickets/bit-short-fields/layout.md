# Signed addresses with short fields

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

**Decision in a larger model.** At fixed depth and $`m\log^{O(1)}m`$ physical wires, the $`O(m\log m)`$ target fails for exact projection if each auxiliary bit can respond to changes of only a bounded number of address groups at a time. This includes arbitrary nonlinear fields within a group and permits a shared verifier, multiple accepting histories, and a global choice of polylogarithmic length. No forward sorting certificate has to be separately available. The precise scope is [the simultaneous read bound](reads.md).

The address cost in this model is

```math
\Theta\left(\frac{m\log^2 m}{\log\log m}\right).
```

The upper bound works on **every** two-pin input with a valid source, preserving every endpoint, sign and literal half. It uses checkpoints of individual digits on different layers and never saves an entire record at a layer. The lower bound holds on a family with constant colour, so it does not transfer to deciding only a signed threshold. Arbitrary mixing of groups at the target length remains open.

## Source with a whole table at each endpoint

Use the [two-pin conventions](../bit-linear-address/address.md#model) with $`w=\max(1,\lceil\log_2 m\rceil)`$. There are $`N=2m(2w+4)`$ literal slots, names low bit first and the first pin the low truth-table index bit. The graph takes exactly the mutually proposed edges, including loops. A genuine answer is a nonzero vertex incident in exactly one direction. Its sign is positive at a sink and negative at a source. Its first bit is the colour.

For large $m$ take $`p=b^2`$ the largest power of four at most $`m/3`$, $`b=2^k`$. Thus $`p=\Theta(m)`$. A table $X$ of $p$ bits occupies physical positions $`[p,2p)`$. A proposed answer vector $Y$ occupies $`[2p,3p)`$. Position zero holds the colour and position one the phase. Both maps write zero to all unused positions and copy $X$. With zero-based request indices $`0\le i\lt p`$, let $`a_i=h_i b+z_i`$ and write $`X[a]`$ for the vector with entries $`X_{a_i}`$. The remaining updates are

```math
\begin{aligned}
S(v)&=\mathrm{head}(X)=(c_+(X),1,X,X[a]),\\[0pt]
P(v)&=\mathrm{tail}(X)=(c_-(X),0,X,0).
\end{aligned}
```

The displayed tuples suppress padding. Use constant or single-copy colours with $`c_-(0)=0`$. For the lower bound both colours are identically zero. The varying first pin of row $`2p+i`$ in $S$ names $`p+a_i`$, so the low $k$ public slots are the low request bits and all other slots are determined by $h$ or fixed. All copies use the first pin and the second pin can always be zero.

The mutual edges are exactly $`\mathrm{tail}(X)\to\mathrm{head}(X)`$, one per table. Indeed a mutual tail equals $`P(S(v))`$ and the two proposals preserve the table. Conversely each displayed edge is reciprocal. The distinguished zero is $`\mathrm{tail}(0)`$ and has predecessor proposal zero and a nonself successor. The phase separates the two ends. The $`2^p`$ heads and $`2^p-1`$ noninitial tails give all answers, with every other vertex isolated. [Heads.lean](Heads.lean) proves the edge and endpoint statements and the following exact test.

Suppose every full face projects to a genuine endpoint and each endpoint has a full face projecting to it. Given $`X,Y`$, ask for a supplied full face projecting to $`(0,1,X,Y)`$ with zero padding in the constant-colour instance. Such a witness exists **if and only if** $`Y=X[a]`$. This needs no uniqueness, no orientation information and no access to the layout's internal validity bit. It remains true if the labeller has unrelated behavior on mixed instances. Every description in this reduction, including those obtained by changing just one low name, is on the agreement promise.

## Applying the read bound to a face

Use two binary coordinates for the least corner, a triangle type and any extra proof fields. The verifier checks the domain, three labels, distinctness, and equality of the projection to the proposed endpoint. For the grid below, the corner offsets for the lower triangle are $`(0,0),(1,0),(0,1)`$ and for the upper triangle $`(1,0),(1,1),(0,1)`$. Check clearance of one and two respectively from the hypotenuse. Increment and range checks take fixed depth and $`O(\ell\log(\ell+1))`$ wires at coordinate width $`\ell+7`$, using the [direct dyadic intervals](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) for prefixes. The literal projection uses $m$ pins and linear comparison cost. Other projections are allowed if their entire cost fits. Count the three copies of labelling circuitry and every repeated use of public or supplied bits.

Suppose the pertinent widths are at most $`m\log^{O(1)}m`$, as at the target. We obtain the verifier of [equation (1)](reads.md#exact-test) with $`p\log^{O(1)}p`$ wires. For each high assignment and sample of the two-half distribution, choose one successful face and its proof fields. Group $g$ consists of its $b$ table bits and the low names of the requests whose high part is $g$. The activity assumption concerns **the encoding of these supplied bits on correct heads**. All bits of both coordinates, the type and the extra proof are charged. A global selector and alternative histories are allowed exactly as in [the field model](reads.md#the-supplied-fields).

If the total number of supplied bits is $Q$ and the maximum number of active groups per bit is $`s\le\log^{O(1)}m`$ in the frozen encodings, then

```math
Qs=\Omega(m\log^2 m/\log\log m).
```

For a constant activity cap this proves the stated lower bound. When $`Q=O(m\log m)`$ the stronger conclusion is about the average number of active groups per supplied bit on typical samples, as in [equation (2)](reads.md#the-supplied-fields). Even a literal copy of the whole projected endpoint costs only $`O(m)`$ incidences, since each bit depends on at most one group. Thus the auxiliary fields themselves must bear the additional cost. The same lower bound applies directly to any exact simultaneous-read certificate with the stated activity guarantee, however the intermediate histories are verified.

## Construction without complete word checkpoints

Here is a matching implementation. Use the [uniform network premise and print convention](../bit-log-address/address.md#grouped-forward-sort-and-return) of the previous construction. In particular use [Holmgren and Rothblum, CCC 2024, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6) for the uniform AKS network. Group disjoint comparisons into $`O(w)`$ layers and include idle positions. The network depends only on length.

For one bank pad the table to $`2^w`$ with zeros and the request list to the same length with the highest name. A conceptual record has digit zero for the type (data before requests), digits one through $w$ for the address in increasing significance, and digit $`w+1`$ for the payload. Initially requests have zero payload. Use strict comparison on the address followed by the type. Put $`r=\max(3,\lfloor\log_2 w\rfloor)`$.

1. Write a single exchange bit per comparator in layer order. For each of its key digits recover the required inputs from the most recent saved layer **for that digit**, or the original pins. Follow all possible backward paths through the intervening layers up to the preceding layer. A term ANDs the starting digit with the signed exchange controls along that path. OR all such terms. The controls choose exactly one path, even on erroneous claims. Test the highest unequal digit by a conjunction of higher equalities and the two differing literals, then OR over choices.
2. At every nonfinal layer $l$, numbered starting at one, save just the digits $j$ with $`j\equiv l\bmod r`$ for each output position. Use the path rule through layer $l$, including its claimed decisions. Save only the type and payload at the final layer. No path needs more than $r$ layers. A nonfinal field has at most $`\lceil(w+2)/r\rceil`$ bits and a final field has two. Both are strictly shorter than the record.
3. Write one scan bit per position in sorted order. At a datum take its saved payload. At a query copy the preceding scan bit, with the initial value zero. Every name has a unique datum before all matching queries. In reverse layer order write both conditional outputs at every comparator using the **same** exchange bit, and retain indices on idle positions. The replies reach their original positions even when many requests coincide.

These are prefix rules on earlier claimed bits. A first disagreement with the deterministic trace fails its own test. Each legal partial prefix has the unique next bit for a fixed original input. A relation allowing both tie decisions is suitable for the weaker read test but can give two histories for one endpoint. Here the strict rule removes that ambiguity.

For $F$ comparisons on $`B=2^{w+1}`$ positions and $`d_l`$ saved digits per position at layer $l$, the number of bits after the bank inputs is exactly

```math
F+B\sum_l d_l+B+2F.
```

This counts forward flags, all saved digits, the scan and the full return path. It is $`O(mw^2/r)`$. Each recovered digit charges $`O((r+1)2^r)`$ predecessor ports including control copies. A comparison charges two key recoveries and $`O(w^2)`$ more ports. With $`F=O(mw)`$, $`2^r=O(w)`$ and the scan and inverse using $`O(B+F)`$ ports, all rules cost $`O(mw^3r)`$ ports. Eliminating every intermediate digit save would leave $`O(mw)`$ bits on the AKS schedule. Unrolling the entire path then loses the short wire estimate. The lower bound rules out **any** near-linear fixed-depth verifier for those particular short histories on the tested family, even one avoiding path unrolling.

## Layout and correctness for all endpoints

Use eight banks, two each for $`S(x),P(x),P(S(x)),S(P(x))`$. Include the truth-table results and two nonloop mutuality flags. Let $`q=O(mw^2/r)`$ be the tape length including $x$ first. A position in the tape still has a fixed rule on earlier positions and printed slots, so the [prefix lemma](../bit-fixed-depth/Prefix.lean) and the [move construction](../bit-fixed-depth/expanded.md#local-tests-and-both-proposals) apply. The following specifies the reduction.

* The tile word has length $`\ell=4q+1`$. It consists of two tape arrays, a unary counter of length $`2q`$ and a marker. A base $`V(x)`$ has the full first tape, zero second tape and counter, and marker one.
* Insert states $`1\le t\le2q`$ on every mutual nonloop edge $`x\to y`$. Keep the first $`\min(q,2q-t)`$ positions for $x$ and $`\min(q,t)`$ for $y$, zero elsewhere. The counter has $t$ leading ones. Check each active position, the complete side's incident flag and the opposite side's active input against that proposal. At the join check both. Consequently exactly the intended words pass, with the edge fixed by its complete side. A move grows or erases one position, with the prescribed array copies at the ends.
* At marker zero grow the zero input tape from an all-zero word and then reset to $`V(0)`$. This avoids having to precompute an input-dependent initial code. The original zero becomes internal. Invalid states default to self. Every nonself step has its inverse. Loops, isolated vertices, cycles and all disconnected paths have the same endpoint behavior after this subdivision.

Use the [signed planar tiles](../bit-simplex/geometry.md) at $`M=2^\ell`$ and $`L=64M`$. A row gives the forward leg and a column the backward leg of each routed edge. The bottom inlet balances the distinguished source. The signed tile words give no full faces at balanced visits, including crossings, and one at each singly incident endpoint. Hence **all** full faces are in bijection with all noninitial answers, with counterclockwise cyclic sign $`+1`$ for sinks and $`-1`$ for sources. For a full face the least horizontal coordinate is $`H=24M+16V(x)+u`$, $`0\le u\lt16`$. Numbering bits from zero, bit $`\ell+5`$ is the colour and the test $`H\ge L/2`$. Bits $`\ell+2`$ down through $`\ell+4-m`$ give the rest of the endpoint, empty for $`m=1`$. This is the projection direction. No shallow computation of the face from a given endpoint is required.

[stagger.py](stagger.py) implements the rules and uses the previous move masks. Path recovery costs three levels including negations. A comparison adds at most five, since equality of two bits adds three. Table, scan, inverse and flag rules fit eight as well. The [parent count](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) reaches the outputs by level $`41`$ allowing one gate in a local rule. Only one such rule is traversed on any path, since its predecessors are claimed inputs. Adding even eight levels stays below $`64`$.

Charge both tapes in each of the two move evaluations, all copies of addresses, validity fan-out, proposal masks and every use of the once-buffered literal slots. The dyadic arithmetic, offsets, boundary and fixed tile choices add $`O(\ell\log(\ell+1))`$ ports. Thus the entire labeller uses $`O(mw^3r)`$ ports. With $G$ gates, $R$ predecessor ports, and $`b'`$ bits per node identifier, pay the five gamma-coded header fields, $N$ slots, $`(2+b')G+b'R`$ gate bits and $`2b'`$ output bits. Padding when arities require it is charged as in [the parent print](../bit-layout-size/size.md#full-print-and-the-decision-restriction). This is $`O(mw^4r)`$ printed bits. The generator has polynomial time with only $m$ given. No physical wire is chosen by a variable name.

## Why the lower and upper models meet

On the tested heads with constant colour, **each saved bit has at most one active group**, including all control and return bits. To see this, coarsen addresses into intervals of $b$ consecutive addresses. Minimum and maximum commute with this monotone coarsening. At fixed high names the interval of every position at every layer is fixed, regardless of the schedule or lower digits. A comparison between intervals has a fixed decision. In a table interval in $`[p,2p)`$ all varying keys and payloads come from that same group. Copies of table entries have fixed names and are compatible with this assignment. In all other intervals keys are fixed. Even the bank of reply data in $`[2p,3p)`$ therefore follows fixed paths, carrying individual bits, each belonging to one group. No name points there. Outside data and dummy requests give no extra dependence.

The scan starts each interval with a datum. On the variable intervals its bits thus depend only on that interval, and elsewhere they follow fixed choices. The inverse has the same interval property. In the tested maps the only truth-table rules are constants and copies. Every proposal preserves the table, sets the reply block to the correct replies or zero and has constant colour and phase. Thus the argument repeats through all eight banks. Both nonloop flags are fixed on a head. The tape, the base code and the two face coordinates all have the promised activity. In the latter step the tile offsets are constant for these sinks, whose preceding state enters from below. Adding $`24M`$ to the scaled word affects only the high part governed by the first bit. This proves the matching upper bound on the test family within the stated model. The same reasoning covers whole-record checkpoints, staggered ones, or any fragments recoded from within the corresponding group. It also covers the uncut path histories with only final type and payload digits.

## Cancellation and scale

The exterior labelling is one through $`24M+7`$ on the base, two thereafter on the base and zero elsewhere on the exterior. Its sole base transition supplies total sign one. In the signed sum on the right, shared edges cancel. For $`e(i,j)=[(i,j)=(1,2)]-[(i,j)=(2,1)]`$ the right base and hypotenuse give zero, so the [downward seam sum](../bit-linear-address/Seam.lean) gives the right total. For the displayed table graph this is

```math
\sum_X (c_+(X)-c_-(X)).
```

The excluded tail has colour zero. With any agreeing input the right total is the common colour, by the signed bijection and total sign one. Positivity suffices. On mixed instances the total can exceed one, be negative, or vanish despite full faces on both sides. Every face still gives its own literal half and sign.

For an explicit polynomial side length, checking all $`L^2`$ faces and summing, or reading just the $`L/2`$ seam edges for the right total, costs polynomial work at polynomial label cost. At the present succinct scale these counts are exponential in $`\ell`$. A supplied face costs three local evaluations and the range and projection tests. The boundary by itself fixes the total over the entire domain. It does not supply either a full face or the right sum. On the lower-bound family the common bit is always zero. Returning it costs no table communication. Thus the obstruction to preserving every signed endpoint says nothing stronger about a bare signed threshold than the [previous varying-colour lower bound](../bit-linear-address/address.md).
