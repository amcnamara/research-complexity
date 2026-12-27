# Which parity summaries can hide an exponential cost?

**Result.** At linear projection order, a polynomial graph on an affine easy domain with polynomial Fourier sparsity at every vertex gives a polynomial graph on the **full** domain. This holds for arbitrary binary covers, column sets, reuse, helper bits and choices of violated clause. It allows every vertex to choose its own parities. A polynomial graph using a sublinear number of parity bits per vertex also gives a subexponential full graph even if the dependence on those bits is unrestricted and the whole graph uses many more than $N$ different parity tests.

Here and below the excluded target is polynomial versus $`2^{\Omega(N)}`$. An unrestricted rectangle can have a row indicator with exponentially many nonzero coefficients. The theorem quantifies a cost required of such graphs. It does not charge the coefficients themselves as graph nodes.

## Parameters

Use the [binary address model](masks.md). Let $E$ be a nonempty affine subspace of the binary cube projecting onto every pattern through order $`4\le K\le N`$. If addresses have multiplicities, first select one row per address word. A translation lets us take $E$ linear by swapping the two table entries in the translated positions for every column. This preserves graph size and all row Fourier support sizes.

Use any field $`\mathbb F`$ of characteristic different from two. The characters of $E$ are $`\chi_a(y)=(-1)^{a(y)}`$, indexed additively by the binary linear forms $a$ on $E$. They are a basis of the functions on $E$ with values in $`\mathbb F`$. Indeed distinct characters have zero inner product by translation, and $`|E|`$ is invertible. The Fourier support of a function is the set of characters with nonzero coefficients in this basis.

Suppose a graph on $E$ has $s$ physical nodes, including sinks. Let $D$ contain zero and the union of all the Fourier supports of its row indicators. Write $`M=|D|`$, $`h=\lfloor K/4\rfloor`$. There is a set $J$ with

```math
 |J|\le \left\lceil\frac N{h+1}(1+4\ln M)\right\rceil ,
 \qquad D_*+1\le (s+1)2^{|J|}. \qquad (6)
```

In particular, if some comparison domain $H$ requires $`2^{cN}`$ nodes for fixed $`c\gt0`$, then $`\log(2M)=\Omega(K)`$ whenever $`\log s=o(N)`$. At linear $K$ and subexponential $s$, **some single vertex** therefore has exponential Fourier sparsity over the chosen field. These statements need no property of $H$ beyond the size lower bound.

A row predicate determined by $r$ linear forms has at most $`2^r`$ frequencies by Fourier expansion on their joint image. An adaptive tree of parity tests of depth $r$ has at most $`4^r`$ frequencies by summing over accepting paths. Thus even polynomially many distinct **adaptive** summaries of logarithmic depth per vertex suffice for (6) with polynomial full cost when they are combined by a linear sum, as with disjoint pieces. An arbitrary union of many overlapping pieces need not retain this sparsity.

## A single mask for all vertices

A representative of $a$ is a set of coordinates whose parity on $E$ equals $a$. A representative of size at most $2h$ is unique if it exists. The symmetric difference of two would otherwise be a nonempty parity of at most $K$ positions vanishing on $E$.

Among sums of four members of $D$, with repetitions and zeros allowed, mark the representatives of sizes from $h+1$ to $2h$. There are at most $`M^4`$. A set $J$ of the asserted size meeting them all exists by sampling with replacement. Each draw misses a particular marked set with probability at most $`\exp(-(h+1)/N)`$. The union bound gives failure probability at most $`\exp(-1)`$.

Call a form short if it has a representative of size at most $h$ disjoint from $J$. Whenever a sum of four members of $D$ has a representative of size at most $2h$ disjoint from $J$, it is short and that representative is the unique short one. This is the only use of the mask in the algebra.

Fix an arbitrary full row $x$. Define a linear functional $`L_x`$ on functions on $E$ by sending each character of a short form to its sign on $x$ using its short representative. Send every other character to zero. Write $`\sigma(a)=L_x(\chi_a)`$. We do not assume a global multiplicative evaluation outside $E$.

## Local multiplication and the cover

For a function $f$ supported in frequency set $D$, call it visible at $x$ if $`L_x(\chi_d f)\ne0`$ for some $`d\in D`$. The following implication lets an invisible child stay invisible under the multipliers needed at a cover.

```math
 \left(\forall d\in D,\ L_x(\chi_d f)=0\right)
 \quad\Longrightarrow\quad
 \left(\forall b\in D+D+D,\ L_x(\chi_b f)=0\right). \qquad (7)
```

To prove this, fix such a $b$. If $a+b$ is never short for $`a\in D`$, the result is immediate by expansion. Otherwise take $`d\in D`$ with $d+b$ short. For any $`a\in D`$, the forms $a+b$ and $a+d$ are short simultaneously. Indeed adding the short representative of $b+d$ to either short representative gives one of size at most $2h$ outside $J$ for the other. Both are sums of at most four dictionary members. The mask and uniqueness now give

```math
 \sigma(a+b)=\sigma(b+d)\sigma(a+d)
```

including when both variable factors vanish. Multiply by the coefficient of $`\chi_a`$ in $f$ and sum over $a$. This proves (7).

At each vertex use its original column set and the new row set of points where its row indicator is visible. The root indicator one is visible by testing zero. For a column in an internal node write $f$ for its row indicator and $g,l$ for its two child indicators, taking zero for any child whose column set misses this column. The cover implies the pointwise identity on $E$

```math
 f=fg+fl-fgl .
```

If neither child is visible, each term on the right vanishes after applying $`L_x(\chi_d\,\cdot)`$ for every $`d\in D`$. For $fg$ expand the multiplier $`\chi_d f`$ into characters indexed by $D+D$. For $fgl$ expand $`\chi_d fl`$ into characters indexed by $D+D+D$. Apply (7) to $g$, and likewise to $l$ for $fl$. Thus the parent is invisible. This proves the new cover for **each** column without making the new row sets depend on it. No count of incoming paths occurs.

## Terminals and the return to all tables

For $`i\notin J`$, let $`e_i`$ be its coordinate form. For $`a,d\in D`$ we have

```math
 \sigma(a+d+e_i)=(-1)^{x_i}\sigma(a+d)
```

whenever $`e_i\in D+D`$. Indeed toggling position $i$ adds at most one to a short representative's size, and both sides then use sums of at most four dictionary members. Hence either both vanish or the signs differ exactly as displayed.

If a sink is visible, its row set in $E$ is nonempty. If that set fixes position $i$ to $u$, its indicator $f$ satisfies $`\chi_{e_i}f=(-1)^u f`$. Thus $`e_i\in D+D`$ by translation of the nonempty Fourier support. Applying $`L_x`$ after multiplying by a witnessing $`\chi_d`$ gives $`x_i=u`$ for every such position outside $J$, since the two signs are distinct. Positions taking both values on the old rows require no test.

Consequently at every sink and every queried position outside $J$, $`x_i`$ belongs to the old projection. At positions in $J$ use tables constant across the two addresses. This suffices for every literal to be false at the original label, by the rectangle property. To handle arbitrary tables, split by the actual address bits on $J$ and repeat the chosen cells there. Use the [same graph copy and joining argument](masks.md#returning-to-the-full-product) for each branch. This gives (6) without a density loss or a choice of shifts. The proof treats all helpers like the other coordinates.

## A broader sufficient condition

One can replace the row indicators by functions $`f_v`$ with Fourier support in $D$. Require $`f_{\mathrm{root}}=1`$ and require each sink function to vanish off its valid rows. For each internal column in the parent it suffices to have an identity

```math
 f_v=p\, f_u+q\,f_w
```

on $E$ with multiplier spectra in $D+D$, using zero for unavailable children. The multipliers may depend on the column. The same proof applies by (7), using the nonzero set of the function for the sink projection. For ordinary indicators the displayed binary cover identity supplies precisely these multipliers. This variant isolates the algebraic hypothesis separately from implementability of arbitrary graph rectangles.

**Attribution and scope.** Local compatibility of monomial identifications under multiplication is a standard proof technique. Compare [Buss, Grigoriev, Impagliazzo and Pitassi, definition before Theorem 6](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/lineargaps/journalfinal.pdf#page=13). For Fourier support and translations on finite abelian groups see [Fawzi, Saunderson and Parrilo](https://arxiv.org/pdf/1503.01207). Here the intermediate objects are ordinary functions on the actual easy rows. The random mask enforces the short-representative rule on one dictionary, and visibility transfers the labelled graph to all rows. No polynomial calculus degree bound, sum of squares completeness, or Walsh graph premise enters (6). Priority remains open.
