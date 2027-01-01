# A completion that survives deletion of low-dimensional lists

The [first completion test](completion.md) allows a few extra terms to supply a low-rank completion. Here a **single** completion must survive many deletions. Deletions can include entire lists of unbounded length if one side of the deleted list spans a small space. This is a restriction on products split across the copies.

Put $`M=2^n`$, $`K=M^{1/3}`$, and take a nonconstant Boolean cut $`A\times B`$, $`X=H-eJ`$, $`0\lt e\le1`$. Take any integer budget $`\lceil K\rceil\le R\le n^2 K`$. Set

```math
 m=\lfloor M/(1024 R^2)\rfloor,\qquad
 s=\lceil(R+n+1)/m\rceil,\qquad
 b=\lfloor m/(4(4s^2+1))\rfloor .
```

**Claim.** For all large $n$, outside a fraction $`2^{-\Omega(M)}`$ of labelings, the following is necessary at every budget and shift for any nonnegative list

```math
 X(x,y)X(u,v)=\sum_{i=1}^R p_i(x)q_i(y)D_i(u,v),
 \qquad D_i=a_i c_i^{\mathsf T}. \qquad (33)
```

There is one matrix $P$ satisfying **both** requirements

```math
 P=X+\sum_i\lambda_i D_i,\qquad \lambda_i\ge0,\qquad
 \mathrm{rank}(P)\le2s, \qquad (34)
```

```math
 P\in\mathrm{span}\{D_i:i\notin I\cup J\}
 \quad\text{whenever}\quad
 \dim\mathrm{span}\{p_i:i\in I\}+
 \dim\mathrm{span}\{q_i:i\in J\}\le b. \qquad (35)
```

The latter span is over the reals. The nonnegative coefficients in (34) use the original list. We do not assert a nonnegative completion using only the survivors. The statement applies also after exchanging copies, with its own completion.

At $`R=O(K)`$, padding to at least $`\lceil K\rceil`$ if needed, $`s=O(1)`$ and $`b=\Omega(K)`$. In particular **every** real linear functional $h$ with $`h(P)\ne0`$ must detect $`\Omega(K)`$ labels on which **both** families of first-copy factors are linearly independent. To see this, take a maximal subset of the indices with $`h(D_i)\ne0`$ on which both families are independent. For each detected index, at least one factor lies in the span of the chosen factors on its side, or the index could be added. If the subset had size at most $`b/2`$, deleting the two sets covered by the respective spans would contradict (35).

This conclusion explains what a padding attempt still owes. For example, splitting a constant first-copy product into many terms using literal agreements in the second copy can supply the matrix $`nJ-H`$ in (34). All those terms together can be deleted in (35) if their first-copy row factors are proportional. Hence those terms cannot supply the surviving span on their own. Arbitrary grouped functions on each side need not split as in (33).

## A two-sided projection lemma

Let $`\mathcal L`$ be a real linear space of matrices of dimension at most $d$ and let $`m^2\gt d`$. Choose matrices $L,T$ of compatible sizes maximizing the rank of the map

```math
 \mathcal L\to\mathbb R^{m\times m},\qquad Z\mapsto LZT .
```

For each $`Z\in\mathcal L`$ with $`LZT=0`$,

```math
 \mathrm{rank}(Z)\le\mathrm{rank}(LZ)+\mathrm{rank}(ZT)\le2d/m . \qquad (36)
```

Perturbing $T$ alone by an arbitrary $V$ shows that every $LZV$ lies in the image by the [maximal-rank argument](projection.md#linear-algebra-of-the-saved-equations). These span a space of dimension $`m\,\mathrm{rank}(LZ)`$. Perturbing $L$ similarly gives the other bound for the sum.

For the first inequality, suppose it fails. The image of $Z$ inside $`\ker L`$, meaning $`\mathrm{im}(Z)\cap\ker L`$, has dimension $`\mathrm{rank}(Z)-\mathrm{rank}(LZ)\gt\mathrm{rank}(ZT)`$. Choose a vector $v$ with $`LZv=0`$ and $`Zv\notin\mathrm{im}(ZT)`$. Choose a row $u$ with $`uZT=0`$, $`uZv=1`$. For any standard unit vectors $`e_j,e_k`$ in the output dimensions,

```math
 (L+\tau e_j u)Z(T+\tau v e_k^{\mathsf T})=\tau^2 e_j e_k^{\mathsf T}.
```

Hence the original image must contain every elementary matrix. Otherwise append one missing matrix to an image basis. Independence persists at sufficiently small nonzero $`\tau`$ when perturbing the basis images, and the appended matrix now belongs to the perturbed image. This contradicts maximality. The full output has dimension $`m^2\gt d`$, proving (36).

## Three applications to a single error tensor

Write $`z(w)=(1,w)`$ and let $`H_y(z)`$ be the linear form satisfying $`H_y(z(w))=H(w,y)-e`$ for all cube words. For free variables $z$ and $r$ of dimensions $`n+1`$ and $R$ consider the tensor

```math
 Z(z,r)(u,y,v)=\sum_i r_i q_i(y)a_i(u)c_i(v)-H_y(z)X(u,v). \qquad (37)
```

This linear family has dimension at most $`d=R+n+1`$. For each of its three matrix flattenings, with one variable indexing rows and the other two together indexing columns, impose a separate maximal-rank projection equation $`LZT=0`$ as in (36). Use the **same** $`(z,r)`$ throughout. Let $N$ denote the subspace of pairs satisfying all three projections. The family $`Z(N)`$ consists of tensors of matrix rank at most $`2s`$ in each flattening. Here $`m^2\gt d`$ for large $n$ uniformly in the stated range.

Choose one tensor $W$ in this family of simultaneously maximal rank in each flattening. This is possible since the product of three nonzero maximal minors as polynomials on the family is nonzero, using the empty minor for rank zero. Write $`U_0,Y_0,V_0`$ for the respective column spaces of the flattenings of $W$. Each has dimension at most $`2s`$. For every $`Z\in Z(N)`$,

```math
 Z\in U_0\otimes Y_0\otimes\mathbb R^B
   +U_0\otimes\mathbb R^B\otimes V_0
   +\mathbb R^A\otimes Y_0\otimes V_0. \qquad (38)
```

Indeed in the first flattening, the tangent argument for $`W+\tau Z`$ sends the kernel of $W$ by $Z$ into $`U_0`$. Thus the part outside $`U_0`$ has its other two coordinates in the row space of this flattening of $W$, contained in $`Y_0\otimes V_0`$. The latter inclusion follows by taking bases adapted to the three column spaces. Apply the same argument to each flattening. In these bases no entry can have two coordinates outside their designated spaces, which proves (38). In particular if $h$ vanishes on $`U_0\otimes V_0`$, applying $h$ on the pair $`(u,v)`$ leaves a vector in $`Y_0`$.

## The common completion

Let $`\mathcal H`$ consist of the functionals $h$ on matrices on $`A\times B`$ whose detected indices $`\{i:h(D_i)\ne0\}`$ can be covered by sets $I,J$ as in (35). In $`U_0\otimes V_0`$ put

```math
 D=\{P\in U_0\otimes V_0:h(P)=0\text{ for every }h\in\mathcal H\}.
```

Every element of $D$ satisfies (35), by applying all linear functionals annihilating the indicated surviving span. Its matrix rank is at most $`2s`$. If no element satisfies (34), the point $`-X`$ is outside the closed polyhedral cone $`D+\mathrm{cone}\{D_i\}`$. Separation yields a linear functional $h$ annihilating $D$ with

```math
 h(X)\gt0,\qquad h(D_i)\ge0\quad\text{for all }i.
```

The restriction of $h$ to $`U_0\otimes V_0`$ is a linear combination of at most $`4s^2`$ independent restrictions from $`\mathcal H`$. Thus $`h=h_0+h_1`$, with $`h_0`$ vanishing on $`U_0\otimes V_0`$ and $`h_1`$ supported on indices covered by the union of those chosen sets. More precisely, $`h_1(D_i)=0`$ off $`I\cup J`$ for some disjoint sets with

```math
 d_p=\dim\mathrm{span}\{p_i:i\in I\},\qquad
 d_q=\dim\mathrm{span}\{q_i:i\in J\},\qquad
 d_p+d_q\le4s^2 b\le m/4 .
```

Test a word $w$ by requiring $`z=z(w)`$ and some $`r\ge0`$ satisfying

```math
 (z,r)\in N,\qquad
 r|_I\in\mathrm{span}\{(p_i(x))_{i\in I}:x\in A\},\qquad
 h(Z(z,r)(\cdot,y,\cdot))=0\quad(y\in B). \qquad (39)
```

An accepting word has a witness by (33). At any rejecting word, setting $`y=w`$ in the last condition gives $`\sum_i r_i q_i(w)h(D_i)+e h(X)\gt0`$, a contradiction. So (39) recognizes the cut. It remains to count the data it needs.

## Cost of the shared test

On the linear space defined by the first two conditions in (39), before imposing $`r\ge0`$, the vector indexed by $y$ in the last condition ranges over a subspace of dimension at most

```math
 2s+d_p+d_q+n+1\le m .
```

Indeed $`h_0`$ gives a vector in $`Y_0`$ by (38). For $`h_1`$, the part on $I$ is linear in the restricted row vector of dimension $`d_p`$, the part on $J$ lies in the span of its column functions, and the target is linear in $z$. Thus at most $m$ linear equations on $`(z,r)`$ suffice for the last condition. There is no need to encode $h$ or the unprojected tensor.

* Each projected product costs two vectors of length $m$ for each of three flattenings, at most $`6mR`$ numbers. Indeed a rank-one tensor in (37) remains a matrix of rank at most one in every flattening.
* For the projected target expand $`H_y(z)X(u,v)`$ using $`n+1`$ terms linear in $z$ and $`n+1`$ rank-one terms for $X$. Each triple product costs two more projected vectors per flattening. This costs at most $`6m(n+1)^2`$.
* Record membership of $`r|_I`$ with at most $`R d_p`$ coefficients of a basis and $`d_p`$ free variables. The last equations cost at most $`m(R+n+1)`$ entries.

Together these use at most $`9mR`$ real parameters eventually. The system has at most $`3m^2+R+m`$ equations with entries polynomial of degree at most two and $R$ nonnegative variables. The [Gram determinant count](directions.md#counting-equations-with-many-free-variables) and [sign bound including zeros](https://arxiv.org/pdf/2105.11996v1#page=7) give at most $`3R(9mR)\le27M/1024`$ bits of sign patterns for large $n$. Choices of $I$, dimensions and budget cost $`O(R+n)=o(M)`$ bits. This counting bound excludes (39) outside the stated exceptional fraction, hence proves (34) and (35).

A test of arbitrary grouped factors would have to replace the first cost estimate. A single unrestricted function $`g_i(y,v)`$ may have high ordinary rank across its inputs. Charging only two projected vectors for it in all three flattenings would lose the hypothesis used here.
