# An exact construction using first powers at a join

This proves [the requested branching bound](https://github.com/amcnamara/research-complexity/blob/15030761e84f113d3be7feee1a8abc3260b38286/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-branch/branch.md#exact-compatible-squares-at-branching-joins) independently of its increasing powers. The main tradeoff is to allow a polynomial number of squares to depend on a path of **coordinate choices**, while keeping every rounding decision on that path inside the circuit. Enumerating paths of **rounded tables** instead could exceed the budget.

Use $`n\ge2`$ observed bits, $`m=2n-1`$ vertices, bonds of dimension at most $`r\ge1`$, and the positive-entry ratio bound $`2^B`$ of the question. Divide each nonzero internal table by its largest entry and do the same at every leaf separately for each bit. Use divisor one on a zero table or row. All positive normalized entries belong to $`[2^{-B},1]`$. At the end, the square roots of the removed factors are a constant and one function per bit. Multiply them into each amplitude at its root and its unary inputs. Smoothness and disjoint products give each input factor exactly once, even in a DAG. Below $P$ denotes the normalized output.

## A separator that keeps two indices

Start with the entire unrooted tree. In a connected piece of $t$ vertices keep the table of its contraction with its exterior edge indices fixed. Choose a separator vertex, remove it, and recurse in each component. There are at most three child pieces.

* With zero or one exterior edge, use a vertex centroid, so each child has size at most $`t/2`$. Walking toward a component larger than half finds such a vertex, since the walk cannot reverse.
* With two exterior edges, take the path between their endpoints inside the piece. Weight each path vertex by one plus the sizes of the branches off that path there. Use a weighted median vertex, allowing a path of one vertex. Every component along the path has size at most $`t/2`$. Each off-path component of the chosen vertex has only one exterior edge.

In both cases each child inherits at most one old exterior edge and gets the new edge to the separator. A child bigger than half has at most one exterior edge, so its next split halves its size. The height $D$ in vertices is at most $`2\lceil\log_2 m\rceil+1`$, and the outgoing table dimension is at most $`r^2`$. Separators with no observed descendants evaluate to constants. Where the separator is itself an observed leaf, include its bit as a separate input to this operation. It can then have at most one child.

For each exterior setting the exact coordinate $g$ is a sum over at most $`r^3`$ assignments on the edges from the separator to its children. A term is the separator entry times one coordinate from each child. Old exterior settings away from the separator are simply passed to the corresponding child. This is ordinary finite distributivity. It counts all hidden assignments with their multiplicities.

## A label and an exact scalar per coordinate

Let $`q=1+1/(4m)`$ and $`d_t=q^t-1`$, so $`0\lt d_t\le e^{1/4}-1\lt1`$. Evaluate the same sum using the children's rounded tables and call the result $s$. If $`s=0`$ set $`f=0`$. Otherwise for $`2^k\le s\lt2^{k+1}`$ round **down** to a multiple of $`2^k/(4m)`$ to obtain $f$. Thus $`f\le s\le qf`$. The whole table of $f$ values is one label, determined by the child labels and any local observed bit.

By induction $`f\le g\le q^t f`$. The child bounds multiply to at most $`q^{t-1}`$ and nonnegativity permits summing them. A nonzero $g$ contains at least one product of at most $m$ positive entries, and at most $`r^m`$ such products. Consequently all positive $f$ lie between $`2^{-mB-1}`$ and $`r^m`$. There are at most

```math
 H=O\big(m^2(1+B+\log_2 r)\big)
```

possibilities per coordinate, including zero, giving at most $`L=H^{r^2}`$ labels at any piece. There is no grid for mantissas of exact values.

Store an exact real deviation $z$ with $`g=f(1+d_t z)`$, setting $`z=0`$ if $`f=0`$. We will also store a list of real functions whose squared norm is $`1-z^2`$. Everything here is defined per exterior setting.

Fix a tuple of child labels and a local bit if present. For $`f\gt0`$ expand each factor in a term as $`f_j(1+d_{t_j}z_j)`$, with $j$ indexing child pieces and the relevant coordinates implicit. This gives

```math
 g=s+\sum_i v_i T_i,\qquad v_i\ge0,\qquad
 s+\sum_i v_i=s\prod_j(1+d_{t_j})=s q^{t-1}\le f(1+d_t).
```

There are at most $`7r^3`$ nonconstant choices before collecting like terms. Each $`T_i`$ is a product of selected child deviations with at most one factor from any child. Evaluating the formal expansion with all deviations set to one gives the middle identity, also for a zero child coordinate because its multiplier vanishes. Thus $z$ is a weighted mean of

* $1$ with weight $`(s-f)/(fd_t)`$,
* $`T_i`$ with weight $`v_i/(fd_t)`$,
* $0$ with all unused weight.

All weights are constants after fixing the tuple. [JoinResidual.weights](Residual.lean) checks the normalization algebra. For $`f=0`$ take just observation zero of weight one. In particular no division by an inactive coordinate occurs.

## Lists add at products

For a scalar $x$ write $`C_x`$ for a list of squared norm $`1-x^2`$. A list for zero is $`(1)`$, and one for one is $`(0)`$. The following formulas give the actual slots.

```math
 C_{xy}=(C_x,\ x C_y),\qquad
 C_z=\bigoplus_i\sqrt{w_i}\, (T_i-z,\ C_{T_i}),
 \qquad z=\sum_i w_i T_i,\quad \sum_i w_i=1 .
```

Here the second formula includes the two constant observations. The product uses $`(1-x^2)+x^2(1-y^2)=1-x^2y^2`$. At an average the squared norm is $`\sum_i w_i((T_i-z)^2+1-T_i^2)=1-z^2`$. These are [times_ok and blend_ok](Residual.lean), with zero padding for common slot types. In a product of three factors a slot is one child slot multiplied by the deviations of preceding selected children. Thus no slot multiplies two functions of the same child.

Let $`U_h`$ be a uniform upper bound on slots per coordinate and label up to height $h$, taking $`U_0=1`$. For one fixed tuple of input labels it suffices to take

```math
 U_h=(7r^3+2)(2+3U_{h-1}).
```

A separate list for every child label tuple at each successive join would invalidate this estimate. The next step shows why the same slot indices work simultaneously.

## Disjoint cases and one tree

For each label store its indicator, its masked deviations and its masked slots. At a separator, a case consists of the tuple above. Its indicator is a product of child indicators and the indicator of the selected local bit if present. Compute a monomial in a case by taking the masked factor in each used child and the label indicator in every unused child. Include the local indicator when needed. This extends every quantity to the full scope without multiplying a function by its own mask. Fold empty scopes into coefficients.

In each case compute $z$ as a weighted sum of these masked observations. The centered slot uses that case's $z$. The other slots use the prefix products just described, filled out by indicators. All weights, including square roots, belong on sum edges or unary tables. For each outgoing label sum the case values separately in the same slot, padding with zeros. Exactly one case is active on each input. Thus every other contribution is zero even before squaring. [JoinResidual.overlay](Residual.lean) formalizes this last use of disjointness. No disjointness between hidden assignments is required.

Use a fixed binary bracketing of the at most three nonempty input scopes at each separator. With just one input use smooth sums and with none evaluate constants. These choices depend only on the partition of the vertices into pieces. They give one full binary tree of the observed bits after suppressing unary steps. Every multiplication follows a split of this tree, including the products with indicators. There is no circuit test that reads a real value and decides how to round it. All transitions were fixed for the finitely many cases when choosing the circuit.

The root has one coordinate. For its active label take the following slots, with $`d=d_m`$.

```math
 \sqrt{f(1-d)},\qquad
 \sqrt{fd/2}\,(1+z),\qquad
 \sqrt{fd/2}\,C_z .
```

Implement constants using the root indicator, and add across root labels slot by slot. Their squared norm is $`f(1+dz)=P`$ by [recover_ok](Residual.lean), including when $`f=0`$. Restore the unary factors and constant from the first step.

## Edge count with separate self-products

Put $`U=U_D`$. At each of the $m$ separators there are at most $`2L^3`$ cases and $`r^2`$ coordinates. Per case and coordinate, at most $`7r^3+2`$ observations are needed, each with at most $`3U+1`$ inherited slots and one centered slot. Each masked product uses only constantly many edges. Reuse the case mean in the centered slots and share child gates within the DAG. The sums across cases cost one edge per incoming contribution. Even counting gates as well as edges, an upper bound for the amplitude DAG and its designated outputs is

```math
 S=O\big(m L^3 r^5 (U+1)\big),\qquad
 U\le (45r^3)^D .
```

Use one product cache per amplitude. For a pair of gates of the same scope, use a unary table for two input tables, pair matching children for two products, distribute across both sums for two sums and across the sum for a mixed pair. Recursion terminates because each call descends in at least one argument. Equal scopes have the same split when both gates are products. With fan-ins $`a_i,a_j`$, the pair creates at most $`(1+a_i)(1+a_j)`$ edges. Summing over ordered pairs gives $`O(S^2)`$. This materializes each self-product without a product gate with overlapping inputs.

The final sum has at most $`U+2`$ incoming edges. Even charging separate copies and separate caches costs $`O((U+2)(S^2+1))`$. Since $`D=O(\log n)`$, we have $`\ln U=O((1+\ln r)\ln n)`$ and $`\ln L=O(r^2\ln(nr(1+B)))`$. Thus the total is at most

```math
 [nr(1+B)]^{O(r^2)}
```

with absolute constants. The exponent accounts for both the shape of the input tree and explicit squaring. The only structural dependence on $B$ came from counting dyadic scales. No algorithm for comparing arbitrary input reals, cost of encoding the coefficients, or efficient evaluation beyond this representation bound is assumed.
