# Simultaneous polynomial tests on real amplitudes, including zeros

SQUARE · [Boolean receiving test](../../../../SPRINT.md#two-independent-receiving-tests) · transfer · 1 January 2027 · candidate

**Theorem.** Let $z$ be a compatible real solution of cost $S$ on $n$ bits, padded to $m$ outputs with $`m\ge 2D+2`$, $`D\ge1`$. Fix any finite list of polynomial tests of its entries, each monomial using at most $D$ distinct words. Keep $`f(x)=\|z(x)\|^2`$ fixed. A test is active if nonzero somewhere on the product of all the real spheres of those lengths in dimension $m$, with zero words fixed to zero. Then arbitrarily close to $z$ there is **one real solution** on its tree, with the same $m$ outputs, on which **every active test is nonzero**. Total cost including explicit squares is at most $`O(m^{19}(n+S+1)^2)`$. The list length, degrees, number of cuts and desired closeness are free in this edge model.

The target is exact. Closeness concerns the choice of amplitudes. The [complex construction](probes.md) instead starts from the monotone source and a support indicator. Here a first real solution is required, with no support indicator. These are different quantifiers. Neither construction converts an arbitrary monotone source to real squares at polynomial cost.

For example use as tests every square minor through order $D$ in **every** joint flattening, even after pins. A minor is active exactly when its support has a perfect matching. Necessity follows by expansion. For sufficiency each matching entry belongs to a different word. At that word concentrate all length in the selected channel. For each remaining word of this submatrix choose an unused channel, which exists since $`m\gt D`$. Repeated exterior labels with different output coordinates pose no problem. The resulting submatrix is a weighted permutation. Thus even simultaneous low-order minors need not reveal any extra vanishing beyond the support itself. This is consistent with larger rank constraints at tree edges.

## The real family and its cost

Alternate nine constant special orthogonal matrices of size $m$ with eight layers of independent plane rotations. In each layer reserve the first two coordinates and use $D$ disjoint coordinate planes in the remaining $`m-2`$, fixing unused coordinates. In each plane use as phase a product over bits of freely specified unit complex numbers, one choice per bit value. This is an ordinary **real** rotation by the sum of the angles. Compare the expansion of repeated data rotations in [Schuld, Sweke and Meyer, Section II](https://arxiv.org/pdf/2008.08605#page=2). Here the input is a finite table and the purpose is simultaneous nonvanishing with exact lengths.

Diagonalize each rotation in the same complex basis on its plane. The two eigenvalues are the phase and its inverse. Absorb all fixed basis changes into the constant matrices. Expanding one final coordinate along the eight diagonal indices and the initial coordinate gives at most $`m^9`$ terms. Each is one original amplitude times a single unary product times a scalar. Scale the unary tables of a copy of the original amplitude and carry real and imaginary parts at constant overhead per gate. Real parts suffice at the end. This gives $`O(m^9(n+S+1))`$ edges per amplitude on the original tree by the [edge conventions](probes.md#model). Charge the compatible self-products separately at quadratic cost, then sum. No phase has to be approximated.

We will use the same family over complex parameters to prove a statement about actual real parameter choices. To justify the passage use the following rational parameters.

* Use $`(1+it)/(1-it)`$ for a unary phase. This gives real rotation matrices for real $t$. Over complex parameters the phase can be any nonzero value except $-1$.
* Use $`2m`$ reflections per constant matrix, with independent normals $u$ and formula $`I-2uu^\top/(u^\top u)`$. Multiply them before charging the constant matrix. This covers every special orthogonal matrix even over the complex bilinear form. Indeed for a unit column $v$ and target unit basis vector $e$, reflect in $`v-e`$ if its square is nonzero. Otherwise $`v+e`$ has square four and reflection in it sends $v$ to $`-e`$. Reflect in $e$ next. Work on the orthogonal complement and continue. The total number has even parity by determinant and can be padded by identical pairs. This is the elementary reflection proof behind [Cartan–Dieudonné](https://www.ias.edu/sites/default/files/Exercises2_0.pdf#page=2), with a loose count.

There is a real parameter point for identity throughout, using repeated pairs with nonzero normals and zero phase parameters. If each active test is nonzero somewhere on the complex family, the product of all its active pullback numerators is a nonzero polynomial. It cannot vanish throughout any real open ball, by univariate uniqueness one variable at a time. Work arbitrarily close to the identity point, where denominators stay nonzero. Continuity gives the theorem. Only the next step uses complex limits.

## Reaching sparse changes over the complex numbers

We show that enough changes at at most $D$ words are in the ordinary complex closure of this family. First change the frame by a constant real special orthogonal matrix so $`a=z_1+i z_2`$ never vanishes on the positive support. A unit first row avoiding finitely many hyperplanes suffices. Undo the frame at the end, absorbing both changes into the endpoint matrices.

Use the bilinear coordinates $`a,b=z_1-i z_2,c`$, with $c$ the last $`m-2`$ entries. The shear $`U_s`$ of [the complex proof](probes.md#two-changes-of-coordinates) fixes $a$, replaces $c$ by $`c+a s`$ and adjusts $b$ to preserve $`ab+c\cdot c`$. The opposite $`V_t`$ exchanges the roles of the two scalar axes. Both are special orthogonal, being triangular with unit diagonal in the appropriate order. To realize a prescribed new vector at one positive word with $`b'\ne0`$, choose $s$ to make

```math
 (c+a s)\cdot(c+a s)=f-a b'.
```

This is possible using one complex square root. Now the second coordinate equals $`b'`$. Set $`t=(c'-c-a s)/b'`$. The new transverse coordinate is correct and the norm forces the first coordinate. These targets form a dense set on every positive real sphere. The [sparse change lemma](probes.md#a-sparse-change-suffices-for-a-single-test) therefore supplies a nonzero test value obtained by these two shears supported on the same at most $D$ words. Zero words stay zero.

It remains to justify implementing a whole list of sparse shear parameters with **four** rotation layers per shear, independent of $D$.

### Splitting the displacements

Let the distinct changed words be $`x_1,\ldots,x_k`$, $`k\le D`$. First suppose the $k$ desired displacement vectors $`s_i\in\mathbb C^{m-2}`$ have invertible joint Gram matrix $G$ under the bilinear dot product. This condition is dense since the determinant is a polynomial nonzero at the first $k$ coordinate vectors. Their span is nondegenerate and its orthogonal complement has dimension at least $k$. Choose $k$ vectors $`d_i`$ in that complement with Gram $`-G`$. Indeed nondegenerate symmetric forms over the complex numbers admit an orthonormal basis by successive selection and rescaling of nonisotropic vectors. Copy the first span isometrically into the complement and multiply by $i$.

Then $`u_i=(s_i+d_i)/2`$ and $`v_i=(s_i-d_i)/2`$ are two lists, each linearly independent and pairwise orthogonal **including self-pairings**. Projection along the complement proves independence. They sum termwise to the prescribed displacements. Degenerate lists are handled by limits, since the shears depend polynomially on the displacements. This also handles zero displacements on some of the chosen words.

### Localizing a null list

For the first list there is a complex orthogonal transformation of the transverse space taking the first $k$ standard null eigenvectors of the rotation planes to $`u_i`$. To see this, choose duals $`w_j`$ with $`u_i\cdot w_j=\delta_{ij}`$ and replace each by

```math
 w_j-\tfrac12\sum_i (w_i\cdot w_j)u_i .
```

The adjusted duals pair to zero with one another. The resulting nondegenerate paired space is isometric to the corresponding standard planes, and the remaining complements have orthonormal bases of the same size. Extend the transformation by identity on the first two directions. If it has determinant minus one, also reflect one of those directions. That reflection commutes with the rotation layer and disappears under conjugation.

Thus by conjugating a **single** rotation layer by a constant special orthogonal matrix, obtain $`R(x)`$ fixing both scalar axes and acting by

```math
 R(x)u_i=\lambda^{\mathrm{dist}(x,x_i)}u_i,\qquad 0\lt\lambda\lt1 ,
```

where the exponent counts differing bits. Use phase one on each match and $`\lambda`$ on each mismatch, choosing the eigenvector orientation accordingly. The inverse layer uses reciprocal phases. In complex parameters all these choices are allowed. Direct substitution gives

```math
 R(x)\,U_{\sum_i u_i}\,R(x)^{-1}
    =U_{\sum_i \lambda^{\mathrm{dist}(x,x_i)}u_i}.
```

Only two variable rotation layers are used. Although the inverse can diverge, the conjugate displayed on the right has a finite limit as $`\lambda\downarrow0`$. It is the desired shear at the selected words for the first list and identity elsewhere. Use two more layers for the second list and use $`U_s U_t=U_{s+t}`$ to add displacements. The identical construction realizes the opposite shear in four layers. Merge adjacent constant matrices. Limits can be taken successively because the closure contains each localized shear product and is closed. A test nonzero at a limit point is nonzero somewhere before taking the limit. This proves the required nonzero pullbacks and hence the theorem.

## Scope and checks

One could still use relations whose monomials read more than the allowed number of different words, or strict inequalities unavailable near the chosen solution. This result does not remove the need for enough output coordinates. Nor does it ensure that the new vector retains a particular other obstruction, such as [failure of exterior extension](controllers.md). Requiring simultaneous claims on one vector needs a further proof in that case.

[Lean](Rotations.lean) checks the addition of shear parameters, cancellation for opposite Gram copies and orthogonal conjugation of the shear coordinates. Axiom reports use only `propext` and `Quot.sound`. [Replay](rotations.py) uses rational rotations, eight outputs and six bits with a zero at the all-zero word and unit length elsewhere. It verifies all 64 lengths exactly. Reduction modulo 1000000007 certifies nonzero rational minors in the **first output** on all 31 unordered nontrivial cuts, with 1,953, 21,616 and 64,960 active minors of orders one, two and three. This is one example. The closure, frame construction, descent, matching criterion for joint matrices and cost bounds use the hand argument. Independent review and priority remain open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
python3 -B "$ticket/rotations.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Rotations.lean")
node graph/github_math.cjs "$ticket/rotations.md"
```
