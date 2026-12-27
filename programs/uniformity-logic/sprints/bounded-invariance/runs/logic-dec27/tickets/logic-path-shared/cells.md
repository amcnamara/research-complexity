# Partitioning labelled digraphs with almost one cell per orbit

Let $`N=2^{u^2}`$ for the digraphs with loops on $u$ vertices. There is a deterministic polynomial-time map from a graph to a cell key satisfying the following conditions.

* Every cell lies inside a single vertex-relabelling orbit. Its key gives a representative in the cell and the exact cell size. Given a uniform integer below $`u!`$, a deterministic polynomial-time map samples a uniform graph of the cell.
* The number of cells is at most $`(1+O(u^{-2}))N/u!`$. Every partition refining the orbits needs at least $`N/u!`$ cells.

No full canonization algorithm on arbitrary graphs is assumed. Some orbits can be split. All graphs, including those on split orbits, must still be sampled with the right weights.

## Labels from four vertices

For $`u\ge4`$ use ordered tuples of four distinct vertices as anchors. For $`u\lt4`$ take the whole vertex set in every order. Given the tuple and a specified set of remaining vertices, first tag each remaining vertex by its bits **going to** the anchors, in order. Then color it by its tag and its counts of outgoing edges to each tag class of the remaining vertices, in lexicographic tag order. Empty classes can be omitted. Include loops. These colors commute with relabelling the tuple and the remaining set together.

**Whole orbits.** Try all ordered anchor tuples with every other vertex as the remaining set. Whenever the colors are distinct, order the anchors first, then the rest by color. If any tuple succeeds, take the least binary adjacency matrix over all such orders. This representative identifies the whole orbit. Two isomorphic inputs try corresponding choices, and common representatives imply isomorphism. The number of tuples attaining this same minimum is the automorphism group size. Indeed automorphisms act transitively on the orders realizing the same matrix by composition, with trivial stabilizer on a full order. A tuple determines its successful order and can be recovered from that order. Thus dividing $`u!`$ by the count gives the cell size. A uniform permutation of the representative gives the uniform cell law.

**Split orbits.** Only graphs with no success use the following rule. Failure above is an orbit property. Take consecutive four-vertex blocks in the original label order. For the block ending at position $`s=4j\le u/2`$, use as remaining vertices only positions after $s$. Call this block regular if each of the 16 possible tags occurs at least $`\lfloor(u-s)/32\rfloor`$ times among those vertices. Use the first regular block. If there is none take the singleton cell, recording $`s=u`$. Otherwise fix positions one through $s$ and sort the suffix by its colors from this block, **keeping the original relative order within each color**.

The key contains $s$ and the resulting matrix, using $`s=0`$ for whole orbits. The suffix color multiplicities $`m_1,\ldots,m_l`$ in sorted order can be included. For a regular block the exact cell size is

```math
\frac{(u-s)!}{\prod_{i=1}^l m_i!}.\qquad (3)
```

To see this, any permutation of the suffix preserves all earlier regularity decisions, since each earlier suffix includes the entire permuted set and each earlier anchor is fixed. The final colors travel with the vertices. Undoing the stable sort amounts to choosing a word containing the specified numbers of each color, placing the sorted vertices of each color in their indicated positions in order. Each word gives an input with this key. Different words give different input matrices because the color sequence can be recomputed from the input. Conversely the original input's color word and the sorted matrix determine its entire matrix. This also proves that the representative itself belongs to the cell, even in the presence of automorphisms.

Every size divides $`u!`$. Reduce a uniform integer below $`u!`$ modulo (3) and unrank the word. With $n$ positions left and $W$ completions, the first-symbol block for a color with current multiplicity $b$ has $`Wb/n`$ words. This gives an integer algorithm using $`O(u\log u)`$-bit factorials. For whole orbits use ordinary permutation unranking. The map [cells.py](cells.py) tries at most $`u^4`$ tuples, counting and sorting polynomial-size lists and relabelling one matrix per success. The work is polynomial on every graph.

## Counting the exceptional cells

First, the total number of orbits is $`(1+O(u^2 2^{-u}))N/u!`$. Indeed a permutation moving $r$ vertices moves $`u^2-(u-r)^2\ge ur`$ matrix positions. Each cycle of length at least two forces equality of its entries, costing at least half its length in independent bits. The chance a uniform matrix is fixed is at most $`2^{-ur/2}`$. There are at most $`u^r`$ such permutations, and a nonidentity moves at least two vertices. Summing the geometric series bounds the expected number of nonidentity automorphisms. Sum the reciprocal orbit size over all matrices, or equivalently sum the automorphism counts divided by $`u!`$.

The split cells need a stronger estimate than a high success probability. If a failed graph were charged one singleton, a failure fraction of $`2^{-u}`$ could still cost $`2^{-u}u!`$ times the target. Instead sum reciprocal **cell** sizes. For a uniform random matrix the normalized count, in units of $`N/u!`$, is the expectation of $`u!`$ divided by its cell size.

**Regularity.** Different blocks use disjoint columns when forming tags, so their regularities are independent even though the suffixes overlap. Within a block the tags are independent uniform 4-bit strings. Each tag count has mean $`(u-s)/16`$. The binomial lower-tail bound at half the mean and a union bound show the probability of failure is at most

```math
p_u=16\exp(-u/256).
```

There are $`\lfloor u/8\rfloor`$ eligible blocks. The no-regular-block contribution is at most $`u! p_u^{\lfloor u/8\rfloor}=\exp(-\Omega(u^2))`$ for large $u$.

**Ties given the exposed columns.** For a candidate block $j$, condition on the columns through $`s=4j`$, including that this is the first regular block. Do **not** condition yet on failure of whole-orbit recognition. The suffix square is still a matrix of independent fair bits. Every tag class there has size $`\Omega(u)`$ for large $u$. In any one suffix row the 16 class counts are independent binomials. Each has maximum atom $`O(u^{-1/2})`$ by the central binomial bound, so every prescribed vector of counts has probability at most $`A u^{-8}`$ for an absolute constant $A$. Different rows are independent, using the directed model including loops.

Write $`F=\prod_i m_i!`$ for this suffix, whether or not the fallback is used. It counts exactly the suffix permutations preserving the colors. A permutation moving $r$ points forces a match to the first color on at least $`r/2`$ other rows, by examining cycles. With at most $`u^r`$ possible permutations,

```math
\mathbb E[F-1\mid\text{exposed columns}]
 \le \sum_{r\ge2}u^r(Au^{-8})^{r/2}=O(u^{-6}).\qquad (4)
```

This is uniform over the indicated column values.

**Charge by the first regular block.** For $`j=1`$ the suffix is exactly the complement of a candidate tuple in the whole-orbit step. Thus taking this fallback forces $`F\ge2`$. Use $`F\mathbf 1\{F\ge2\}\le2(F-1)`$. Formula (3) charges at most $`u^4 F`$ in normalized units, so this contribution is $`O(u^{-2})`$. For $`j\ge2`$ ignore the additional condition of failing whole-orbit recognition and charge at most $`u^{4j} F`$. By (4) and independence of earlier regularities the total is at most

```math
(1+O(u^{-6}))\sum_{j\ge2}u^{4j} p_u^{j-1}=\exp(-\Omega(u)).
```

Adding these estimates to the whole-orbit upper bound proves the claim. Random graphs here count cells. The compiler's accuracy will hold separately for every source table.

## Comparison and finite tests

[Babai, Erdős and Selkow, SIAM Journal on Computing 1980, Section 1](https://combinatorica.hu/~p_erdos/1980-35.pdf#page=2), [DOI](https://doi.org/10.1137/0209047), order vertices of almost all random simple graphs using adjacency codes relative to distinguished vertices. They also discuss [Babai and Kučera, FOCS 1979](https://doi.org/10.1109/SFCS.1979.8) on classification and average time. An almost-all or expected-time guarantee by itself does not supply a polynomial worst-case sampler or the required bound on the number of exceptional cells. The estimate here uses independent directed rows, stable order of ties and the expectation of the product of factorials in (4). No graph canonization theorem is used as a premise.

Run `python3 -B cell_checks.py`. [The tests](cell_checks.py) enumerate every input and all lifts from each key at sizes two and three, giving 10 and 104 whole-orbit cells. At size four with the tuple width reduced to one, the same test on all 65,536 matrices gives 2,795 whole-orbit cells and 1,388 cells with the first label fixed. At the actual width four, varying the suffix position of a single loop gives four different size-eight matrices, each with 10,080 preimages among the permutation indices. The full eight-element orbit splits into that cell and four singletons, one for each possible loop on an anchor. A second reduced test checks a failed first block and all 70 stable placements after the second block. With two fixed tag classes of size two, enumerating all suffix squares gives mean $F$ equal to $`5329/4096`$, also obtained from the collision probability for two independent binomial counts.
