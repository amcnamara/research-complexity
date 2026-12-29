# Extra zero coordinates do not reduce the width bound

**SYMMETRY · [structure](../../../../../../OBLIGATIONS.md) · candidate.** Use the [overlapping unary family](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) on $m$ bits. Adjoin $h$ zero bits, apply one bijection $H$ of the entire enlarged cube fixing zero and colour, and accept **exactly** the images of the original nonzero endpoints with this suffix. Let $a,b$ be fixed positive upper bounds on the number of input names per output of $H$ and its inverse, respectively. The order, inverse, layout of all copies, and even $h$ may depend on the instance.

For every such choice, for every sufficiently large original dimension in the family, the exact residual width satisfies

```math
w\ \ge\ 2^{\Omega_{a,b}(m^{1/(512ab)})}
```

on the polynomial-time printable family, and $`w\ge 2^{\Omega_{a,b}(m)}`$ on the existence family. These are the [original exponents](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) in the **original** dimension. The estimates are uniform in every finite $h$. In particular polynomial padding cannot produce polynomial width in the enlarged length or in the fixed-slot print length. Residual width counts distinct suffix functions at a prefix cut, maximized over cuts, including rejection if present. The exact rejection requirement on all other words matters.

The proof uses a weaker hypothesis. The forward coordinates can be arbitrary fixed functions of at most $a$ original data bits each, with any finite number of outputs. Each old edge bit must be recoverable by one fixed function of at most $b$ output bits on the **allowed images only**. No decoding promise is needed elsewhere. The same functions must serve both layers. The existence of a local inverse for a prescribed bijection on a larger cube is a separate issue.

## Input and two local maps

Here are the objects needed from the [construction](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#the-unary-pair). A connected simple bipartite graph has $n$ vertices per shore, between two and three incident edges at each vertex, and $`5n/2\le M=|E|\le 3n`$. There are $`m=M+1`$ old bits including blue colour zero. On blue words write $`r_i=[i=1]`$ for the offset on the left shore and form two layers of raw edge bits

```math
A(u)_{ij}=r_i\oplus u_i,\qquad B(v)_{ij}=r_i\oplus v_j,\qquad (i,j)\in E .
```

The left and right label vectors each range over all $n$-bit strings. The two fixed sets $U,V$ of the unary compositions consist respectively of these words. They intersect at the two common constant labellings in offset coordinates. The source is $`0=A(r)\in U\setminus V`$. Write $`F=(U\triangle V)\setminus\{0\}`$ as a set of edge words, suppressing colour. All $`2^{n+1}-5`$ answers are blue.

Use $Y$ for the new coordinate set. Write $`L(x)=H(0,x,0^h)`$ in the ticket setting. Generally let $`L_j`$ read old edges $`T_j`$, and let $`D_e`$ recover old edge $e$ from new names $`J_e`$. Thus $`|T_j|\le a`$, $`|J_e|\le b`$, and $`D(L(x))=x`$ for $`x\in F`$. Complete any partial local tables arbitrarily on unused patterns. The Boolean function under study is $`[y\in L(F)]`$ on the full new cube.

**Recovery extends to both whole layers.** For a chosen $e$, checking $`D_e(L(A(u)))=A(u)_e`$ inspects at most $`ab+1`$ left labels. At most three left assignments are excluded from $F$. If $`2^{n-ab-1}\gt3`$, every pattern on the inspected labels occurs on an allowed assignment. Therefore this equality holds for every $u$. The same proof applies on the right, where at most two assignments are excluded. This includes the common words and deleted source. In particular $D$ is a left inverse on the union and the images retain their precise overlap. This argument makes no assertion about recovery on arbitrary old data.

## Partition by decoder reads

Let $`k=ab`$, $`\epsilon=1/(64k)`$ and $`B_0\to\infty`$ with $`B_0\le m`$. Use the graph condition from the [graph note](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md). Every set of at most $`aB_0`$ edges contains a forest retaining at least a $`1-\epsilon`$ fraction. Mark the coordinates in

```math
J=\bigcup_{e\in E}J_e,\qquad |J|\le bM.
```

A block can have arbitrarily many positions, provided it has at most $`B_0`$ marks. This counts a name just once even if many inverse rows read it. A product box allows a set of patterns on each block independently. For any partition into such blocks every exact cover of $`L(F)`$ by boxes needs $`2^{\Omega_{a,b}(n)}`$ boxes.

We give the reduction to [Steps 1–3 of the earlier proof](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#1-a-small-cover-would-allow-independent-choices-in-each-block) explicitly. In particular we check where bijectivity, total length and block size could have entered.

1. **Local equations.** On a mixture of blocks of $`L(A(u))`$, recover edge bits by $D$ and remove the offsets. Compare two edges incident to the same left vertex. The data support, across all blocks, has at most $`s=2k`$ labels. Diagonal mixtures satisfy every comparison by the extension above. The same holds for right mixtures on the right. For arbitrary $y$, if $`y\in L(F)`$ then $`D(y)\in F`$. Only this direction is needed to reject a failed mixture.
2. **Packing.** For clarity, with fewer than $`n/4`$ pins on the left, choose two edges meeting on the right with distinct free left endpoints. There are more than $n$ edges incident to free left vertices. Give their two labels opposite values and make the first raw bit one. Temporarily fix all free labels used to recover the pair, at most $s$. The two desired labels are among these reads by diagonal recovery. Every resulting mixture fails the right test and differs from the source after decoding. Take a maximal packing of left comparisons that can fail, disjoint on their free supports **before** this temporary freeze. If the packing has size $t$, at least $`t-s`$ of its comparisons are untouched. Vary all patterns independently on these disjoint supports. All diagonal words are accepted. Each covering box must omit at least one pattern on each surviving support. Otherwise one can splice diagonal words within that box, matching a failure block by block. The result fails both tests after decoding. Thus for $C$ boxes

```math
1\le C(1-2^{-s})^{\max(0,t-s)} .
```

Discard the temporary freeze and pin every free label of the entire packing to zero. By maximality any still active comparison has lost a free label. At most $s$ rounds suffice. Reaching $`n/4`$ pins already implies $`\log_2 C=\Omega_{a,b}(n)`$. Otherwise the resulting $`O_{a,b}(1+\log_2 C)`$ pins suffice to make **every** left mixture satisfy its left equations. Interchange shores for the right. There is no need to enforce the other inverse rows, the suffix, or even membership in the image on these mixtures.

3. **Counting what a block can use.** For a block $I$ the graph pruning in Step 2 of the earlier proof uses only the sets

```math
T_{e,I}=\bigcup_{j\in J_e\cap I}T_j,\qquad
G_I=\bigcup_e T_{e,I}\subseteq\bigcup_{j\in J\cap I}T_j .
```

Consequently $`|G_I|\le a B_0`$, **regardless of** $`|I|`$, and $`\sum_{I,e}|T_{e,I}|\le kM`$. Weight each edge of $`G_I`$ by its number of demands $`T_{e,I}`$. The earlier decreasing-weight forest argument and a cheapest depth residue modulo $`l=64k`$ lose at most $`(\epsilon+1/l)kM=M/32`$ comparisons overall. The forests left in the blocks have component diameters at most $`2l`$. Unmarked coordinates cost no demand weight. Multiple actual reads of a marked coordinate are charged in the sum.

4. **Contradiction.** Step 3 of the earlier proof now has the identical graph, radius $`R_0=4kl`$, and pin budget. In detail, if $`\log_2 C`$ is sufficiently small compared to $n$, remove comparison edges meeting the radius-$`R_0`$ balls around pins. At most $`9n/128`$ further edges are lost for sufficiently large $n$. More than $`2n/(1-\epsilon)`$ edges remain, so some component has more than $`aB_0`$ edges by the forest condition. Bounded degree gives two vertices $x,z$ in it at original distance greater than $`R_0`$.

In each block, labels constant on each forest component make both mixtures agree on the **queried new bits** of every retained comparison edge. Their decoded labels must therefore coincide along the comparison path from $x$ to $z$. Yet one incident decoder at each end uses a combined set of at most $`2k`$ shore labels containing the two ends. Join these labels when they share a forest component in some block. The class of $x$ excludes $z$, since each join costs distance at most $`2l`$. Even one more join cannot reach a pin. Put one on all block components meeting this class and zero elsewhere. This respects the pins, and all blocks agree on the combined set with one diagonal labelling. Diagonal recovery gives distinct values at the two ends, a contradiction. In particular the last step only uses recovery on each whole layer.

## From products back to width

Cut any order after each $`B_0`$ marks except the last group, attaching all remaining unmarked positions to the last block. This makes $`q=\max(1,\lceil |J|/B_0\rceil)`$ blocks. Group accepted words by the vector of residuals at the $`q-1`$ internal boundaries. Within a group, choosing each block from any member preserves all boundary transitions and final acceptance. This gives a cover by at most $`w^{q-1}`$ boxes on **all positions**. The product bound forces $`q\ge2`$ for large $n$ and gives

```math
\Omega_{a,b}(n)\le(q-1)\log_2 w
\le (bM/B_0)\log_2 w .
```

Thus $`\log_2 w=\Omega_{a,b}(B_0)`$. Use $`B_0=\lfloor n^{1/(512ab)}/a\rfloor`$ for the explicit family and $`B_0=\lfloor\lambda n/(2a)\rfloor`$ for the existence family with the original constant $`\lambda\gt0`$. All unmarked output bits remain part of the exact scan. The argument avoids any deterministic-width assumption about existentially forgetting variables.

The result concerns a fixed instance and a variable vertex label. It gives no time lower bound for choosing a colour from the printed instance. On the other hand, even if all the labels are lengthened, the allowed set still has only $`2^{n+1}-5`$ elements. At each cut there is at most one nonempty residual per element plus the empty residual. Thus the linear exponent by existence is tight up to constant factors in original dimension.


## Realization and print on the enlarged cube

Write $`d=m+h`$ and $`p=\lceil\log_2(d+1)\rceil`$. Before changing names take

```math
S^+(x,t)=(S(x),0^h),\qquad P^+(x,t)=(P(x),0^h)
```

with $x$ now including colour. Every mutual edge has both ends on the zero slice, since both proposals clear the suffix. All other words are isolated. This keeps the whole graph on the slice, including the source edge, both internal words and all disconnected paths. The pair remains unary and costs $`2d(p+2)`$ bits plus headers in the fixed-slot format, using name zero for an ignored input.

Under the required full bijection, $`H S^+ H^{-1}`$ and $`H P^+ H^{-1}`$ transport every mutual edge and preserve source and colour. Charge $`d((a+b)p+2^a+2^b)`$ bits for both directions and at most $`dp`$ for the order. A transformed proposal row consults at most $a$ unary outputs, hence at most $a$ inverse rows. Tabulate the resulting function on at most $`ab`$ distinct names. This costs at most $`2d(abp+2^{ab})`$ bits for the pair plus headers. All headers together cost $`O_{a,b}(\log(d+1))`$. Given the two tables, substitution, name deduplication and printing take polynomial time, also by sequential scans. The lower bound grants free nonuniform choice of $H$ and the order. No uniform search for them is assumed.

With $`d=O(m^c)`$ for a fixed $`c\ge1`$ and fixed-slot length $`N'=\Theta_{a,b}(d\log d)`$, the explicit lower bound has log width at least of order $`(N'/\log N')^{1/(512abc)}`$. No claim of superpolynomial growth in $d$ is needed for arbitrarily fast padding. If comparing to the original optimal residual count $`w_0`$ itself, zero padding plus identity already permits width at most $`w_0+1`$ by scanning the suffix last. The surviving lower bounds are in $m$. On the linear-exponent examples $`w\ge w_0^{\Omega_{a,b}(1)}`$ since $`w_0\le2^m`$.

## Formal boundary

[Reads.lean](Reads.lean) proves the bound on read-list length with multiplicity, agreement of the decoder on marked coordinates, the $`ab+1`$ bound, recovery on a whole layer from coverage of these patterns, and the image test $`y\in L(F)\iff (D(y)\in F\ \land\ L(D(y))=y)`$. The last equality cannot generally be omitted. Lean 4.19.0 reports `propext` for `length_bound` and `needed_bound`, `propext` and `Quot.sound` for `marked` and `extend`, and no axioms for `image_test`. The pattern count, product cover, graph estimates, width and printing arguments are hand proofs. This extends an earlier candidate and has no independent review credit.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Reads.lean")
```
