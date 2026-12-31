# How much of a dictionary must a change of basis use?

**SPAN · a sufficient step for a lower bound.** Consider a new basis obtained by factoring the inverse Gram matrix of a list. It can use real coefficients chosen after seeing the whole query. The supports can change from list to list. If the total number of coefficients needed on average is $`o(u^2/\log u)`$, even allowing a small fixed quotient, the list cannot recover a positive fraction of the outputs on average. The charge can be smaller still if the supports come from a short description of a subspace spread over many outputs.

This gives a test for **dense** changes inside repeated spans as well as for sparse changes between arbitrary entries of the original dictionary. It does not prove that such a factor exists cheaply under either hypothetical saving. The [masked example](obstruction.md) obstructs the sparse version.

## A bound allowing infinitely many coefficient choices

Use the uniform grid, $`D=u^2`$, and fix any matrix subspace $B$ containing the equal-row space. We can add the latter at a cost of at most $u$ dimensions. Work in the orthogonal quotient $`B^\perp`$. For each query allow an arbitrary subspace $`V_a\subseteq B^\perp`$, projector $`P_a`$, and let

```math
               d_a=\dim\{z:az^\top\in B+V_a\}.
```

Choose in advance a finite library of matrix subspaces $U$ with costs $`c_U\ge0`$ such that $`\sum_U e^{-c_U}\le1`$. With any Frobenius orthonormal basis $`X_1,\ldots,X_w`$ of $U$ put

```math
 \lambda(U)=\max\left(1,\left\|\sum_{i=1}^w X_i^\top X_i\right\|_{\rm op}\right),\space
 \qquad b(U)=\lambda(U)+c_U/\log u .                              \qquad (12)
```

The sum is invariant under orthogonal changes of basis. For nonzero spaces $`1\le\lambda(U)\le w`$. The library is in matrix coordinates **after** any projection used to define its pieces.

Use any finite collection of unit matrices $`v_i\in V_a\cap U_i`$ with library labels $`U_i`$ and nonnegative weights $`w_i`$. This entire choice may depend arbitrarily on $a$. Write $`v_i v_i^*`$ for the projector on this line in the matrix space. With $`F_a=\sum_i w_i v_i v_i^*`$ and an absolute constant $C$,

```math
 \boxed{\displaystyle\space
 \mathbb E d_a\le\frac{\dim B}{u}+O(\sqrt u)\space
       +3\mathbb E\|P_a-F_a\|_F^2\space
       +\frac{C\log u}{u}\mathbb E\sum_i w_i b(U_i) .}            \qquad (13)
```

For unit weights and vectors spanning $`V_a`$ the squared error is at most their ordered overlap. Indeed it is that overlap plus $`\dim V_a`$ minus the number of vectors. For a Parseval frame the error is zero, even if its unweighted directions have large overlap. Thus (13) can use exact changes for which listing and separately pricing all their possible coefficients would invalidate a label count.

### Proof of the probability estimate

Let $x$ be the centered query with each coordinate divided by its standard deviation. Its coordinates are independent symmetric, bounded by $`\sqrt3`$ and have variance one. With probability at least $`1-u^{-2}`$ the following holds simultaneously for every library label and every unit Frobenius vector $`X\in U`$,

```math
                 \|X^\top x\|^2\le C(\lambda(U)\log u+c_U).        \qquad (14)
```

Here is a proof including the additive dependence on $`c_U`$. For one nonzero $U$ define $`f(y)=\sup_{X\in U,\|X\|_F=1}\|X^\top y\|`$. It is convex and one-Lipschitz. It is the operator norm of the matrix with columns $`X_i^\top y`$. If $g$ is a standard Gaussian vector, the two matrix variance sums for that Gaussian series are $`\sum X_i^\top X_i`$ and $`I_w`$. Thus $`\mathbb E f(g)\le C\sqrt{\lambda(U)\log u}`$, for example by [Tropp, Theorem 1.5](https://arxiv.org/pdf/1004.4389v7#page=5), since $`w\le u^2`$.

For completeness, take the symmetric dilation $`Z=\sum_j g_j A_j`$ with that rectangular array and its transpose off the diagonal. For integer $`p\ge1`$, Gaussian integration by parts gives

```math
 \mathbb E\,\mathrm{tr}(Z^{2p})\space
 =\sum_j\sum_{l=0}^{2p-2}\space
       \mathbb E\,\mathrm{tr}(A_j Z^l A_j Z^{2p-2-l})\space
 \le (2p-1)\lambda(U)\,\mathbb E\,\mathrm{tr}(Z^{2p-2}).
```

In an eigenbasis of $Z$, bound each product of powers of two absolute eigenvalues by the weighted arithmetic mean of their powers $`2p-2`$. The coefficients are squared entries of the symmetric $`A_j`$, so the two endpoint sums agree. For $`p=1`$ the bound is immediate. Iterate with $`p=\lceil\log(u+w)\rceil`$ and use $`f(g)^{2p}\le\mathrm{tr}(Z^{2p})`$.

To center the tail, take an independent copy $`g'`$. Jensen bounds the exponential moment of $`f(g)-\mathbb E f(g)`$ by that of $`f(g)-f(g')`$. Along $`g'\cos\theta+g\sin\theta`$ for $`0\le\theta\le\pi/2`$ the derivative vector is standard Gaussian independent of the point. Apply Jensen to the average of the directional derivative of $f$ on the arc. Its gradient has norm at most one, so the centered exponential moment at $t$ is bounded by $`\exp(\pi^2t^2/8)`$. One can first smooth $f$ by a small independent Gaussian convolution, preserving the Lipschitz bound, then pass to the limit by the uniform error bound.

For $`t\ge0`$ the exponential moment of $`t f(x)`$ is at most that for $`t f(cg)`$, where $`c=\sqrt3/\mathbb E|g_1|`$. Indeed condition on coordinate magnitudes, use independent uniform signs, and increase the magnitudes to $`\sqrt3`$ by convexity of the averaged exponential in each coordinate. Then use Jensen with independent Gaussian magnitudes of the indicated mean. Optimizing the exponential bound gives a tail of probability at most $`e^{-z}`$ at $`C(\sqrt{\lambda(U)\log u}+\sqrt z)`$. Use $`z=c_U+2\log u`$ and sum to prove (14). The second concentration step is important. A direct union bound in the matrix series tail would multiply the label cost by $`\lambda(U)`$.

### From captured energy to dimensions

Let $`Yz=xz^\top/\sqrt u`$ and $`A=YY^*`$. Then $`\|A\|\le3`$, $`\mathbb E A=I_D/u`$, and $`Y^*Y=(\|x\|^2/u)I_u`$. On the $`d_a`$ recovered directions the range lies in $`B+V_a`$ because $B$ contains the centering term. Thus

```math
      d_a\|x\|^2/u\le\mathrm{tr}(A P_B)+\mathrm{tr}(A P_a),
```

where $`P_B`$ projects onto $B$. The expected difference between the left side and $`d_a`$ is at most $`O(\sqrt u)`$ in absolute value by the variance of $`\|x\|^2`$. Since $`P_aF_a=F_a P_a=F_a`$,

```math
 \mathrm{tr}(A P_a)\le 2\mathrm{tr}(A F_a)+3\|P_a-F_a\|_F^2.
```

Expand the square and use $`\mathrm{tr}(A F_a^2)\ge0`$. On (14) the term $`\mathrm{tr}(A F_a)`$ is at most $`(C\log u/u)\sum_i w_i b(U_i)`$. Off that event use only $`\mathrm{tr}(A P_a)\le3u`$. This proves (13). No further balancing is needed for the orthogonal quotient. An arbitrary ill-conditioned linear map need not preserve (12) or (14) for the transformed demand. The separate [obstruction](obstruction.md) works for such maps as well.

## Exact and approximate changes of the readings

Take a fixed dictionary of at most $`u^3`$ columns in the flattened matrix space. Project off $B$, retain any independent basis from a query list and call its column matrix $A$. Take $`V_a=\mathrm{range}(A)`$ and $`G=A^\top A`$. For every rectangular factor $R$ with

```math
                         R R^\top=G^{-1},                          \qquad (15)
```

the columns of $`A R`$ form a Parseval frame. Use their squared lengths as weights on their unit directions, dropping zeros. Their frame operator $`A R R^\top A^\top`$ is the orthogonal projector on the whole span. Total weight is the list rank, and every individual weight is at most one. If the factor is square this is an orthonormal basis.

Give each nonempty support $I$ of projected readings a library label at cost $`|I|\log(2u^3)`$, taking its span. The cost condition follows by summing the geometric series over lengths, even for ordered choices. Then $`b(U_I)=O(|I|)`$. In particular if $`\dim B=o(u^2)`$ and $`\mathbb E d_a=\Omega(u)`$, every such factor satisfies

```math
 \mathbb E\sum_j\|(A R)_{:j}\|^2\,|\mathrm{supp}(R_{:j})|\space
           =\Omega(u^2/\log u).                                    \qquad (16)
```

The expected number of nonzero entries obeys the same lower bound. The argument holds even for query-specific input bases chosen from outside the original list. It also works for approximate factors whose induced frame operators have mean squared error $`o(u)`$, keeping the weighted form of (16). Nothing is assumed about the size or conditioning of their entries.

For example, if the inverse Gram has a chordal completion with maximum clique size $k$, a sparse Cholesky factor uses at most $k$ entries per column in a perfect elimination order. This is the zero-fill rule in [Vandenberghe and Andersen, Theorem 9.1](https://people.compute.dtu.dk/mskan/publications/chordalsdp.pdf#page=103). Directly, each pivot adds entries only among its later neighbors, already a clique. Thus a hypothetical list of size $`o(u^{3/2})`$ cannot admit such factors with $`k=O(\sqrt u/\log u)`$ for positive mean coverage. At $`o(u^2/\log u)`$ even a bounded mean support per column, averaged with the frame weights, is impossible. No chordality premise follows from having short lists.

### Variant counts and an actual finite dictionary change

If a square factor of (15) uses at most $k$ entries per column, the real coefficients may still vary across the entire grid. There is a finite way to replace these new directions. On the unit sphere of each projected support span take a $`u^{-3}`$-net of size at most $`(1+2u^3)^{|I|}`$, by the disjoint ball bound for a maximal separated set. Each point has a fixed representative combination of the original readings. Choose the closest point for each normalized column, using its actual support. The new columns stay within the projected list span. For rank $`m\le D`$, the Frobenius perturbation of the orthonormal basis is at most $`\sqrt m/u^3\le u^{-2}`$. Hence they remain independent and the Gram error in Frobenius norm is at most $`2u^{-2}+u^{-4}`$. In particular the ordered overlap is $`O(u^{-4})`$. Exact span, and thus exact simultaneous recovery modulo $B$, is preserved.

Width is $`u^{O(k)}`$, polynomial for bounded $k$. Only $m$ distinct new readings are needed on each query. For variable supports use all these nets with the actual support lengths. Assign the labels costs $`|I|\log(2u^3(1+2u^3))`$, whose exponential weights sum to at most one. If $`p_i`$ are activation probabilities and $`s=\sum_i p_i`$, the log-sum inequality gives

```math
 \sum_i p_i\log(2e/p_i)\le s\log(2e/s)+\sum_i p_i c_i\space
     \le O(1)+O(\log u)\,\mathbb E\sum_j |\mathrm{supp}(R_{:j})| .
```

Thus a small total support budget really would give a low-entropy, small-overlap redesign at the original joint access cost. This implication is for a lower proof. The enlarged library is not a new upper scheme at the original cap.

## Dense changes inside whole address blocks

On the **unmasked** [nonlinear table](addresses.md) we may use the same calculation with centered $x$ and $B$ equal to the equal-row space. To avoid a distortion of the column blocks, project off the row mean separately within each output column, which is exactly the orthogonal quotient by $B$. Each signal block contains one signal per column block. In any union of $q$ such signal blocks the span is a direct sum across disjoint column blocks, each summand of dimension at most $q$. The centering preserves this property. Consequently $`\lambda\le q`$ for $`q\ge1`$. Indeed the sum of the output Gram matrices in (12) is block diagonal and each diagonal block has trace at most $q$.

The number of signal blocks is at most cubic before or after the duplications in (9). Give each group of $q$ blocks cost $`q\log(2u^3)`$. Equation (13) now charges $`O(q)`$ per unit of frame weight, independent of $h$. One may use **all** the signals in these blocks and borrow blocks not originally selected. Thus even after undoing the masks exactly, any nearly orthogonal change mixing a bounded number of whole blocks per direction needs $`\Omega(u^2/\log u)`$ mean readings to serve a positive mean fraction. This does not assert the existence of a nearly orthogonal change at the matching rate.

The same test applies to the unmasked repeated-column lift of any hypothetical cheap scheme. The missing step for the general lower bound is to find a factor with small charged support on some representation, or to bypass this factor requirement. The [forced masks](obstruction.md) show why sparse changes alone on the supplied list do not provide such a step.

[Frame.lean](Frame.lean) checks the frame projector identities given (15) and the trace comparison with the given error bounds. Its axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The concentration, counting and geometric arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-redesign
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Frame.lean")
node graph/github_math.cjs "$d/frame.md"
```
