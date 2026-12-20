# Checking the three exact complex Born separations

CHECK `j20-check-bertini`, starting revision `72f3efdbed`. I confirm the [coordinator argument](j20-bertini.md) at `3f8957f58` for all three starred comparisons. Before reading it I knew the statement of Proposition 3 and Table 3, surrounding remarks and earlier local phase tests. I recorded risks from arbitrary complex phases, incompatible individual cuts, growing site dimensions and the meaning of a constant column. After reading the pin I tested a different route through the exceptional fibers and a restriction argument for the two purification ranks.

## Exact question

[Glasser et al., NeurIPS 2019, Proposition 3 and Table 3](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=6) specify increasing numbers $N$ of binary sites, a constant column rank and a row rank tending to infinity. The three conjectured entries have complex Born rank as row and nonnegative tensor train rank, real purification rank or complex purification rank as column. The [extended version, v2, equations (4)–(6) and definitions on pp. 3–4](https://arxiv.org/pdf/1907.03741v2#page=3) uses an open train, the squared modulus of a single amplitude for Born, and a sum over local hidden indices for purification. The minimum purification bond allows a choice of local hidden dimension.

The [local exact cut result](j20-mix-exact-cuts.md) at `a3b5a518d` alone would leave a consistency gap between different decompositions. The coordinator uses one common product mixture, which supplies the whole nonnegative train. The key new implication to check is why no bounded complex bond realizes the very same normalized probabilities.

## Matrix check with free phases

Let $`x_i=(2^{-i},3^{-i})`$, $`M_{ij}=1+x_i\cdot x_j`$ for nonnegative indices. The leading three-by-three minor is $`1/324`$, the square of a Vandermonde determinant, and three nonnegative products suffice. At nonnegative rank two, one can take the square roots of the two products separately with relative phase $`\mathrm i`$ to get an amplitude of rank at most two.

Suppose along arbitrarily large leading squares that some complex matrices of ranks at most $r$ have squared moduli $`M_{ij}`$. Diagonal subsequence extraction on the compact entry circles gives one infinite matrix. Every minor of order $`r+1`$ vanishes by continuity. Choose a maximal nonsingular minor of order $`s\le r`$. Its rows determine coefficients of each column in its $s$ selected columns, and bordering by each other row proves the fit there too. Write the factorization as $`a_i b_j`$ with row vectors $`a_i`$ and column vectors $`b_j`$. No phase, symmetry or regularity condition has entered.

Any infinite subsequence of the $`x_i`$ is Zariski dense in the complex plane of dimension two. In a nonzero polynomial evaluation, distinct monomials have distinct positive exponential bases by unique factorization. Dividing by the largest base raised to $i$ gives a nonzero limit. The same applies to the line parameters $`[1:2^{-j}:3^{-j}]`$ in the dual projective plane.

Take the lifted points $`(x_i,\mathrm{Re}\,a_i,\mathrm{Im}\,a_i)`$. By Noetherianity choose a minimal closed set containing infinitely many of them. It is irreducible, since in any union of two closed subsets one would contain infinitely many. Its lifted points are dense in it. They are real, so their complex closure $X$ is preserved by conjugation. The subsequence test gives dominance onto the coordinate plane. This also checks the pin's component choice directly. In the full closure, the part of each component disjoint from all the others is open and dense in that component, and the original lifts are dense there. A pair of conjugate components interchanged with each other cannot support those dense real points away from the intersections.

Write $`x=(x_1,x_2)`$ for the plane coordinates, $u,v$ for the other two lists. On the reduced $X$, for every actual column,

```math
F_j=(u+\mathrm i v)b_j,\qquad F_j^*=(u-\mathrm i v)\overline{b_j},\qquad F_j F_j^*=1+2^{-j}x_1+3^{-j}x_2 .
```

This holds by polynomial equality on the dense lifts. The involution conjugates coefficients. It does not assert conjugate values at a general complex point.

## Two checks of the geometric implication

**Equal fibers on an open set.** In the pin, dominance makes the plane coordinates algebraically independent. Their differentials are independent at the generic point by separability in characteristic zero, giving a nonempty smooth open where the projection has rank two. The full such open is stable under conjugation. Every nonempty fiber there has dimension $`\dim X-2`$ by the Jacobian criterion. This open remains geometrically irreducible over $`\mathbb C`$. The map to $`\mathbb P^2`$ in the chart $`[1:x_1:x_2]`$ is a dominant morphism. Thus [Poonen and Slavov, v3, Theorem 1.5 and Example 1.6](https://arxiv.org/pdf/2001.08672v3#page=2) bound the bad locus by dimension one. No projectivity of the source is required. A dense constructible image contains an open set, so one can also require a nonempty slice. Transversality rules out a product with both factors zero on that slice.

**Independent check on the entire closure.** Use [Theorem 1.8 of the same paper](https://arxiv.org/pdf/2001.08672v3#page=2) on $X$ without removing singular or large-fiber points. The extra exceptional lines contain the image of one of finitely many divisorial components of the excess fiber dimension locus. For each such component fix an image point. All lines containing the image lie in its pencil, a proper closed set in the dual plane. The remaining bad lines lie in the closure of a constructible set of dimension at most one by dominance. Thus a proper closed set suffices to discard all these exceptions.

In the function field extend $`x_1,x_2`$ to a transcendence basis and differentiate with respect to $`x_1`$. The finite algebraic extension is separable. For each successive generator with minimal polynomial $f$ and root $a$, the forced derivative $`-(Df)(a)/f'(a)`$, with $D$ acting on coefficients, kills the defining relation and gives the extension. Clear denominators of the derivatives of the finitely many ring generators, then invert the denominator and its coefficient conjugate. The resulting nonempty stable principal open has coordinate ring $A$ preserved by $D$ by the quotient rule.

Its projection contains a nonempty plane open by [Chevalley's theorem, Stacks 00FE](https://stacks.math.columbia.edu/tag/00FE). Only finitely many distinct affine lines can lie entirely in the complement, since each must divide a fixed nonzero vanishing polynomial there. Choose an actual column avoiding these lines and the proper closed exceptional set above. The inverse line in $X$ is irreducible and meets the principal open. The intersection is irreducible, nonempty and stable under conjugation because the line is real.

Let $P$ be the vanishing prime of that intersection in $A$. Its stability gives $`F_j\in P`$ if and only if $`F_j^*\in P`$. The product belongs to $P$, hence both belong. Leibniz then forces

```math
2^{-j}=D(F_j F_j^*)\in P ,
```

impossible for a nonzero constant. This works without a real point and without assuming the scheme cut out by the product is reduced. As an adverse control, a map $`t\mapsto(t^2,0)`$ loses dominance. The analogous line pulls back to two conjugate points where the factors $`1\pm\mathrm i\,2^{-j/2}t`$ vanish separately. Stability of the union alone would be insufficient.

## Binary dimensions and literal constancy

Use the coordinator weights for $`N=2m`$ and write $`B=\{1,1/2,1/3\}`$, $`Z_N=\sum_{b\in B}(1+b)^N`$. The exact law is

```math
P_N(w)=\sum_{b\in B}\frac{(1+b)^N}{Z_N}\prod_{i=1}^N\frac{b^{w_i}}{1+b}.
```

A single three-valued path index preserved by diagonal tensors realizes this law. The middle cut contains the leading square through index $m$, divided by $`Z_N`$, by selecting one word per weight on each side. Hence the nonnegative train rank is exactly three for $`m\ge2`$. Squaring an amplitude entrywise permits arbitrary phase at each word, yet the amplitude flattening has rank at most its bond. Multiplying the selected amplitude submatrix by $`\sqrt{Z_N}`$ would give precisely the matrix ruled out above at any fixed bond for all sufficiently large $m$. Site permutations preserve the law.

For either purification field take square roots of the three branch weights and local probabilities, with a single hidden flag at the first site equal to the branch and fixed flags elsewhere. Distinct branches then contribute without cross terms. Padding the flags gives local hidden dimension three everywhere. The real and complex minimum bonds are each at most three.

In fact **both minimum purification bonds stabilize**. Pin the final two visible symbols of a representation of $`P_{N+2}`$ to zero. Contract those sites into the terminal tensor at site $N$ while retaining their two hidden indices as part of its local flag. For each visible symbol, the resulting terminal vectors indexed by flags matter only through their Gram sum on the incoming bond. A real or complex square root compresses this sum to at most the bond dimension in vectors. Pad the local flags as needed. Scaling one tensor by $`\sqrt{Z_{N+2}/Z_N}`$ now gives $`P_N`$ with unchanged bond bound. Thus each minimum is nondecreasing and bounded in integers, giving constancy on a common tail. This independently removes any concern over the pin's simultaneous subsequence choice.

## Verification and limits

[Lean](j20-check-bertini.lean) verifies the vanishing implication without axioms and the derivation contradiction using `propext`, `Classical.choice` and `Quot.sound` at trust zero. The geometry, field extension, compactness and rank transfers remain hand arguments. [Python](j20-check-bertini.py) checks 4,092 binary words, 36 internal minors and 128 points on reducible control slices exactly. The parent replay also passed. These computations do not search phases.

One exact family suffices for all three starred entries. This establishes no rate of divergence, approximation guarantee or priority. In particular the two nonuniform branch masses vanish, so the uniform law approaches this family in TV.
