# A direct circuit for the polynomial in digit variables

For a monomial $x^e$ write one independent formal variable $`Y_{i,j}`$ per set bit $j$ of $e_i$. Extend this rule linearly to a map $F\mapsto\widehat F$. Its output is multilinear in these labels and different source monomials stay different. In particular $`\deg\widehat P=D`$ for nonzero output. Sending all $`Y_{i,j}`$ to $x_i$ yields an ordinary polynomial of degree at most $D$ agreeing with $P$ on the full Boolean cube. This last substitution alone need not give a multilinear polynomial.

This section derives **two** sufficient conditions for a cheap digit lift on the given DAG. Both measure actual intermediate polynomials. No input gate carries an extra digit annotation. All circuits are exact, nonuniform and over $`\mathbb F_2`$. Keep $`M=N+s+2`$ as in [the first proof](radix.md). All source degrees are at most $2^s$ by induction, so $O(N(s+2))$ labels suffice, including a spare high position.

Addition is linear. For a square $A^2$, shift all positions in $`\widehat A`$ up by one because the field is binary. Equal operands may be recognized semantically. For any remaining product let $`F=\widehat A\,\widehat B`$ be the **ordinary** product, before resolving carries. Each position occurs at most twice in every monomial. Compute carries separately for every identifier in order of increasing position. With incoming bit $u$, local multiplicity $e$ and outgoing bit $v$, write

```math
 e+u=b+2v,\qquad b,v\in\{0,1\}.
 \qquad (10)
```

Write $T$ for the positions of multiplicity two before carrying and $C$ for all positions with outgoing carry one. Then $`T\subseteq C`$. A carry can pass through a position of multiplicity one. Two marks sent to the same position by different children produce a new higher mark, even if neither child contains that higher position. Applying (10) to each surviving monomial of $F$ and summing with multiplicity gives $`\widehat{AB}`$. A cancellation before this operation is safe by linearity. Different monomials may cancel **after** it as well.

## First method · fixed locations and arbitrary carry lengths

Let $p$ count distinct pairs $`(T,C)`$ occurring in $F$, and let $k$ be the maximum $`|T|`$. Products with a zero factor require no such pair. If all monomials have $T$ empty, simply retain $F$. Otherwise, from an $S$-gate circuit for $F$ there is a circuit for $`\widehat{AB}`$ of size

```math
 (S+1)\,\mathrm{poly}(M,p),\qquad p\le M^{O(k)}.
 \qquad (11)
```

The circuit size is linear in the size charged for $F$, apart from the multiplier displayed. To count pairs, choose the at most $k$ doubled locations. Each maximal run of outgoing ones on a digit line starts in $T$. Guess a last position for each of at most $k$ runs. For fixed $T$ it suffices to give each of its elements either one endpoint or a flag for a continuation. There are polynomially many potential locations in $M$. This counts arbitrary-length runs, including several consecutive doubled positions.

First split $F$ according to the **exact** double set. Write $F_T$ for that piece with all its doubled factors removed. For each occurring $T$ substitute the same scalar indeterminate $z$ in **all** its positions and take coefficient $`2|T|`$. Since every individual multiplicity is at most two, this gives

```math
 [z^{2|T|}]F(Y_{a\in T}=z)
 = F_T+\sum_{U\supsetneq T}Y_{U\setminus T}^2 F_U ,
 \qquad Y_R=\prod_{a\in R}Y_a .
```

Use decreasing order of cardinality over occurring sets only. Truncated coefficient vectors through order $h$ cost at most $`(h+1)^2`$ gates per original gate by convolution. The output degree condition for those variables need not hold internally. This triangular subtraction has only additive overhead for the already computed larger pieces.

Each $F_T$ is multilinear. For a given $C$ let $I$ shift every element of $C$ up by one, giving the incoming positions. Outside $T$, a carry must have an incoming one, so $`C\setminus T\subseteq I`$. At $`I\setminus T`$ require digit one on $`C\setminus T`$ and digit zero on $`I\setminus(T\cup C)`$. Impose all zeros by substitution and impose and remove all required ones by the same highest-degree test, this time with degree equal to their count. At $T$ the original doubles are already removed. The output bit at a doubled location is the incoming bit. A required zero with incoming one outputs one. A required one with incoming one outputs zero. Therefore multiply the surviving polynomial by

```math
 Y_{(I\cap T)\,\cup\,(I\setminus(T\cup C))}.
 \qquad (12)
```

All other bits pass unchanged. Starting with no incoming bit, (10) forces every subsequent carry, so there is exactly one surviving choice for every original monomial. The two successive coefficient computations, the triangular subtraction and summing over at most $p$ pairs give (11). The list of occurring pairs may be hard to identify. One may instead use all proposed double sets and runs up to the bound $k$, rejecting invalid patterns. This gives the second estimate in (11) without a list of actual profiles.

## Second method · many unknown locations with a total carry bound

Let $c$ be the maximum $`|C|`$ of a monomial of $F$. It can greatly exceed $k$. There is another bound for this one product, for each sufficiently large fixed order $r$ in the [complete-graph sequence (11)](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/crossing.md#a-simultaneous-bound-in-order-and-width) and all sufficiently large $c$ depending on $r$,

```math
 \log(1+C_{\rm gate}(\widehat{AB}))
 \le O\left(\frac{c\log M + r\log(S+2)}{(\log r)^\beta}\right).
 \qquad (13)
```

Here $`C_{\rm gate}`$ measures minimum gates and $`\beta\gt0`$ is absolute. In particular we can charge $`M^{o(D)}`$ for a product with $`c=O(D)`$ if $`S=M^{o(D)}`$. No restriction on the individual total degrees of the two lifted inputs apart from multilinearity is needed. This uses the internal graph calculation, still awaiting review. We give the details of the local identity and the modification of the earlier grouping proof.

Index the digit positions by $a$, with immediate successor $a^+$ on the same line. Put $`\delta_a=Y_{a^+}+Y_a^2`$. Process through the last potentially occupied position, with a spare successor for writing an outgoing mark. Write $`D_a^{(j)}`$ for the Hasse coefficient at $Y_a$ of order $j$. In the binary field the reduction at position $a$ is the operator

```math
 1+\delta_a D_a^{(2)} .
```

Indeed before that step the exponent is at most three, and $`\binom 22=\binom32=1`$ in the field. Thus multiplicities zero and one pass, while two and three each send one carry and keep the parity bit.

Expand the ordered product of these operators into subsets of positions choosing the second term. **Only subsets of size at most $c$ are needed.** For a fixed monomial, a term using the second operator can survive only with local exponent at least two. Its two branches either send the true carry or retain the original power at the current position without sending anything. Skipping a position also sends nothing. Inductively, incoming carries in any partial expansion are at most those under full reduction by (10), by monotonicity. Thus each selected position must belong to the true $C$. This argument bounds the number of selected positions before refining each operator by the product rule.

Write $`D^\alpha`$ for the mixed Hasse coefficient. The result is the exact identity

```math
 \widehat{AB}
 =
 \sum_{\alpha}
  (D^\alpha F)
  \prod_{\substack{a:\ \alpha_a\ne0\\[0pt]\alpha_{a^+}\ne1}}\delta_a .
 \qquad (14)
```

Here the entries of $`\alpha`$ are 0, 1 or 2, at most $c$ are nonzero, and a one requires an immediate predecessor on the same line with a nonzero entry. Entries beyond the processed positions are zero. To prove (14), apply the Hasse product rule in increasing order. The only earlier factor involving $Y_a$ is a possible $`\delta_{a^-}`$, linear in $Y_a$. Either both marks act on $F$, or one hits this factor, deleting it, and the other hits $F$. The latter option gives exactly the ones in $`\alpha`$. A predecessor's new factor is available whichever choice was made at the predecessor. The choices are unique for the given $`\alpha`$. This proves (14) with no multiplicity factor. Crucially, the truncation limits the number of **occupied positions** to $c$. The sum of entries can reach $2c$.

### Charging the sum in (14)

Use the [compressed marked trees and connected pieces](https://github.com/amcnamara/research-complexity/blob/bd5e86fc970ec0ca872a3704cda498d4eff8cfaa/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-excess/width.md#marked-positions-in-the-source) of the excess proof. Here are the bounds and the different local test. Take $`1\le t=|\alpha|\le2c`$. The term for zero marks is $F$. At additions a marked unary step keeps the selected input. At products with marks in one input the weight is the unmarked polynomial of the other input. Sum paths of these steps between any start and end by acyclic recurrence, counting input positions separately. Split at a product when both inputs have marks, using both child positions in order. This enumerates the Hasse coefficients with at most $`4^{t-1}`$ ordered binary shapes and $`O(S+N(s+2)+1)`$ possible gate or input states at each vertex. It is valid for a DAG even when equal unmarked polynomials cancel.

Partition each shape bottom up as in that proof. Close a piece when it reaches $`\lceil16c/r\rceil`$ vertices or has two child cuts. The number of small two-cut closures is at most the number of large closures since every one consumes a net cut. Thus at most $r$ pieces suffice, each of size $O(c/r)$ with at most three incident cuts. A site can sum all its internal states by tree recursion once its leaf labels and cut states are fixed.

Route keys consisting of a digit position and the ordered leaf number to consecutive intervals of predetermined sizes differing by at most one, using $`\min(t,r)`$ destinations. Enumerate attained upper endpoints and source-to-destination lengths. As in that proof, use the sorted lists as edge labels summed inside the graph contraction, including the local lists as internal indices. Sources require each original leaf position exactly once. Destinations check sorted distinct keys within their intervals with the prescribed counts and with the final key at the stated endpoint. The label of a run can be held until a different digit position arrives. Carry a pending run length (reject above two), its position, whether the previous distinct position was its immediate predecessor, and the running number of distinct positions. At a change or at the end, reject a pending singleton without that predecessor. Multiply by the pending $`\delta_a`$ unless its successor is the next position and that next run has length one. This last decision can be deferred by retaining the previous completed position as well. At the end flush both decisions and require at most $c$ distinct positions. Guess boundary states and enforce the deterministic transitions. All boundaries are forced by attainment, lengths and the scan. The test uses $`O(\log M)`$ bits of state since $`c\le N(s+2)`$. It works across any number of boundaries without reordering or division.

Each site sends and receives $`O(c/r)`$ keys. Its total incident bit count is bounded by $`P_*=O((c/r)\log M+\log(S+2))`$, with local choices and table preparation costing $`2^{O(P_*)}`$ including tree recursion. Splitting every pair bundle into $r$ chunks via all intermediate sites, as in the cited proof, gives complete-graph width $`\lambda=\max\{r^2,\lceil 2P_*/r\rceil+2r\}`$. Require zero padding and equal copies. For $r^5\le c$ the complete-graph estimate gives (13). The overhead in log size is $`O(P_*+c+r^2\log M)`$, which fits since $`M\ge\sqrt c`$. For bounded $c$ use (11). This proves the stated one-product consequence by taking fixed $r$ arbitrarily large.

## Sharing and degree at the final output

Give a nontrivial product the integer cost $`1+\lceil\log_M(p+1)\rceil`$ from (11), at most $`O(1+k)`$. Give all sums, semantic squares, and products with no doubled positions cost zero. Let $H$ be the maximum total cost along a directed path. The complete digit lift has size

```math
 M^{O(1+H)}.
 \qquad (15)
```

To see this, level each node by the maximum path cost ending there. Within a level, sums and products with no doubles just wire existing values. A shift at a square is a uniform renaming of the inputs, which might otherwise copy a large subcircuit at every use. At a fixed level share a version for each cumulative shift from zero to $s$. A square refers to the child with shift increased by one. Only shifts reached along actual paths need be made. The whole zero-cost computation above the positive-cost nodes of one level therefore costs at most a polynomial in $M$ times the total size of their circuits and the retained lower-level circuits. For a positive charge $a$ the two inputs come from levels at most $H'-a$ at a node of level $H'$. By (11) it costs at most $`M^{O(a)}`$ times the size built up through that earlier level, counting one for empty work. At most $O(M)$ nodes and $s+1$ consecutive shifts are needed per level. Induction with a sufficiently large absolute constant in the exponent gives (15). The circuit used in a replacement is charged for copied input gates even when the original DAG shared them.

Consequently bounded $H$ gives a polynomial-cost transformation to ordinary degree at most $D$, and $`H=o(D)`$ gives an $`M^{o(D)}`$ transformation. One may also permit a **bounded** number of layers of (13) with $`c=O(D)`$ on each path, provided the intervening parts have $`H=o(D)`$. Group these layers by the maximum number of such gates on a path to the current node. Within a group each such gate uses only previously compiled inputs. Equation (13) preserves the sublinear exponent once per group, and the argument for (15) multiplies existing sizes by at most $`M^{o(D)}`$ between groups. Finally use [the composition argument (8)](radix.md#consequence-for-the-digit-question). This proves the desired size for $L(P)$ in these regimes.

An isolated long run costs little in (11). For example, multiplying $`x^{2^a-1}`$ by $x$ gives one doubled location and a run of length $a$. The first factor can be formed using shifts and products on distinct digits. The sum $`\sum_i x_i`$ times $`\sum_{i=1}^{n}x_i^{2^a-1}`$ can have $n$ different starts over its monomials but at most one per monomial. Conversely the input in [the all-cuts obstruction](obstruction.md) produces many doubled positions at each hidden product. This latter case emphasizes that the final digit weight need not bound a sum of charges along the path.

## Verification

[Carries.lean](Carries.lean) bounds the number of selected operators in a surviving branch on one digit line by its true carry count, even when the branch starts with a smaller incoming bit. It uses Lean 4.19.0 with trust zero, no mathlib imports and only `propext` and `Quot.sound` in its axiom report. The link to polynomial operators, the Hasse identity and the gate bounds are hand arguments.

Run `python3 -B lift.py` from this directory. [The script](lift.py) uses [the binary polynomial utilities](radix.py), reconstructs the exact pieces by subtraction from the largest sets down, and independently expands (14) through the true carry count. Both maps matched direct addition of exponents on all 1,092 single-line monomials of multiplicities through two with one to six positions and on 200 seeded two-variable products, including 28 with additional cancellation after carrying. The first method alone was also tested on runs through length 400.
