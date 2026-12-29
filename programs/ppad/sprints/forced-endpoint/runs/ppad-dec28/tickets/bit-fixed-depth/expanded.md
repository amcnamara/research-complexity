# Signed decoding with wider tile addresses

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

The [obstruction](placement.md) uses the old address of a designated endpoint. **Changing the placement** gives a fixed-depth construction with near-linear wire cost. The first $m$ bits of the new tile address still give the original endpoint. The other bits include a uniquely determined computation trace. Verifying a proposed trace is cheap even when computing all its output bits from scratch is expensive at this depth.

For $K=2$ let $`h=\max(1,\lceil\log_2 m\rceil)`$. There is a deterministic, polynomial-time uniform, unbounded fan-in AND, OR, NOT labeller with the following guarantees.

* Each of the original $`2m(2h+4)`$ bits occupies one slot of the print. All other bits are fixed by length. The depth is at most $64$, including negations.
* Each coordinate has $`\ell+7=O(mh^3)`$ bits. The labeller has $`O(mh^4)`$ wires, counting every predecessor and output, and its entire binary print costs $`O(mh^5)`$ bits.
* For every source-valid input, mixed or promised, there is exactly one full triangle per genuine noninitial endpoint, with the same sign and a fixed projection of its least horizontal coordinate giving the whole endpoint. Its half is the first bit. There is no promise test.

In particular the depth and wire targets can coexist for this more flexible geometry. The grid is much larger. The construction supplies no simultaneous read circuit of these costs on the original data and address inputs.

## A fixed trace for the printed description

Use the [input convention](placement.md#interface) and the [bitonic construction](../bit-layout-size/size.md#if-depth-may-grow). Write $D$ for the printed input. First specify an auxiliary Boolean circuit $`H_D`$ with ordinary fan-in at most two. It has $m$ argument bits $x$ and the $D$ slots. It gives the two proposals $`s=S(x),p=P(x)`$ and two flags

```math
O(x)=[P(s)=x]\land[s\ne x],\qquad I(x)=[S(p)=x]\land[p\ne x].
```

Thus $`O(x)=1,\ s=y`$ if and only if $`I(y)=1,\ p(y)=x`$. This describes the nonloop mutual edges. Removing loops at this stage changes no endpoint because a loop already uses both directions.

Use four map evaluations, hence eight batches of $m$ requests. Pad each batch and table to $`2^h`$, with missing data zero. Make one record per datum and per query. Sort by address, giving data priority at ties. The record comparison and conditional swaps on $O(h)$ bits take $O(h)$ binary gates. A bitonic network on the combined records uses $`O(mh^2)`$ comparators by the recurrence of one merge of logarithmic depth above two half sorts. Copy the last data bit in each prefix by an associative scan costing $O(mh)$ binary gates. The right subinterval supplies its last datum when it has one, otherwise the left supplies it. Invert the actual swaps on the answers. Multiple requests for one position all get its value and return to their own ports. All compare decisions, inverse switches, padded positions and both rounds count. The eight batches include successful and unused reads regardless of table values. Table use and the two flags cost $O(m)$ more gates.

Let $`T(x)`$ be the $m$ argument bits first, then the auxiliary gates in topological order. Its length $`q=O(mh^3)`$ depends only on $m$. A predecessor of a gate has a fixed index in this trace or is a fixed constant or a specific slot of $D$. Designate the proposal and flag positions. A designated value can also be a constant or a slot. Define $`T_k(x)`$ to retain the first $k$ positions with the rest padded by zero.

## A source that needs no precomputed trace

Set $`\ell=4q+1`$. A word is $`(A,B,C,g)`$, two $q$-bit arrays, $2q$ counter bits $`C_i=[i\le t]`$ and one marker. The first array comes first in significance. Use these states.

1. The base $`V(x)`$ has $g=1$, $t=0$, $`A=T(x)`$, $B=0$.
2. For each nonloop edge $`x\to y`$ insert $2q$ states in order between $`V(x)`$ and $`V(y)`$, with $g=1$ and

```math
1\le t\le 2q,\qquad A=T_{\min(q,2q-t)}(x),\qquad B=T_{\min(q,t)}(y).
```

3. Add a chain $`J_0\to J_1\to\cdots\to J_q\to V(0)`$. Its words $`J_t`$ have $g=0$, $`A=T_t(0)`$, $B=0$. In particular the new initial word is identically zero, independent of $D$. The last step changes the marker and resets the counter.

This chain avoids needing any value of $`T(0)`$ in the fixed part of the print. The parent [reverse construction](../bit-simplex/reverse.md) translates by a computed source mask. That translation could depend on the description. Here the additional chain makes $`V(0)`$ internal. The source conditions give it an original outgoing edge and exclude all original incoming edges.

## Local tests and both proposals

Put $`C_0=1,\ C_{2q+1}=0`$. Check adjacent counter bits for nonincrease. For $g=0$ require $`C_{q+1}=0`$. Activity at position $`1\le i\le q`$ is given by

```math
\begin{array}{c|cc}
 & A_i & B_i \\[0pt]
g=0 & C_i & 0 \\[0pt]
g=1 & \neg C_{2q+1-i} & C_i
\end{array}
```

Require zero at inactive positions. At every active position after the first $m$, require its bit to equal its one gate on **claimed** predecessor values in that array or the designated constants and slots. The gate tests are parallel. The following are all the additional tests.

* At $g=0$ check that the input positions of $A$ are zero.
* At $g=1$ and $`1\le t\le q`$ require $`O_A=1`$ and every active input bit of $B$ equal to the corresponding bit of $`s_A`$.
* At $g=1$ and $`q\le t\le 2q`$ require $`I_B=1`$ and every active input bit of $A$ equal to the corresponding bit of $`p_B`$.

Both tests apply at $t=q$. At $t=0$ with $g=1$ no edge flag is required. A range test uses two fixed counter bits.

These tests recognize exactly the listed words. With a specified input, induction over positions gives the unique prefix passing the gate tests. The initial chain therefore has no choices. At a base the first $m$ bits specify $x$. In the first half of an edge $A$ is complete and determines $x$ and its neighbour $y$. The check on $B$ then uniquely determines that prefix even if fewer than $m$ bits are active. In the second half $B$ is complete, so the argument starts at $y$ and uses the inverse edge to recover $x$. At the join the two determinations agree by mutuality. Conversely all listed words pass. No two distinct edges can share a word because either the tail or the head is completely determined and has at most one such edge.

For each word generate the forward and backward proposals as follows. A failed validity check gives two self proposals. In the absence of a specified move also use self.

* On the chain, grow or erase the prefix of the zero input trace and change the counter by one. The predecessor at $`J_0`$ is self. The forward reset at $`J_q`$ and backward reset at $`V(0)`$ keep $A$ and use the specified marker and counter.
* At a base with $`O_A=1`$, advance to $t=1$ by appending the first bit of $`s_A`$ to empty $B$. At a base with $`I_A=1`$, go back to $t=2q$ by putting $A$ into $B$ and zeroing $A$.
* On an edge, for $t\lt q$ grow $B$ forward and for $`q\le t\lt2q`$ shrink $A$ forward. At $t=2q$ copy $B$ into $A$, clear $B$ and reset to the destination base. For a backward step at $t\gt q$ grow $A$ and at $`1\le t\le q`$ shrink $B$. The backward step from $t=1$ returns to the starting base.

For growth use one input from the complete neighbour proposal, a zero for the chain input, or one gate on the previous prefix. Shrinking replaces the last bit by zero. Every position has its own fixed test for being next, using adjacent counter bits. Ordinary counter changes shift one position. Wraps set fixed masks. All array copying is position by position. Thus a constant number of cases and one global validity bit suffice. No variable-position selector or iteration occurs in a label evaluation.

Every specified nonself move has its inverse by prefix consistency, including the reset moves. Other paired self proposals create only loops. A lone self proposal is unreciprocated. All invalid words, doubly missing bases and removed original loops yield no endpoint. Intermediate words have both directions and $`J_0`$ is the distinguished source. Therefore the genuine answers are precisely $`V(x)`$ for the original noninitial endpoints, with the same signs, even for disconnected components.

## Wire, depth and print accounting

Buffer each slot of $D$ by two negations with just one edge out of the raw slot. Use the buffered bits everywhere they occur. Testing both arrays takes $O(q)$ predecessor wires as every auxiliary gate has at most two incoming ports. Each use is charged separately. A frequently used bit costs one wire per reader in the tests, moves and controls. The ranges, validity conjunction, two counters' proposed changes and all changed words take $O(q)$ more wires, including broadcasting the validity bit to select proposals. This charges even the inactive cases.

Apply the [signed grid construction](../bit-simplex/geometry.md) at width $`\ell`$. The row uses the forward move at the row address and the column uses the backward move at the column address. All nonself moves are reciprocal, so the corresponding move flags give the lane tests. A mutual self loop also induces zero cuts. This is exactly the same port rule as checking mutuality afresh. Both complete move circuits are charged twice. One may instead use four copies and explicit mutuality without changing asymptotic costs. The implementation uses two.

For all exclusive AND prefixes on $l$ bits, take one gate per aligned dyadic interval wholly in the word, with inputs taken **directly** from the bits of that interval. Each scale costs at most $l$ wires. Each prefix is a disjoint union of $`O(\log(l+1))`$ such intervals by its binary expansion. One more layer of AND gates supplies all answers. Empty prefixes use true. Reverse for suffixes. This gives depth two with $`O(l\log(l+1))`$ wires. Feeding each interval from two half intervals instead would introduce a depth dependence.

As in the [previous arithmetic](../bit-layout-size/size.md#the-remaining-coordinate-cost), each set position of a subtracted constant uses one prefix bank to test equal intervening bits for borrows. The constants $`24\cdot2^\ell`$ and one have just three set positions in total. Each comparison uses one suffix bank of equality flags and an OR over highest differences. There are constantly many banks, with $`l\le\ell+7`$. The remaining base, rectangle, offsets, ports and fixed $27$ tile words need $`O(\ell+1)`$ wires. This yields $`O(q\log(q+1))=O(mh^4)`$ wires. The auxiliary circuit itself is a specification of which gates to **check**. There is no evaluation of it inside the labeller.

Here is a conservative depth count for [wider.py](wider.py), including all NOT gates. Equality on a bit pair adds at most three levels and a conditional selection also adds at most three. After forming fixed subtraction literals, two prefix levels, borrow terms, their OR and the difference digits, each address bit is at depth at most nine. The buffered description is available at two. Activity and range flags are available by depth $13$, local gate outputs by $10$ and local equality tests by $13$. Implications and the global conjunction finish by $17$. The zero base test and the masks and candidate words for each direction run in parallel, finishing by $18$. Move flags and final word selection are available by $22$. Comparisons add at most seven levels, ports at most four more. Testing the fixed patterns and selecting the output add at most eight. These bounds are below $64$ uniformly, including the boundary and default cases.

Use the [parent print](../bit-layout-size/size.md#full-print-and-the-decision-restriction) with address length $`\ell`$ in its first field, locality two, and the original slot count $N=2m(2h+4)$ in the third. The latter fixes the original $m$. With $G$ gates, $R$ total predecessor ports and $`b=\lfloor\log_2(2+2(\ell+7)+N+G)\rfloor+1`$, charge

```math
B_{\rm print}=|\mathrm{header}|+N+(2+b)G+bR+2b.
```

The five gamma-coded fields, two-bit opcodes, arities, identifiers and both outputs are included. Padding with fixed unary gates when a repeated-argument list would overflow the current node count adds at most one gate per wire. Consequently $`B_{\rm print}=O(mh^5)`$. Generating the auxiliary schedule, the local checks and the remaining gates requires only polynomial time given $m$, with no access to $D$. Filling the slots simply copies the description. Static simplifications in the generator use gate identities and constants only.

## Projection and the scope of the saving

For a full triangle let $X$ be its least horizontal coordinate and put $`a=24\cdot2^\ell`$. For its associated endpoint $x$,

```math
X=a+16V(x)+u,\qquad 0\le u\lt16.
```

The first bit of $x$ is bit $`\ell+5`$ of $X$ counting from zero at the low end, since $`X\ge32\cdot2^\ell`$ exactly when the first bit of $`V(x)`$ is one. The other $m-1$ bits are the block from $`\ell+2`$ down to $`\ell+4-m`$ inclusive, empty when $m=1$. Indeed $a$ is divisible by $`2^{\ell+3}`$ and the tile offset affects only the four low bits. This projects the entire answer. The counterclockwise sign is positive for a sink and negative for a source by the grid proof.

A known endpoint determines a unique tile given the description, but the address contains its full trace. Determining that address from the original word by a separate fixed-depth circuit is not assumed. The projection is in the other direction. The [fixed patch test](placement.md) has no such trace available. This distinction matters even if one is interested only in the common half.

The [parent formula restriction](../bit-shallow-labels/obstruction.md) survives. On unique answers the half still gives exactly the forced bit. A Boolean formula on the full print restricts by constants and single slots to one on the original description. In the parent's $n$ disjoint blocks at $m=5n+1$ each has $`(n-4)^n`$ distinct profiles on promised inputs, while $s$ occurrences give at most $`4^{2s-1}`$ profiles for $s\gt0$ and at most two for $s=0$. Zero padding covers intervening lengths. Thus $`\Omega(m^2\log m)`$ live name occurrences remain necessary, or $`\Omega(B_{\rm print}^2/\log^9 B_{\rm print})`$ at the produced lengths. Here the formula permits arbitrary binary Boolean gates, NOT and unbounded AND and OR. No bound on execution time or on unrestricted sharing follows.

## How many extra bits are necessary for a diagonal placement?

There is also a quantitative lower bound on the gap in address length. Retain constant-size diagonal tiles, a fixed projection of $m$ of the $`\ell`$ tile-index bits, and exact correspondence with all answers. Write $`a_*=\ell-m`$. More generally suppose the endpoint $u$ of the [fixed-location test](placement.md#a-fixed-location-with-varying-literal-slots) can only occur within $`s\le 2^{a_*}`$ specified patches whose joint labels tell whether $u$ is an answer. For a fixed projection use all the indices projecting to $u$. Here the patches must be specified independently of both data words, with a fixed wiring for all shifts as in the comparison test. This hypothesis need only hold on that family. At depth $d\ge2$ with $`W\le m\log^C m`$ wires for a fixed $C$,

```math
a_*\ \ge\ \gamma_d\log_2 m - O_{d,C}(\log\log m),\qquad
\gamma_2=1,\quad \gamma_d=1/(2d-4)\ \ (d\ge3).
```

Indeed take $s$ copies of the patch test. In the [comparison inequality](cuts.md#a-single-comparison-without-requesting-the-vector), $`b=578s`$ and $`n=\Theta(m)`$. If $`4bL^d\gt n/2`$, already $`s=\Omega_d(m/\log^d m)`$. Otherwise the same calculation with that variable $b$ gives $`sW=\Omega_d(m^{1+\gamma_d}/\log^{O_d(1)}m)`$. The constants are independent of $s$ once the index-change term of the outputs uses at most half the budget. Taking logarithms proves the claim in both cases. This argument needs a small list of **whole patches**. Specifying just a column while leaving the row arbitrary would not suffice.

The remaining question for this representation is how short the additional address can be between this logarithmic lower bound and the trace construction. The next test is whether $`\ell=m+O(\log m)`$ suffices with fixed projection, one literal per slot, constant depth and near-linear wires.

## Comparison and verification

I previously used traces in the [reverse reduction](../bit-simplex/reverse.md#encoding-an-edge-by-valid-states) and sorting in the [growing-depth layout](../bit-layout-size/size.md#if-depth-may-grow). The prediction recorded before the present test concerned their combination with a length-only print and zero initial word. The stronger locality-four guard construction is unnecessary for the new grid. Instead the validity bit can feed every output and all those wires are counted.

The trace technique has direct antecedents. See [Rubinstein, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550#page=22) on a local graph with a validity predicate, and especially [Liao, Sotiraki and Zampetakis, v1, Theorem 4.8, equation (15)](https://arxiv.org/pdf/2612.13413v1#page=26) for two prefix traces in a constant-depth EOPL reduction. The sorting input is [Batcher, 1968, pp. 309–310 and Appendix B](https://scispace.com/pdf/sorting-networks-and-their-applications-1rtii9aveu.pdf#page=3). The [offline snapshot](cuts.md#comparison-and-checks) resolves the Batcher DOI and the two arXiv records, missing the [FOCS DOI](https://doi.org/10.1109/FOCS.2016.35) and citation neighbourhood for the December preprint. The deductions here concern exact signed placement, fixed literal slots, trace-dependent addresses and total wires. Priority and independent verification remain open.

[Prefix.lean](Prefix.lean) proves exact recognition, extension and erasure of an arbitrary prefix given a full valid tape and local rules depending only on earlier positions, after fixing the description and argument. In Lean 4.19.0 `exact_prefix` and `erase` use `propext` and `Quot.sound`. `extend` also uses `Classical.choice`. The selection of complete inputs from partial states, graph correspondence, circuit generator, arithmetic, signed grid proof and cost estimates remain hand arguments.

[check_wider.py](check_wider.py) compares both proposals and flags against independently assembled state neighbours. The toy trace is just an input and its complement. All $512$ addresses are checked, including malformed ones. For the actual bitonic trace at $m=1$ both descriptions test every chain, base and edge state plus corruptions. At $m=2,3$ it samples counter endpoints, joins, input boundaries and corruptions. Complete trace flags and neighbours are compared with direct table evaluation on every original vertex. The totals are $1788$ state checks and $6972$ grid vertex checks, including endpoints of both signs, a mixed graph, a cycle, loops, base changes and seam vertices. These grid tests cover selected patches, without enumerating the enlarged mesh.

[all_pairs.py](all_pairs.py) also tests the move circuit with every pair of source-valid two-bit maps. There are $`3\cdot4^3\cdot4^2=3072`$ such pairs, varying the order of the two names as well. Bit planes compare every proposal bit and both flags with the direct tables at $12288$ bases, the same number of final-gate corruptions, and all $49152$ ordered joins of two complete traces. These include nonedges, loops and edges with both directions at their endpoints. Each pair uses one encoding, without exhausting every possible name encoding.

The $m=1$ bitonic version uses $q=170$ and $`\ell=681`$, with $201001$ gate inputs and $4823571$ printed bits. Both specialized streams were serialized and parsed with all gate fields checked. At $m=2$ it uses $q=700$, $`\ell=2801`$, $878883$ gate inputs and $23055368$ printed bits by counting. Both have measured depth $35$ including NOTs. The overhead on small inputs is large. Use the [pinned sibling versions](placement.md#cost-and-checks) for replay.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-fixed-depth
python3 -B "$d/check_wider.py"
python3 -B "$d/all_pairs.py"
(cd lean && ~/.elan/bin/lean "../$d/Prefix.lean")
node graph/github_math.cjs "$d/expanded.md"
```
