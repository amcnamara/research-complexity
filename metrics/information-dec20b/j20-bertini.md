# Three product terms versus one complex amplitude

Coordinator research record, 20 December 2026. Candidate answer to the three starred entries of [Glasser, Sweke, Pancotti, Eisert and Cirac, NeurIPS 2019, Proposition 3, Table 3 and the paragraph immediately below it](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=6). [Extended version, pp. 7–8](https://arxiv.org/pdf/1907.03741#page=7). Hand proof for independent checking. Current open status, priority and significance require separate review. The three entries follow from a single separation.

## A matrix threshold

For a nonnegative matrix $M$ write $b(M)$ for the least ordinary complex rank of a matrix $C$ with $`|C_{ij}|^2=M_{ij}`$. Phases are completely free. In [Goucha and Gouveia's terminology](https://arxiv.org/abs/1909.02417), this is the phaseless rank of the entrywise square root. At nonnegative rank at most two we have $b(M)\le2$. For $`M=uv^T+st^T`$ with nonnegative factors use $`\sqrt{u_i v_j}+\mathrm i\sqrt{s_i t_j}`$.

**Claim.** At nonnegative rank three there is no bound. For $m\ge2$ take the positive rational Hankel matrix

```math
 M^{(m)}_{ij}=1+2^{-(i+j)}+3^{-(i+j)},\qquad 0\le i,j\le m .
```

Its nonnegative and ordinary ranks are three by the displayed sum and the Vandermonde minor on the first three indices. The numbers $`b(M^{(m)})`$ tend to infinity.

### Compactness removes the finite cutoffs

Suppose instead there is a uniform bound $r$. The minima are nondecreasing by restriction. In the countable product of entry circles of radii $`\sqrt{M_{ij}}`$, impose that every minor of order $r+1$ vanishes. Any finite set of these closed conditions is satisfiable on a large enough leading square. Compactness gives one infinite matrix satisfying them all. Taking a maximal independent list of columns gives

```math
 C_{ij}=\sum_{\ell=1}^r a_{i\ell}b_{\ell j}
```

after padding with zeros. Indeed, a finite list of independent infinite columns is witnessed on finitely many rows, by finite-dimensional linear algebra. There is no positivity assumption on the amplitude factors.

### A surface of parameters

Write $`x_i=(2^{-i},3^{-i})`$. These points are Zariski dense in the complex affine plane. A polynomial vanishing on them yields a finite linear combination of sequences $`(2^{-s}3^{-t})^i`$ identically zero. Unique factorization gives distinct bases, so the Vandermonde matrix forces every coefficient to vanish. This applies also to the column parameters $`y_j=x_j`$.

Take the complex Zariski closure of the real points

```math
 (x_i,\mathrm{Re} a_i,\mathrm{Im} a_i)\in\mathbb A^{2+2r}.
```

At least one irreducible component $X$ projects dominantly onto the $x$-plane. Otherwise finitely many proper closed subsets would cover the plane. The original points on $X$ away from the other components are dense in $X$, since their locus is the intersection of the original dense set with an open subset of the closure. Thus $X$ is preserved by complex conjugation. Use the reduced variety. This construction imposes no regularity on the phases as functions of the row index.

Let $u,v$ be the two real-coordinate lists, now treated as algebraic coordinates over $\mathbb C$. For each actual column $j$, define

```math
 F_j(u,v)=\sum_\ell (u_\ell+\mathrm i v_\ell)b_{\ell j},\qquad
 F_j^*(u,v)=\sum_\ell (u_\ell-\mathrm i v_\ell)\overline{b_{\ell j}} .
```

The star conjugates coefficients. On the original points the two values are conjugate, hence the following polynomial identity holds on $X$ by density, separately for every $j$.

```math
 F_j F_j^*=1+2^{-j}x_1+3^{-j}x_2.
```

### An irreducible inverse image is impossible

Restrict to the nonempty open subset $U$ of the smooth locus of $X$ on which the projection $\pi$ to $`(x_1,x_2)`$ has differential of rank two. To see nonemptiness, the two coordinates are algebraically independent by dominance. They extend to a transcendence basis and their differentials are independent in the function field since the characteristic is zero. A nonzero minor stays nonzero on a dense open. The rank condition is conjugation invariant. Each nonempty fiber on $U$ has dimension $\dim X-2$ by the smooth Jacobian criterion. The map $`\phi=[1:x_1:x_2]`$ from $U$ to the projective plane is dominant and has the same fibers on the affine chart.

Apply [Poonen and Slavov, Theorem 1.5 and Example 1.6](https://arxiv.org/pdf/2001.08672#page=2) over $\mathbb C$ to $\phi$. The exceptional lines with nonirreducible inverse image form a constructible set of dimension at most one in the dual plane. The image contains a nonempty open subset of the affine plane by dominance and constructibility, so a general line also has nonempty inverse image. The actual lines $`1+2^{-j}x_1+3^{-j}x_2=0`$ are Zariski dense in the dual plane by the column calculation. Choose one of them with nonempty irreducible inverse image $Z$ in $U$.

The line is real, so conjugation preserves $Z$. The identity expresses $Z$ as the union of the zero sets of $`F_j`$ and $`F_j^*`$ on $U$. Irreducibility forces one factor to vanish throughout $Z$. Conjugation forces the other to vanish there too, even if $Z$ has no real points. At any point of $Z$ the differential of the product is then zero. The differential of the right side is nonzero because $d\pi$ is surjective and the line has nonzero normal. This contradiction proves the matrix claim.

The same argument applies to two arbitrary Zariski dense sequences in the positive real plane with entries $`1+x_i\cdot y_j`$. For the explicit sequence, one-dimensional indexing does not imply containment in a one-dimensional algebraic set.

## Binary probability laws and the conjecture

On $2m$ bits use the normalized weights

```math
 P_m(w)=\frac{1+2^{-|w|}+3^{-|w|}}
 {2^{2m}+(3/2)^{2m}+(4/3)^{2m}},
```

where $`|w|`$ counts ones. Each summand before normalization factors site by site. This is a mixture of three independent-bit laws, so an open nonnegative tensor train of bond three suffices. Explicitly, place the three local weights on a diagonal and sum the three paths using boundary vectors. The positive scalar normalizer is absorbed in one boundary. Real and complex locally purified ranks are at most three as well, by Table 3's known inequalities or by retaining the path in local flags and taking square roots of path probabilities.

A complex Born representation is the squared modulus of one complex amplitude tensor train. Across the middle cut its amplitude matrix has ordinary rank at most its bond dimension. Select one word of each weight on each side and rescale by the square root of the normalizer. The squared entry moduli are exactly $`M^{(m)}`$. Therefore complex Born rank diverges. Permuting the sites cannot change this exact example. The three bounded ranks can be made individually constant on one infinite subsequence by the pigeonhole principle. This gives the three starred separations with the same family. The nonnegative tensor train rank itself equals three by the middle minor.

## The approximation question needs a different family

The exact example above approaches uniform in TV since the last two summands have vanishing normalized masses. It alone gives no fixed-error separation. A direct repetition argument for the complex Born lower bound would require care. Fixing *both* sides of a block preserves the amplitude rank, whereas summing out the future can leave a mixture of squared amplitudes. Thus the usual multiplication of conditional affinity bounds does not follow from the exact middle-cut obstruction.

The argument gives no growth rate, exponential resource lower bound, efficient method to compute the ranks, or claim about unrestricted simulation using a different model. The [finite controls](j20-bertini.py) check algebra and normalization. They cannot rule out all phases or establish the geometric step.
