# Trading one input of a seed for thresholds on the other tree bits

Use [the zero convention](first.md). Here and below the letter $U$ denotes the tree-only rejection event in K3 when no graph edges are missing. We construct increasing events on the actual $r$ tree bits. There are no new inputs. This step constructs many places where changes can be made simultaneously. Later we will have to control how much changing one place costs on later ranks.

## 1. Witnesses on blocks

At the level of whole seed failures write $U$ as a union over minimal supports $P$. In the two branches together choose two of three children at each retained majority. Thus $P$ is a set of disjoint seed blocks, and its term requires failure of each block in $P$. Every such set is minimal, by the disjoint recursion, and the full collection is an antichain. The number of terms in that collection is immaterial.

A seed has $m$ bits. Its failure is an increasing event of minimum zero size $b$, transitive on its positions by translations of the polynomial values. Every bit occurs in some minimum word. In particular
```math
b\ge\lfloor m/l\rfloor=\Omega(\sqrt m)
```
since the translates of the identity polynomial's witness include this many disjoint sets of $l$ positions, where $`l=\Theta(\sqrt m)`$ is the number of evaluation points. These facts use the [fixed seed convention](https://github.com/amcnamara/research-complexity/blob/2c4469009bb0772185ea562d9e1609c88fa8e7eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output).

We will change polynomially many distinct supports of one type, all of size $`K=O(j)`$. For a selected support distinguish a raw bit $i$ in one of its seeds. Use as internal positions the remaining $`p=Km-1`$ bits of $P$. Use as free positions $F$ **all** the bits outside $P$, together with $i$. Thus $`N=|F|=r-p`$. For the conjunction on $P$ write $`G_0,G_1`$ for its two sections on the internal positions at $`i=0,1`$ in the zero convention. Replace its term by
```math
G_0\ \lor\ (G_1\land f(F)). \qquad (4)
```
The old $f$ is the indicator of $i$. Every increasing $f$ preserves order. A changed answer requires $`G_1=1,G_0=0`$, called the pivotal internal event.

## 2. Enough supports with balanced labels

Group the two branches by depth. For $`0\le e\le j-3`$ there are $`n_e=2^{e+1}`$ fresh seed blocks, one per node. At depth $`e=j-2`$ group the terminal triples, $`n_e=3\cdot2^{j-1}`$ blocks. Let $`l_e`$ be the prescribed number of selected blocks at depth $e$.

Here is an explicit abundant type. Start with two active nodes. While there are fewer than 64 active nodes, at each nonterminal level split one node into both children and at each other node select the local seed and continue down just one child. Thereafter use this latter option at every nonterminal node. Select two blocks in each active terminal triple. The number of active nodes initially grows by one per level. Eventually all these operations fit since $`j\to\infty`$. We have $`1\le l_e\le n_e/2`$ throughout and $`K=\sum_e l_e=O(j)`$.

Take the group of binary additions modulo two, bit by bit, to the paths including the branch bit and down to the terminal nodes, and a simultaneous cyclic shift of all terminal triples. The additions on shorter paths use the corresponding prefixes. This group has order $`3\cdot2^{j-1}`$, acts transitively on blocks at each depth and preserves the type. We use full orbits. There are more than $`r^{20}`$ such orbits eventually. To see this, fix the first 62 splitting steps, leaving 64 distinct paths. Each path has an independent binary suffix of length $`j-O(1)`$ before the terminal triple. Require the first 64 prefixes to have no nonidentity translation symmetry. In fact the unique selected seed at depth zero forces the first translation bit to vanish. At every splitting level the active nodes are determined by the support, and the unique split node there must be fixed. The last split fixes the whole prefix through that level. At the next level a translation of its last bit cannot preserve the active set since at least one unsplit parent has only one active child. Thus all 64 prefixes are fixed. Each has a unique terminal descendant, forcing all remaining translation bits to vanish. No nontrivial triple shift fixes a selected pair. There are at least $`2^{64(j-O(1))}`$ choices, with $`2^j=\Theta(r/m)`$. Dividing by the group order proves the supply.

Form a collection of supports, called a packet here, as follows. For each depth $e$ and each of the $m$ physical offsets use $`n_e-l_e`$ fresh full orbits. In each such orbit distinguish one selected block at depth $e$ in the representative and transport it by the group. Mark the given offset in the distinguished block, keeping that offset in every image. This is well-defined because the stabilizer is trivial. Always use new orbits. A packet has $`(N-1)3\cdot 2^{j-1}`$ members. With a uniform member and a fixed coordinate $a$ at level $e$,
```math
\Pr(a=i)=\frac{1-l_e/n_e}{N-1},\qquad
\Pr(a\in F)=N\Pr(a=i). \qquad (5)
```
In addition the distribution of the role of any position in the internal event is the same in every packet. Indeed selection has probability $`l_e/n_e`$, the distinguished block is uniform within its prescribed depth and every offset is equally frequent. The other selected blocks enter only through identical seed factors.

Fix a spare terminal block and a hub bit in a different terminal block. For any other coordinate $a$, **every packet** contains supports missing its block, the hub block and the spare block all together. This follows by a union bound, since the first inclusion probability is at most one half and the last two tend to zero. A choice of support missing these blocks gives access to both $a$ and the hub in $F$.

## 3. The exact sum identity

Use a packet for each threshold $`k=1,\ldots,N`$, replacing $f$ in (4) by $`[|F\cap X|\ge k]`$ for a tree zero set $X$. Count the answers of these terms **with multiplicity**. At every tree weight both the sum of answers and the sum of incidences of **each individual bit** are exactly the old ones.

For a proof let every tree bit have independent common zero probability $q$. Equality of means as polynomials is equivalent to equality of counts at every weight by dividing by $`(1-q)^r`$ and comparing powers of $`q/(1-q)`$. Apply this also to the product with an individual zero indicator. For independent free bits write $Y$ for their count. The average of the $N$ thresholds on one free word equals $`Y/N`$, with mean $q$. For any internal bit the pertinent joint means are therefore the original ones after summation, by the role balance across packets. For a free bit $a$ its new joint mean with the threshold, averaged over $k$, is
```math
q^2+q(1-q)/N .
```
The old one is $q$ if $`a=i`$, and $`q^2`$ otherwise. Equation (5) makes their averages identical. The factor from the pivotal internal event is the same at every term by transitivity and independence. The $`G_0`$ part is unchanged. This proves the identity for every common bias, hence for the integer counts.

We may take polynomially many copies of the whole sequence using disjoint **lists of supports**, still on the same physical bits. Below we need fewer than $`r^{10}`$ packets. Their variable sets overlap. A sum identity alone is insufficient for the union. The next step bounds its error on the ranks in use.
