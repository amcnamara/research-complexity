# How many outputs does a signed permutation construction actually use?

TIMING · `cr-build` · simulation · 26 December 2026 · candidate mechanism lower bound

On the product of $N$ overlapping $q$-way sums, allow arbitrary local assignments of real Pauli matrices (signed bit translations) to the choices. Require a norm identity only at the **final** vector. Start at a coordinate vector and retain just the occupied outputs. For $`N,q\ge 2`$ their number $M$ obeys

```math
\log_2 M\ge \tfrac12\min\{N+2,q-2\}.
\qquad (1)
```

For $`q=N`$ an explicit real construction meets this within two bits. Even supplying exponentially many unused coordinates for free cannot improve (1). A variant below handles arbitrary binary trees with affine combination of labels and quadratic signs. The proof uses no limit on amplitude circuit size, order or tree, but it **does** use the rule for forming the coefficient vectors. The [two-square redesign](lift.md#an-exact-change-of-lists) avoids that rule.

## Test and compiler

Set the auxiliary $y$ flags in [the block family](lift.md#an-exact-change-of-lists) to zero. Write

```math
P(x)=\prod_{i=1}^N\sum_{j=1}^q x_{ij},\qquad x_{ij}\in\{0,1\}.
```

The source can even use two running values inside each block, the constant one and the accumulated sum. On appending a bit multiply the old sum by the constant on the new bit, and add the old constant times that bit. Both products use the same split. Reset between blocks by multiplying the block outputs. The source costs $`O(Nq)`$ edges. A path chooses one mark per block.

For a freely chosen integer $k$ use real matrices on coordinates indexed by $`z\in\mathbb F_2^k`$. Write

```math
P(a,b)e_z=(-1)^{b\cdot z}e_{z+a}.
```

Choose any $`a_{ij},b_{ij}`$ and signs $`\epsilon_{ij}\in\{1,-1\}`$. In any block order, here numbered from first to last, apply

```math
F(x)=\left(\sum_j x_{Nj}\epsilon_{Nj}P(a_{Nj},b_{Nj})\right)
\cdots\left(\sum_j x_{1j}\epsilon_{1j}P(a_{1j},b_{1j})\right)e_0.
```

Changing the starting coordinate just changes local signs and shifts the outputs. Demand $`\lVert F(x)\rVert^2=P(x)`$ pointwise. No prefix correctness or norm preservation off the actual input set is assumed. The choices of labels need not be linear, or even low-degree, in an encoding of the letter $j$.

The outputs are grouped by the total shift $`\sum_i a_{ij_i}`$ of paths $`(j_i)_i`$. Every occupied coordinate is nonzero on some singleton path input with all other coordinates zero. Its scalar function is therefore independent of the others, so even rotating and deleting zero entries still needs $M$ outputs. This charges at least $M$ incidences in an explicit sum of squares, regardless of sharing. The result targets this whole vector. A new norm-preserving choice of functions on the Boolean cube need not retain its span.

## The difference test

We use a general lemma for $n$ remaining blocks. Assign arbitrary features $`v_{ij}\in\mathbb F_2^{r_i}`$ to the choices. Let the vector coefficient of a path monomial $`\prod_i x_{ij_i}`$ be

```math
\left(\prod_i\epsilon_{ij_i}\right)(-1)^{Q(v)}
u_{H(v)},\qquad v=(v_{1j_1},\ldots,v_{nj_n}),
\qquad (2)
```

where $H$ is a linear label of $h$ bits, $Q$ has degree at most two over the binary field, and $`u_\ell`$ are arbitrary real vectors. Constant offsets may be absorbed into the indexing. If the norm identity holds, every occupied $`u_\ell`$ is unit by singleton testing. Two different letters at a site cannot share the same feature. Activating just those two and one letter everywhere else would give squared norm zero or four instead of two.

**Lemma.** Suppose $`n\ge1`$ and $`q\gt r_i+2`$ at every site. Then $`h\ge n+2`$.

For each site use the finite difference set $`D_i=\{v_{ij}+v_{ij'}:j,j'\in[q]\}`$. Fix $`d\in\prod_i D_i`$ and choose one realizing pair at each site. If $`d\ne0`$, compare the coefficient of the union of those marks in the Boolean multilinear reduction of the norm equality. The target has no such monomial. The ordered pairs producing it are exactly the independent swaps at sites with distinct letters. At equal sites both paths must take the unique mark. This comparison uses only pointwise equality since Boolean monomials are a basis.

Suppose $`H(d)=0`$. Each ordered pair in that coefficient uses the **same label within the pair**, even if the label changes from pair to pair. Its unsigned inner product is therefore one. The product of the local signs is fixed. Let $B$ be the polar form of $Q$, and $`d^{(i)}`$ the vector supported at site $i$ with value $`d_i`$. Swapping at site $i$ changes the parity $`Q(v)+Q(v+d)`$ by

```math
g_i(d)=B(d,d^{(i)}).
```

If all swaps preserve the parity, the real coefficient cannot vanish. Thus $`H(d)=0`$ and all $`g_i(d)=0`$ force $`d=0`$. Conversely zero satisfies them. Also $`\sum_i g_i(d)=B(d,d)=0`$. Over the binary field the polynomial

```math
\prod_{\ell=1}^{h}(1+H_\ell(d))
\prod_{i=1}^{n-1}(1+g_i(d))
\qquad (3)
```

represents the zero indicator on the product of the difference sets. Its degree is at most $`h+2(n-1)`$.

**Why arbitrary local encodings still cost degree.** At site $i$ no polynomial $p$ of degree at most two on its $`r_i`$ feature bits represents the zero indicator on $`D_i`$. Otherwise the $`q\times q`$ matrix

```math
\big[p(v_{ij}+v_{ij'})\big]_{j,j'}
```

is identity over the binary field. But writing $`p(u+w)=p(u)+p(w)+p(0)+B_p(u,w)`$ gives two rank-one terms and a term of rank at most $`r_i`$. This contradicts the size assumption. In the finite function space on $`D_i`$, extend a basis of the restricted degree-at-most-two functions by the indicator and then to a full basis. The dual functional selecting that indicator kills every degree-at-most-two restriction and takes value one on the indicator.

The tensor product of these functionals takes value one on the global zero indicator. It kills every monomial of total degree below $`3n`$, since the degree at some site is at most two. Applying it to (3) gives $`h+2(n-1)\ge3n`$, proving the lemma.

## Removing unused coordinates

Choose a maximal linearly independent family of shift differences, using **at most one difference per block**. Write $s$ for its size and $V$ for its span. Vary just the two chosen letters in each selected block, holding the others fixed. Their subset sums give $`2^s`$ distinct occupied outputs, so $`s\le\log_2 M`$. By maximality all differences from unselected blocks lie in $V$.

Fix the selected blocks to singletons. In each remaining block center the shifts at one reference letter per site, writing $`a_{ij}=c_i+\alpha_{ij}`$ with $`\alpha_{ij}\in V`$. The output label is now an offset plus $`\sum_i\alpha_{ij_i}`$, needing $`h=s`$ bits. The original phase modulo the local signs is

```math
\sum_{i\lt h} b_{h,j_h}\cdot a_{i,j_i}.
```

Here the first subscript is the site and the second its chosen letter. Terms involving a fixed site or a fixed shift offset reduce to constants and local signs. The rest is bilinear on the features $`(\alpha_{ij},b_{ij}|_V)\in V\oplus V^*`$. We only need $`r_i=2s`$, regardless of $k$.

If $`s=N`$, (1) holds immediately. If $`q\le2s+2`$ it also holds. Otherwise the lemma on $`n=N-s`$ remaining sites gives $`s\ge N-s+2`$. This proves (1).

With an arbitrary fixed real starting vector and any fixed linear readout, the Pauli product is still a scalar sign times one Pauli with label $`(\sum_i a_i,\sum_i b_i)`$. Use the lemma directly with $`h=r_i=2k`$. One obtains $`2k\ge\min(N+2,q-2)`$ for the **ambient** register. This last conclusion alone gives no lower bound on the number of readout coordinates.

### Binary regrouping

More generally take (2) with distinct coordinate outputs $`u_\ell=e_\ell`$ and $`H(v)=\sum_i H_i v_i`$. Suppose each $`H_i`$ loses at most $`\lambda`$ dimensions on the linear span of the feature differences at site $i$. Run the same maximal selection on the **output** differences. On unselected sites the centered feature spans have dimension at most $`s+\lambda`$ by rank-nullity. After restricting and recentering, the phase still has degree at most two. The lemma proves

```math
\log_2 M\ge\min\{q-2-\lambda,(N+2)/2\}.
\qquad (4)
```

This covers any binary tree where leaf choices have arbitrary features, a pair of child labels produces one affine parent label with a quadratic sign, and contributions at identical labels are added. Flattening the tree gives exactly (2), with $`H_i`$ the linear map along the leaf-to-root path. For example, if both child maps at each merge are individually injective then $`\lambda=0`$. With compression the nullity must be charged, even for a sparse register. Arbitrary nonlinear intermediate relabeling can raise the phase degree or destroy label linearity.

## Upper bound and edge charge

Here is a direct real construction for any $q$. Use $`r=\lceil(q-1)/2\rceil`$ two-level complex tensor factors just to define the real matrices. With the usual matrices

```math
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Y=\begin{pmatrix}0&-\mathrm i\\\mathrm i&0\end{pmatrix},\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
```

take identity and the first $`q-1`$ operators of the form $`\mathrm i Z^{\otimes(j-1)}\otimes A\otimes I^{\otimes(r-j)}`$ for $`A=X,Y`$, in site order. Nonidentity operators are skew-Hermitian unitaries and anticommute in pairs, by the first site where one has $X$ or $Y$ against a different nonidentity matrix. Split real and imaginary parts with one extra bit. Realification preserves products and takes adjoint to transpose. Each resulting real matrix is a signed bit translation. In fact the preceding $Z$ factors give parity signs, $`\mathrm i X`$ flips the site and extra bit with sign from the extra bit, and $`\mathrm i Y`$ flips the site with sign minus on site input zero. This is an ordinary real squared norm throughout. Consequently every real linear combination with coefficients $`x_j`$ multiplies squared norms by $`\sum_j x_j^2`$. This is the required count on bits.

Thus $`k=r+1`$ suffices for every $N$. For $`q=N`$ this uses at most four times the minimum number of occupied coordinates permitted by (1). For $`D=2^k`$, pad the $q$ flags to each block on a common tree with $`O(q^2)`$ edges per block. Apply the signed matrices by updating $D$ outputs with $q$ products per output per block. Prefix gates are shared. The joint circuit uses $`O(N(q^2+Dq))`$ edges, and the explicit squares and sum use $`O(D N^2(q^2+Dq)^2+D)`$ even with separate compilation. The common tree joins the blocks along the multiplication order. At $`q=N`$ the lower bound is already exponential in $N$ from the output count alone. A different representation of exactly this test uses one count root per block and a single product amplitude.

## Where the proof stops

* The [earlier interval test and linear-label obstruction](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/information-dec20b/j20-coins-monotone.md#a-more-restrictive-path-compression-fails-at-fixed-width) motivate the swap argument. The present test uses independent blocks, arbitrary per-letter encodings, actual occupied outputs and a degree lower bound on product **difference sets**. It does not transfer the earlier fixed-width chain conclusion to nonlinear labels.
* [Lenzhen, Morier-Genoud and Ovsienko, v2, Sections 1 and 3](https://arxiv.org/pdf/1007.2337v2) relate Clifford actions and twisted binary group algebras to real composition. [Morier-Genoud and Ovsienko, Theorem 1 and Appendix A](https://arxiv.org/pdf/1203.0474v1#page=3) give admissible triples and signs linear in the second argument. A sign nonlinear in a **local** letter is allowed here. A sign nonlinear in an accumulated label need not be. The upper bound uses the standard Clifford construction. The lower bound only assumes the final identity. Priority is open.
* A general compatible list need not act by permutations, need not assign one path coefficient per choice tuple and need not be additive on singleton pairs. The [rectangular argument](defect.md) treats different restrictions. Neither obstruction is a general negative answer to Question 1.

## Checks

[Lean](Labels.lean) proves the rank bound from the expanded pair kernel and the tensor test from local annihilating weights and term degrees. The two trust-zero axiom reports list `propext`, `Classical.choice` and `Quot.sound`. Coefficient comparison, construction of the weights, maximal selection, and the circuit transfers are by hand.

[Python](labels.py) compares direct Boolean vector norms with the swap test on 18,852 small Pauli lists, including repeated labels, with 290 valid lists. The analogous comparison on 512 binary three-site phase and shift rules gives 111 valid cases. It also checks 969 skew pairs in the real construction up to 18 choices and 7,951 local dual spans. For two through four choices it directly evaluates the upper construction at equal block and choice counts. These are finite controls.

```sh
python3 -B "$T/labels.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Labels.lean")
node graph/github_math.cjs "$T/labels.md"
```
