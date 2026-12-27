# A middle layer obstruction on a linear number of pairs

This tests a class of substitutions on the [same fixed family](../l2-residual/counter.md) as [the order argument](scores.md). The assignment allows changing the substitution after seeing the producers, matrix and interval. Accordingly there is **one** producer for all the substitutions tested below. The construction uses no external minor premise.

## The class

There is a fixed Boolean subcube $`[L,U]`$ of the $`P=16v`$ host ports. Its variable coordinates include $m$ pairs $`(b_i,c_i)`$, $`m=\Theta(P)`$, and arbitrary separate filling positions. Every word in the subcube belongs to a required closure. Its answer there is exactly

```math
 F=\bigvee_{i=1}^m (b_i\land c_i).
```

We construct this subcube below, independently of $n$. On $n$ source bits take $`t=\lfloor n/2\rfloor`$ logical pairs, with the last bit unused if necessary. Put columns $`e_j,e_j+\tau`$ for pair $j$, where $`e_1,\ldots,e_t,\tau`$ are linearly independent, and an extra zero column if needed. A representation of $`\tau`$ uses both members or neither of each pair and an odd number of pairs. Thus the span function $f$ is the OR of the logical pair conjunctions. Use **any interval containing weight** $t$, in particular one of growing width. Take $`t\le m`$.

Allow any wire or constant per host port mapping these window inputs to the correct closures **in this subcube**. No layout is specified within the subcube. Repetition, permutations, unused pairs, copies mixed together, different placements for different matrices or windows, and arbitrary filling by wires are allowed. It even suffices to require the subcube and correctness on the middle layer alone. For the following stronger version, allow a common positive circuit of $g$ additional physical binary gates in the substitution. Its outputs may fan out freely. Correctness on this layer forces $`F=f`$ there.

## Four words defeat one cut

Count touched pairs by $`T=\sum_i(b_i\lor c_i)`$. Use $`D=\lceil\log P\rceil`$ and rank $`R=\lfloor T/D\rfloor`$. A fixed producer will write this rank in binary on the subcube. Say $g$ gates are used. Freeze every logical pair whose variable occurs directly as a gate operand. This affects at most $`2g`$ pairs even with arbitrary reuse. Freeze one more if needed to leave an even number $a$ of free pairs. In each frozen pair keep just its first member on. Set any extra variable to zero. Thus $`a\ge t-2g-1`$. Suppose

```math
 a\ge 2D. \qquad (4)
```

Now every gate is constant. Vary the $a$ pairs on their own weight-$a$ layer. Every transversal, one member of each free pair, is a no. So a physical conjunction using no zero pin must use **both different members of one free pair**. Any other such conjunction could be made true on a transversal. Moreover every free pair is used this way. Test the yes consisting of both members of this pair, neither member of another, and a transversal elsewhere.

Take two complementary transversals as the no words. For the yes words partition the $a$ free pairs into equal halves and enable both members of the first half, then both members of the second half. Each single variable occurs once on each side. A physical pair with a zero pin contributes equally in total. A physical pair using a free matched pair contributes twice on the no side and once on the yes side. Therefore

```math
 T(N_1)+T(N_2)-T(Y_1)-T(Y_2)
 =\#\{\text{physical pairs without a zero pin}\}\ \ge a. \qquad (5)
```

There is a no with count at least $D$ above a yes, hence strictly larger rank. Thus the two transcript extremes are in the wrong order for **every** proposed substitution. Even arbitrarily small positive powers $`n=\lfloor P^\epsilon\rfloor`$ with $`0\lt\epsilon\lt1`$ and $`g=o(n)`$ work eventually, for the same producer at each host order. On the other hand $t$ positive ANDs suffice to escape inside this subcube. For each logical pair put its AND in one physical slot and a one in the partner, with all other pairs zero. Then $`F=f`$ and $T$ is constant. This last observation is for the stated rank (or the guarded circuit below), and gives a linear order for the extra substitution cost here.

## A linear subcube by breadth first search

In the connected four-regular host of fixed edge expansion $`\alpha\gt0`$, grow a breadth first tree. Stop at the first ball of size at least $`v/256`$. Its size is at most $`5v/256`$ for large $v$, the preceding ball has size at least $`v/(5\cdot256)`$, and at least $`\alpha v/(4\cdot5\cdot256)`$ vertices are in the last layer by expansion of the preceding ball. Keep one final-layer vertex per distinct tree grandparent. This retains at least a sixteenth of the layer. We may keep precisely a sufficiently small fixed positive fraction of $v$, called $m$. Keep the two-edge descending arm for each such grandparent. Join the grandparents by their minimal connecting subtree in the breadth first tree, with any one internal-tree vertex designated the source. Call this connecting tree $H$. It has at least two vertices. It is disjoint from the arms except for the grandparents. In the union tree every member of $H$ has degree between two and four, since every leaf of $H$ is a grandparent.

At each member of $H$ allow exactly the tuples on the tree edges of parity zero except for parity one at the source, with all spare bits zero. On each arm the first vertex allows zero, plus the tuple with both arm bits one if $`b_i=1`$. The last vertex allows zero, plus the tuple with its arm bit one if $`c_i=1`$. Always set spare bits to zero in these tuples. Each slot is one physical port.

An enabled pair allows that arm to carry one, the others zero. The requested residual parity on $H$ has even sum and can be solved on its tree, yielding a coherent assignment. On a false word all arms are blocked. At the first vertex of each arm with $`b_i=0`$ take the constraint that its incoming bit is zero. For the other arms take equality at that vertex and zero at the last vertex. With the equations of $H$ every coefficient matches at both ends and the right sides sum to one. Use [the offset rule](../l2-residual/gap.md#the-product) on the original graph. The location of the auxiliary source does not change the host charge.

Outside the tree reserve [the same extra edge and length-three path](../l2-residual/span.md#route-once-with-spare-paths) with the same tables. These exist since outside the ball there are at least $`2v-4\cdot5v/256`$ induced edges. Even after removing the ends of one such edge, there are more edges than vertices. A simple graph without a three-edge path has components that are stars, triangles or isolated vertices, by taking a longest path. Give all remaining unused vertices a zero tuple and allow up to seven predetermined further positions apiece. Tree equations use no coefficients here. These choices give exactly the subcube promised above, with arbitrary fillings. The minimum weight is below $`2v`$ and there is room for a fixed baseline $`4v`$ by adding fillings, since the tree uses fewer than $`5v/256`$ vertices. One may restrict attention to the resulting interior weights $`[4v,4v+2m]`$.

**Six-word coverage.** Every subcube word has the [wire product witnesses](../l2-residual/span.md#six-equal-weights) at its own weight. On a yes use the extra edge. On a no keep both arm tables constant and in both candidate assignments put zero on all arms and spare edges. On the edges internal to $H$ use all zeros in the first assignment and all ones in the second. Each vertex of $H$ sees a change and has between two and eight allowed tuples. Thus the four-position exchange there is legal. Use the reserved path as in the cited proof, keeping other tables constant. In particular a singleton on an arm creates no conflict. Both rows have coherent witnesses, one opposite column recovers the given no, the other has an inconsistent edge, and the hole columns have holes. The two source positions used per exchanged table on all six words ensure equal weight. The usual logical-to-physical pair placement with fixed filling gives a **single** wire embedding for the entire cube, of weight $`4v+|x|`$ for even $n$, also attainable for odd $n$ by assigning the unused variable to one more filling. Its failure of (1) cannot be blamed on missing individual witnesses.

## Physical circuit and legal continuation

For $`q=\lceil\log(1+\lfloor m/D\rfloor)\rceil`$, $`2^q=\Theta(P/\log P)`$. First form the $m$ ORs and all positive count thresholds for $T$. For the first $i$ terms, threshold $j$ is the previous threshold $j$ OR the conjunction of term $i$ with the previous threshold $`j-1`$. Use constants for trivial bounds. This costs at most $`m(m+1)`$ binary gates beyond the ORs. Rank threshold $j$ is count threshold $`jD`$.

Emit the $q$ bits of $R$ as actual successive NOT inputs. At each binary-tree level OR together the parent indicators ANDed with the rank threshold at the split of the parent interval. The root indicator is one. Feed this bit to a single NOT. Generate both child indicators by ANDing the parent with the bit or its complement as appropriate. Only the correct parent is active by induction. Out-of-range thresholds are zero. The binary cost is at most $`4(2^q-1)`$, by charging at most four gates per parent, with $q$ unary NOTs. There are no complemented input wires. This network alone already obstructs (1). It can precede a full legal separator with unrestricted size by enumerating the $`2^{2v}`$ coherent rows and ORing the ANDs of their ports, which costs at most $`v2^{2v}-1`$ binary gates. To use every NOT, apply the [four-gate identity](../l2-residual/counter.md#even-a-literal-cut-can-enforce-the-comparison) per complementary pair around this answer. This does **not** meet the cap.

There is also a conditional continuation **at the cap**. Let a full separator of size $s_0$ with $k_0$ NOTs be available on this very host. Write $`K=\max(k_0,q)`$. The following circuit works on both full closures, has the obstruction, and costs at most

```math
 \begin{aligned}
 k'&=2+K\quad\text{NOTs},\\[0pt]
 s'&\le s_0-k_0+(2+K)+P+2+3K+3+4K\\[0pt]
   &\hspace{12mm}+m+m(m+1)+4(2^q-1)+(2m-1).
 \end{aligned} \qquad (6)
```

* Use the first two NOTs on the OR of ports outside $U$ and the AND of ports required by $L$. From these and their complements compute the subcube flag and its complement with two binary gates. The two reductions use at most $P$ binary gates because the sets are disjoint. Both first bits are fixed on the subcube.
* Keep both binary networks. At each NOT position multiplex the two proposed producers by the flags using two ANDs and one OR. Use one actual NOT on the selected input and supply that output to both networks wherever the corresponding NOT output would have been used. Pad the shorter list with zero inputs. Supply the selected input bit itself to rank logic where needed for the child indicators. Induction in NOT order shows that on each branch the selected network behaves exactly as before. The rank word on the subcube has fixed leading status bits and possible trailing zeros. All earlier shared binary gates are counted only once.
* On the subcube select the $`2m-1`$ gate answer $F$, elsewhere the original separator. This uses three further binary gates. Include $`4K`$ gates for identity wrappers to retain all selected pairs even if their outputs would otherwise be unused. No test of the input promise is needed.

If $`2^{k_0}=o(P)`$, then $`2^{k'}=o(P)`$ and the extra size in (6) is below $`4P^2`$ for all large orders. Thus a separator with $`s_0\le P^8-4P^2`$ and that NOT bound suffices. Even without slack the overhead is additive. I have no proof that a separator with the required budget exists, or that one at the exact cap has this slack. Simply appending $q$ fresh NOTs to a hypothetical separator would not give the stated asymptotics.

## Which change of map matters

The argument actually uses only a common list of slot functions that recover wires or constants on every proposed image and realize $F$ there. For example, consider the [fixed permutation network](scores.md#choose-permission-sites-after-routing) with variable programming, unary permission leaves and outputs going to the two occurrences of each logical AND in a physical pair bank. For this description the switches must retain the specified two-tuple relations, and the unary leaves their specified tables, up to any common edge translation. Relays carry fixed equality, allowing fillings preserving that equality. Require the pair OR to be the promised answer on these images.

At a leaf detect both values of its routed bit by ANDing the two ORs of the eight ports in each half, at most 15 gates. This detects an enabled permission under any translation. At a switch the same test on a cycle incidence detects whether that edge belongs to the matching. At each output of a switch OR the two incoming permissions gated by their corresponding matching indicators. The matchings make this an exact positive propagation through the successive layers, at most $`4\cdot15+6`$ gates per switch, with known interconnections free. Thus even with programmable permutations there is one fixed binary decoder independent of the program. Apply (5) to its outputs, charging the decoder once. This variant concerns that fixed physical network, at any order fitting the routing. The subcube continuation (6) is for the direct subcube, without a varying program.

For the direct rank producer alone there is a simple escape **even by wires** if the subcube restriction is removed. In the same breadth first ball one can reserve twice as many arms as needed by initially halving $m$. Use one half in the construction, leaving the other arms outside its tree. Use the second half for a new minimal tree instead, with every original arm vertex fixed to the zero tuple. Indeed all those vertices are in the last two levels, off the second connecting tree and off all its arms. Reserve the edge and path outside the ball. Use new fixed fillings, keeping the old arms pinned. The original rank is identically zero on this embedding. This escape concerns the rank alone, since the other branch of (6) can compute additional information.

For a general map to arbitrary host words, there is no reason why the old pair OR still represents the answer or why the same cheap decoder reads a matching of live wire slots. For a general positive map even on the subcube, $t$ additional gates already circumvent (5). These are the first missing implications for using this obstruction against the unrestricted question.
