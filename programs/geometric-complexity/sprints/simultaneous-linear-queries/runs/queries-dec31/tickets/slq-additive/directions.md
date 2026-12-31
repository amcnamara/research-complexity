# A sufficient test allowing arbitrary changes of dictionary

**TENSOR · equivalent dimension test for both open lower targets.** We can remove the size restriction on each piece entirely. What needs control is how many independent directions its values can span. This gives an alternative to bounding the surviving dimension of a prescribed split.

Keep the low-digit cube of [the layer test](digits.md) with $`B=\Theta(\log u)`$ complete bit layers. Write $`a(x)_i=\sum_b 2^b x_{bi}`$ for $`x\in\{0,1\}^{B\times u}`$. Let $`W_x\subseteq\mathbb R^{u\times u}`$ be **any** family of subspaces. The motivating choice is the span of the paid list at $`a(x)`$. In this note the letters $`W_x`$ denote spaces of measurement matrices.

For any integer $`1\le R\le u`$ define $`\mathcal C_R(W)`$ as the linear span of the functions

```math
             f(x)=\sum_{b,i} x_{bi} M_{bi},\qquad
             f(x)\in W_x\quad\text{for every }x,\qquad
             \frac1B\sum_b\dim\mathrm{span}_i\{M_{bi}\}\le R.
```

The rank condition applies to each generator, with no requirement on how many labels it uses or which other functions reuse them. Define the output subspace

```math
           Z_R(W)=\{z\in\mathbb R^u:\ (x\mapsto a(x)z^\top)\in\mathcal C_R(W)\}.
```

Then

```math
          u\dim Z_R(W) \ \le\ (1+2R)\,\mathbb E_x\dim W_x. \qquad (14)
```

**Proof.** Take a finite basis of generators for $`\mathcal C_R(W)`$ and order them as in [the joint dimension argument for (12)](overlap.md). Each generator is a single vector value, equivalently the image of $1$ under a map with scalar domain. Its contraction rank in each layer is precisely the span dimension in the definition. At each query the evaluated vectors span at most $`\dim W_x`$ dimensions in total. For each $b$ the span of the coefficients of the generators at that layer contains every $`2^b e_i z^\top`$ with $`z\in Z_R(W)`$, by evaluating the representations on singleton bits. This gives at least $`u\dim Z_R(W)`$ dimensions. The fixed-layer calculation of (12), followed by averaging over $b$, proves (14). No assumption of a dictionary or a distinct label for a generator was used.

## Where a bound on the original model must enter

For any integer scale $`R=R(u)`$ in this range the following are equivalent, with absolute constants for all sufficiently large $u$.

1. $`T(u)=\Omega(u^2/R)`$ in the [unrestricted model](../../../../SPRINT.md).
2. For every exact cubic system of worst cost $s$, one can enlarge its selected spans on the low-digit cube to spaces $`W_x`$ of **mean** dimension $`O(s)`$ such that $`\dim Z_R(W)=\Omega(u)`$.

The second implies the first by (14). Conversely partition the $u$ input positions into blocks of length at most $R$. Add to each selected span all matrices $`a(x)|_I z^\top`$ where $I$ is one of these blocks, coordinates outside it are set to zero and $z$ varies. This adds at most $`u\lceil u/R\rceil=O(u^2/R)`$ dimensions per query. Each block term for fixed $z$ is digit-linear of layer ranks at most $R$. The sum realizes the whole output space. Under the first hypothesis the added dimensions are $`O(s)`$.

These are auxiliary spaces in a lower-bound argument. No physical dictionary realizing the enlargement is assumed, and it gives no query upper bound. The equivalence permits work with changing spaces of modest **average dimension** instead of any specified re-encoding. The unresolved implication is to obtain that dimension estimate using the cubic dictionary structure without assuming the lower bound itself. The two proposed thresholds correspond to $`R=\lceil\log_2 u\rceil`$ and $`R=\lceil\sqrt u\rceil`$. This formulation also shows why adding all the block spaces for free while ignoring their dimension would beg the question.

## The actual shortest spans can fail for every smaller rank

Here is an adverse control even if one optimizes every list before testing $`\mathcal C_R`$. Start with the credited construction at cost $`s_0`$ and reduced grouping from [the carry test](splitting.md). Make its matrices invertible by one shared offset as in the shortest-list construction there. Store dedicated bases of $`E_a=\{az^\top:z\in\mathbb R^u\}`$ at these directions, identifying proportional queries.

* Include the $u$ coordinate directions.
* Connect the low-bit coordinates by pairs $`e_i+e_1`$ for $`i\ne1`$.
* For every higher bit $`b\lt B`$ of every coordinate $i$, include $`2^b e_i+e_j`$ with one fixed choice $`j\ne i`$ for each $i$.

There are $`O(u B)`$ directions and $`O(u^2 B)`$ new readings, so the whole dictionary still fits below $`u^3`$ eventually. For these queries and all singleton bits every shortest list has span exactly $`E_a`$ by dimension. Every other query still costs at most $`s_0+1`$.

Take any digit-linear function in these shortest spans. Each coefficient must have the form $`M_{bi}=2^b e_i z_{bi}^\top`$. Each pair query above forces the two corresponding $`z_{bi}`$ values to agree by comparing its two nonzero rows. The pairs connect all bit positions. Hence the function must be $`x\mapsto a(x)z^\top`$ for one fixed $z$. Every nonzero such function has rank $u$ in **every** layer. Thus $`Z_R(W)=0`$ for every $`R\lt u`$ if no enlargement is made. This uses only a tabulable exceptional set. It cannot preclude the change allowed in condition 2.

## Why this test is weaker than a sparse split

For both that dictionary and [the color and mask dictionary](colors.md), one can instead include the regular table lists on the entire cube. In the first case include the shared offset. In the second case include the color and group corrections even on the exceptional axes. Each selected span now contains the original unmasked slot contributions. For a fixed output test vector, the evaluated contribution of each original slot is digit-linear, and lies in the fixed span of the $g$ slice functionals of that slot by [CONSTRUCT's equation (6) and storage rule](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md). Thus its rank in every layer is at most $`g=O(\log u/\log\log u)`$. Those contributions sum to the desired function, and the enlargement costs at most $`O(s_0)`$ dimensions. This estimate is relative to the credited access budget. A substantially smaller optimal cost would require a new comparison.

In particular (14) can use the shared corrections in the color example even when the number of labels needed for an individual term exceeds the limit in (13). It still has to handle arbitrary initial dictionaries and all queries of the cube under a cost bound. This is a separate remaining task from counting the raw dimension of the decoder defects.
