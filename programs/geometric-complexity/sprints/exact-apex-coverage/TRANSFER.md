# Two tests of the value of exact coverage

**Proposed deductions for independent review.** These are launch hypotheses. The parity result used below is a separate input. The second deduction does not require it.

## Objects

Write $`p(x)=((x_i)_i,(x_ix_j)_{i\lt j})`$ for the singles and distinct unordered pairs on $k$ bits, $`d=k(k+1)/2`$, $`e=(1,0)`$, $`c_x=(0,p(x))`$, $`H_x=e-c_x`$. Put $`C=\mathrm{conv}\{c_x\}`$ and $`K=\mathrm{conv}(C\cup\{e\})`$. At price $`(a,y)`$ an open apex wall has

```math
 a=p(x)^\top y\gt p(z)^\top y\qquad(z\ne x).
```

Use a finite acyclic graph on the raw prices and zero with binary addition and maximum. Count each physical gate once and allow unrestricted fan-out and repeated inputs. A wire computes the maximum support of its slope polytope. The inputs have singleton polytopes, sums take Minkowski sums and maxima take the convex hull of the union. For each wall exclude equality hyperplanes from pairs of distinct vertices of any one wire unless the hyperplane contains that wall. Call the other wall prices generic. Coverage means some physical maximum exposes a nonpoint face at each such price, including when the maximum has no downstream user. Write $`L(k)`$ for the minimum size with coverage.

## A. Losing the output requirement

Let $`S(n)`$ denote minimum gate count under the same rules on the singles and pairs of $n$ bits, with the extra requirement of a designated output equal modulo two to the optimum on all signed integer prices. Use as a hypothesis the [parity summand implication](../parity-of-optimization/runs/parity-dec31/tickets/po-check/review.md). A valid output polytope is the correlation hull plus twice a lattice polytope.

**Proposed inequality.** $`L(k)\le S(k+1)`$.

Call the extra bit $z$. Give each product $`zx_i`$ price $-1$ and everything else zero. The surviving correlation words have $`z=0`$ with arbitrary payload, or $`z=1`$ with empty payload. Perturb only the price of $z$ by direction $a$ and the payload prices by direction $y$. Projecting the exposed correlation face to those coordinates gives exactly $K$.

Take the right directional derivative at the fixed price, simultaneously for all directions. Exposed faces of a sum add, so the derivative of the output is the support of $`K+2J`$, with $J$ the same projection of the exposed additional face. At each strict maximum keep the winning wire. At a tie keep the maximum of the two derivatives. Additions remain additions. Inputs become the stated coordinates or zero. Every choice to discard a branch is independent of the direction. This gives a single graph using at most the original gates.

On each open apex wall the output face contains a translate of the required segment. Singleton inputs and additions of singleton faces cannot account for the first nonpoint face. Some maximum supplies one. There is no need to reconstruct either the original output or the rest of its fan from a coverage graph.

Consequently a superpolynomial lower bound on $L$ would exclude polynomial parity circuits. The additional implication from P = NP to such circuits uses the compiler premise in the [original transfer](../parity-of-optimization/TRANSFER.md). This note does not prove that input.

## B. Finding the useful break among the other ones

Suppose a deterministic polynomial-time generator on $`1^k`$ supplies coverage graphs of size $s$ polynomial in $k$. For fixed $y$ restrict all wires to the real line in $a$. Count the distinct heights where at least one scalar wire function changes slope. Call $y$ regular if every vertex difference at any wire orthogonal to $`(p(x)^\top y,y)`$ is parallel to $`H_x`$ for each $x$, and all base word scores are distinct.

**Proposed implication.** If the count on every regular rational line is bounded by a polynomial in $k$, then P = NP. A polynomial bound on the first coordinate of every wire vertex suffices.

Given integer $y$, set $`B=2^{2s+10}`$ and $`y'_i=y_i+B^{-i}`$, indexing from one. Every vertex coordinate is an integer between zero and $`2^s`$ by induction. Substituting $`a=p(x)^\top y'`$ in a vertex equality gives an integer linear form in $`y'`$ of coefficient magnitude at most $`2^{s+1}`$. Identical zero means precisely a parallel difference. For any other form, the fractional perturbation has magnitude less than one, and its first nonzero term dominates the tail. The same holds for differences of base scores. This selects a unique maximizing word, preserves all strict integer score comparisons and gives a regular line with a polynomial bit description.

Build the affine pieces of each wire on this line in topological order, retaining the original slope vector for each piece. Merge the two child lists, splitting each joint interval at most once for a maximum and coalescing adjacent identical pieces. Coincident lines of distinct slopes in the full space would have equal height coordinate and equal value on $`y'`$, excluded by the perturbation. All candidate coefficients are integral slope coordinates or dot products with $`y'`$. Intersection heights have polynomial bit length. Work is polynomial in the input length, graph size and total number of recorded breaks. A single wire has at most the range of its integer height slopes in breaks, by convexity.

At the true apex height, coverage and regularity give an exposed segment parallel to $`H_x`$. Its endpoints have different height coordinates. The slope difference between the two adjacent pieces is therefore a positive multiple of $`H_x`$. At every recorded break divide the difference by its first coordinate and test if the result has form $`(1,-p(x))`$. Keep every valid decoded word. The list includes a true optimizer. Maximize the original objective over this list. For CLIQUE, reward each selected vertex by one and penalize each selected nonedge by $`k+1`$. The optimum is the maximum clique size.

## Failure test for B

An output-free graph can carry unrelated bends. With a positive input $c$ on the line, iterate $`t\mapsto\min(2t,2c-2t)`$ on $`[0,c]`$ starting at $`t=a`$. The signed description has linear size in the iteration count $j$ and $`2^j-1`$ interior breaks. Represent a difference by two unsigned wires. Sums add componentwise, negation swaps the pair and a maximum of $`u-v`$ and $`r-s`$ uses $`\max(u+s,r+v)-(v+s)`$. Minimum follows by negation. At least one component must bend at each break. This augmentation leaves coverage intact. A general search algorithm must filter, bypass or remove such work with a proved cost. The example provides no lower bound on a minimum graph.
