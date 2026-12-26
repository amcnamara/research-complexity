# A fixed labelled degree vector still costs every negation

**GLOBAL · candidate · [global](../../../../../../OBLIGATIONS.md).** A rank that counts edges between vertices of sufficiently large degree can vary while *every labelled degree* stays fixed. Two kinds of degree-preserving switches let the score alternate between clique and no clique independently of that degree vector. One circuit realizes all the scores with one copy of the starting binary gates.

## Statement

Use [the shared basis](../../../../../../../negation-bounds.md). Write $`N=\binom v2`$ for the number of edge inputs of a simple labelled graph, $`k=\lceil v/2\rceil`$, and $F$ for the bit testing a clique of size at least $k$. Start with **any** nonuniform exact circuit for $F$ of $B$ binary AND or OR gates and $q$ unary NOTs, including any input negations. Wires, constants and fan-out are free. Depth and sharing are unrestricted. Read its $q$ NOT inputs in a fixed topological order as a binary integer $R$, first bit most significant.

For $`v\ge256`$ take positive integer $c$ and set

```math
K=2^q,\quad p=q+c,\quad L=2^p-K,\quad
h=\lfloor v/64\rfloor,\quad b=\lfloor N/64\rfloor,\quad
L\le h^2 .
```

There is **one** exact circuit on the whole cube, with precisely $p$ NOTs and binary size at most

```math
B+2v(v-1)^2+2v^2+4N+4N^2+9L+2q+4 .
\qquad (1)
```

Let $T$ be its actual ordered NOT-input integer. For each integer $`\lceil N/3\rceil\le t\le\lfloor 2N/3\rfloor`$ there is a single labelled degree vector $`\delta_t`$ of sum $2t$ with the following property. On graphs of those degrees, give a reader for free

* every desired function of the complete labelled degree vector, including the weight and any relabelling of the vector, and
* every wire $`[2T(\pi x)+F(x)\ge d]`$ for every fixed vertex permutation $`\pi`$ and integer $d$.

A deterministic circuit on these inputs with $r$ NOTs, of **any** binary size, makes at least

```math
2^b\,\max(0,L+1-2^r)
\qquad (2)
```

wrong answers on that one degree class. This allows a different reader for every class. In particular $c=1$ costs only one extra NOT in the construction, $L=K$, and every reader making fewer than $2^b$ errors needs all $q+1$ NOTs. For $c=2$, even $p-1$ NOTs cost at least $`(K+1)2^b`$ errors. For fixed $c$ the capacity condition holds eventually whenever $`K=o(N)`$, including the scale $`O(N/\log N)`$. The upper bound of $p$ for exact reading holds on the whole cube.

The starting circuit need not have minimum size. This is an implication from its existence, with no assumption about which small circuits exist.

## Two degree cutoffs

Let $`E_a`$ count present edges both of whose ends have degree at least $a$. Use

```math
H=[\#\{u:\deg(u)\ge k-1\}\ge k+1],\qquad
A=[E_{k-1}\ge\tbinom{k}{2}],\qquad Z=E_{k-2}.
```

On $H=0$ the only possible clique uses exactly the $k$ eligible vertices of degree at least $k-1$, if that many exist. Thus $A=F$ there. The [previous rank](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md#one-positive-test-on-a-downward-closed-region) was itself a function of degrees on this region. A reader with free degrees could recover it and select the corresponding odd comparison without a NOT. Here the threshold for **rank** is one degree lower than the threshold for **answer**. Set

```math
Z_0=\binom{k}{2}+h(k-h-2)+(k-3),\qquad
J=\min\{L,\max\{0,Z-Z_0\}\},\qquad
T=\begin{cases}
J & H=0,\\[0pt]
L+R & H=1.
\end{cases}
\qquad (3)
```

All constant threshold tests of $J$ are positive. Both regions may use rank $L$. This shared endpoint matters even for a one-unit gap in (2).

## Realizing (3) inside the circuit

Cut the $q$ old NOTs out, treating each former output as a port to be filled. Keep the $B$ binary gates once. The old output is now a positive function $G$ of the graph and these ports. Its value with all ports one dominates $F$. Each old NOT input $u_i$ depends on the graph and earlier ports alone.

Use a binary tree on the ordered ranks $`0,\ldots,2^p-1`$. Collapse the final aligned block $`[L,L+K)`$ to a single leaf at depth $c$, with flag $D$. The other $L$ leaves retain depth $p$. Start with the root active. At each depth $`i=0,\ldots,p-1`$ take the OR, over internal nodes there, of the active flag AND $`(H\lor[J\ge m])`$, with $m$ the first rank of that node's right half. For $`i\ge c`$ also include $`H\land u_{i-c}`$, indexing the old NOTs from zero. Call the resulting bit $`s_i`$.

* Use one NOT on $`s_i`$. AND each active flag with that bit for its right child and with its negation for its left child.
* For $`i\ge c`$ fill old port $`i-c`$ with that same negation. The order makes this acyclic. Keep the collapsed flag $D$ for the output and omit it from all further splits.

For a low leaf $a$ use the positive wire $`O_a=[J\ge a+1]\lor([J\ge a]\land A)`$. Output

```math
\bigvee_{0\le a\lt L}(\mathrm{flag}_a\land O_a)
\ \lor\ (D\land(H\lor A)\land G).
\qquad (4)
```

For $H=1$ the first $c$ bits are all one, only $D$ survives, and the last $q$ bits and all filled ports reproduce the old circuit in order. Thus the rank is $L+R$ and (4) returns $F$. For $H=0$ and $`J\lt L`$ the midpoint tests follow exactly the path to $J$. The old signals are masked. The selected odd cut returns $A=F$. For $H=0$ and $J=L$ the first $c$ bits reach $D$ and the remaining bits vanish. All old ports are then one. Hence $`A\land G=F`$ on these inputs too. This proves both the function and the actual rank, including $q=0$.

**Price.** A positive table for all thresholds of a count of $m$ bits takes at most $`2m^2`$ binary gates. At a new input OR the old test with that input AND the old test one level below. Count degrees at the $v$ vertices, the eligible flags, and the two collections of $N$ edge indicators, each indicator using two ANDs. These are the four table and indicator terms in (1). The collapsed tree has $L$ internal nodes. Budget five gates per node for the masked threshold, its conjunction with the flag, OR aggregation and two children. Budget two further gates per old NOT for injecting its masked input. Allow four gates per low leaf for the odd test and output aggregation and four for the last branch and final OR. This gives (1). No relabelled copies occur in this construction.

**Each NOT is used.** On the low region the witnesses below include every pair $`(J,F)=(j,f)`$ with $`0\le j\le L`$. Fix a single NOT output at all its uses, with no other change. Fixing it to zero kills the unique path for $(0,1)$ and drops that yes. Fixing it to one at a depth with $`i\lt c`$ activates an extra left child on $(L,0)$. This child lies entirely below $L$. Its rightmost descendant survives since all subsequent midpoint tests on that path succeed, so a low odd cut accepts. For $`i\ge c`$ use $(K-1,0)$, which has all last $q$ bits one. Again the extra left child has a surviving lower leaf, so a no is accepted. Every one of these witnesses occurs on each degree class constructed below. This tests two constant faults per NOT. Other circuit changes are unrestricted in the reader bound.

## One labelled degree vector for every score at weight t

Fix $k$ core vertices, including distinct $`c_1,\ldots,c_h,a,d`$. Outside the core put $h$ vertices of each type $`P_j,U_i,V_j`$, two further vertices $`P_0,z`$, and a remaining set $W$ of $`m=v-k-3h-2`$ vertices. Indices run from one through $h$ unless otherwise indicated. Only the specified edges are present.

1. Put in every core edge except $ad$. Join each $`P_j`$ to all $k-h-2$ core vertices other than the $`c_i`$, $a$ and $d$. Join $`P_0`$ to $k-3$ fixed core vertices avoiding $a,d$.
2. Independently for every $(i,j)$ select one row of the following table. Use the second row exactly $s$ times, where $`0\le s\le L\le h^2`$.

   | State | Edges | Contribution to $Z$ |
   |---|---|---|
   | 0 | $`c_iV_j,\ U_iP_j`$ | 0 |
   | 1 | $`c_iP_j,\ U_iV_j`$ | 1 |

3. To obtain $f=1$ add $`ad,P_0z`$. For $f=0$ add $`aP_0,dz`$. Either pair contributes exactly one to $Z$.
4. Allow a rectangle of additional edges between $W$ and $k-3$ fixed core vertices, as specified below.

Every switch replaces a matching by a matching on the same four vertices. Different switches have disjoint possible edges. All core degrees are at least $k-1$ even without $ad$, since its ends gain replacement neighbours. Every $P$ has degree $k-2$, every $U,V$ has degree $h$, $z$ has degree one and degrees in $W$ are at most $k-3$. Thus $H=0$, the only possible clique is the core, $F=f$, and $`Z=Z_0+s`$. The rank equals $s$ under **every** relabelling. The labelled degree vector before the rectangle is independent of both $s$ and $f$.

Before step 4 the weight is $`t_0=\binom k2+(h+1)(k-2)+h^2`$. Pair the rows of the rectangle and pair its columns, discarding one from either pairing if needed. Pick $b$ disjoint two-by-two blocks from the resulting grid. Each supplies one independently chosen diagonal. Fill any fixed $`t-t_0-2b`$ other entries outside those blocks once for the whole class. The diagonals change no labelled degrees. Thus each $(s,f)$ has at least $2^b$ distinct graphs at exactly the same degree vector for any integer in

```math
t_0+2b\ \le\ t\ \le\ t_0+m(k-3)-2b .
\qquad (5)
```

For $`v\ge256`$ both rectangle dimensions are at least $v/3$, so each supplies at least $v/8$ disjoint pairs and there is room for $b$ blocks. The left endpoint is at most $`609v^2/4096+v/2 \le N/3`$, using $`\binom k2\le v^2/8`$ and $`h\le v/64`$. The right endpoint equals

```math
\binom k2+(v-k-2h-1)(k-3)+(h+1)+h^2-2b
\ \ge\ 11v^2/32-77v/32\ \ge\ 2N/3 .
```

Here use $`v-k-2h-1\ge15v/32-3/2`$, $`k-3\ge v/2-3`$ and $`2b\le v^2/64`$. This proves the middle-third claim.

## Reading the scores

In the class just built all rows of a given pair $(s,f)$ supply the same inputs to the reader. Sort the pairs by $2s+f$. Each comparison in every column is nondecreasing in this order. All degree information is constant. Graphs need not be comparable by inclusion.

Apply the decrease argument of [Markov](https://doi.org/10.1145/320941.320945). In topological order the integer prefix of reader NOT inputs is nondecreasing down the rows. Indeed, equal previous prefixes give identical previous NOT outputs, so the next input cannot decrease through positive logic. A strict prefix increase persists upon appending any bit. The final output likewise cannot drop at a fixed prefix. Hence the output has at most $`2^r-1`$ drops. Of the $L$ disjoint adjacent pairs of rows $`(2s+1,2s+2)`$ that require a drop, each missed drop costs at least one entire row. Multiplying by its minimum multiplicity proves (2).

For the upper bound, use only the identity column. In the complete binary tree of ranks repeatedly split the active node by the even comparison at its midpoint, using one NOT on the aggregated decision at each of the $p$ levels. At rank $a$ return the odd cut at $2a+1$. This recovers $F$ exactly in $`O(2^p)`$ binary gates. For a balanced subcollection of $2^b$ graphs per row, (2) is attained. Keep the first $`\min(L,2^r-1)`$ required drops, set both outputs to zero in all other downward pairs, and preserve the first and last rows. The resulting word is nondecreasing on each of at most $2^r$ contiguous intervals. Use the same tree on interval indices with interval-start comparisons, padding by empty intervals at the end. One threshold or constant per leaf reads the word. The statement of sharpness here concerns this subcollection, with no distributional assumption about the whole layer.

**Information boundary.** The reader may freely postprocess degrees and use any positive logic on the comparison table. Returning a binary rank, giving arbitrary complements of comparisons, or disclosing data-dependent branch outcomes for free can destroy the chain. On the other hand one additional bit $A$, determined by the matrix of edge counts between degree classes, suffices to read this specific construction on the whole cube with just $q$ NOTs. Degrees give $H$ and its complement. Where $H=0$ use $A$. Where $H=1$ decode the identity column with thresholds shifted by $2L$ over the $K$ old ranks, and select the two answers with the free guards. On the constructed classes $A$ alone suffices. This explains exactly where this example ceases to work. Raw graph access also gives the original $q$-NOT circuit. No claim here rules out redesign from raw inputs or an especially favourable exact circuit.

## Checks and dependencies

Run `python3 -B fibre.py` and `python3 -B splice.py` in this directory. [Graph tests](fibre.py) check the interval for 99,745 orders and construct 1,164 graph witnesses at four orders from 256 to 401, checking the answer, rank count and degrees before and after relabelling. [Splice tests](splice.py) cover 33,528 abstract cases, 1,380 forced faults and 161 concrete circuit rows. The small concrete circuit controls at orders 16 and 18 use zero filler blocks because these orders have fewer than two remaining vertices. They test the wiring outside the size range for (5).

From the repository root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/Fibre.lean)
```

[Lean](Fibre.lean) checks the prefix and quantitative error inequalities from conditional monotonicity, and the output mask from the three branch conditions. Extend the finite ordered rows constantly after the last row to use natural indices. Lean 4.19.0 reports `propext` and `Quot.sound` for the prefix and error bounds and no axioms for the mask. The derivation of these hypotheses from circuits, the graph construction, multiplicities, wiring, cost and fault analysis are hand proofs.

The common rank and eligibility framework comes from [the earlier GLOBAL proof](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md). The matching replacements are classical [2-switches, section 1](https://arxiv.org/pdf/1110.4977#page=1). $`E_a`$ is the unnormalized count in [Colizza et al., equation (1)](https://arxiv.org/pdf/physics/0602134#page=2) at degree threshold $a-1$. See also [the joint degree matrix, Definition 1](https://arxiv.org/pdf/1302.3548#page=3). The simultaneous degree class with alternating answers, the directly shared circuit and the error tradeoff are deductions here. Priority and independent verification are open.
