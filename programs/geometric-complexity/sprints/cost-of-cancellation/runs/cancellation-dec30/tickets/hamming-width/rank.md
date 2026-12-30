# One exact distance factorization passes all the weighted rank tests

**Author obstruction.** There is a single exact nonnegative factorization of Hamming distance of width $`O(tp+q\max(t,p))`$ for which **all** the following necessary rank inequalities for [(6)](completion.md) hold. They hold even when the tests are chosen after inspecting the entire factorization. This is order $D$ in balanced sizes. The argument supplies no common signed maps for these factors.

[The prior comparison (7)](../hamming-prior/parity.md) at `1dbc1111dd0bdb8559e6d00143515d72cba8a793` limits the ratio obtained by setting one allowance per slot using separately available supports. It averages over every parity. Here the actual sum of the rank costs on **one** short list of supports suffices. We prove a rank estimate using any binary labels with large minimum distance and then pay for such labels by exact Hamming products.

## The test and the bound

Let $`v=\max(t,p)`$, $N=tp$. Choose arbitrary finite lists $`A_x,B_y`$ of tuples, allowing repetitions, and an arbitrary real matrix $W$ on the lists. Define the block matrix

```math
 L(W)_{(x,a),(y,i)}=W_{xy}(A_x-B_y)_{ia}.
```

For a slot $`\ell`$, let $`R_\ell`$ and $`S_\ell`$ be its positive row and column sets pulled back to these lists. The supported map identity requires

```math
 q\,\mathrm{rank}\,L(W)\ \le\space
        \sum_\ell \mathrm{rank}\,W[R_\ell,S_\ell].                   \qquad (17)
```

Indeed the weighted signed target has $q$ diagonal copies of $L(W)$ up to ordering. One restricted outer product weighted this way is obtained from the corresponding restriction of $W$ by repeating and scaling rows and columns. This works also for tests with different finite auxiliary dimensions by expanding the lists. Nonnegative weighted sums of these tests give further necessities.

Take any binary labeling $C$ of the tuples such that distinct tuples have label distance at least $`d\gt0`$. Write $`r_j^+,r_j^-`$ for the ranks on the two opposite cuts of its bit $j$, using the same $W$. Then

```math
 d\,\mathrm{rank}\,L(W)\ \le\ v \sum_j(r_j^++r_j^-).               \qquad (18)
```

Thus $`d\ge qv`$ suffices for (17) just from these cuts. Large separation is used for **all** distinct tuples, a stronger condition than separation proportional to the rank of their difference. The proof of (18) works even if the label-dependent $t$ by $p$ matrices in the differences are arbitrary. Only the label separation and the block dimensions matter.

## A rank estimate for diagonal signs

Let a finite-dimensional real inner product space be the orthogonal direct sum $`\bigoplus_x H_x`$, with one block per **distinct** label. Say $Z$ is split if $`Z=\bigoplus_x Z_x`$ with $`Z_x\subseteq H_x`$. On block $x$ let $`D_j`$ act by the sign $`(-1)^{C_j(x)}`$. Put

```math
 \Delta(G,Z)=\dim G+\dim Z-2\dim(G\cap Z).
```

For every subspace $G$ there exists a split $Z$ with

```math
 2d\,\Delta(G,Z)\ \le\ \sum_j\Delta(G,D_jG).                       \qquad (19)
```

Here are the details. They use real inner products. There is no assumption of an invariant distribution on the chosen signs.

### First consider a subspace $E$ with small intersections

Suppose $`\dim(E\cap U)\le\dim U/2`$ for every split $U$. For any $`\epsilon\gt0`$ there is an invertible block diagonal change of coordinates $T$ such that the orthogonal projection $P$ onto $TE$ has each diagonal block bounded above by $`(1/2+\epsilon)I`$ in positive semidefinite order.

To show this, let $F$ have orthonormal columns spanning $E$. For invertible block diagonal contractions $T$, the potential

```math
 \frac{\det(F^\top T^\top T F)}{|\det T|}                            \qquad (20)
```

is bounded below by a strictly positive constant depending on $E$. In an eigenbasis within blocks, globally order the eigenvalues of $`T^\top T`$ as $`1\ge\lambda_1\ge\cdots\ge\lambda_h\gt0`$, keeping a block label on each basis vector. In this basis greedily select independent rows of $F$ in order. The number of selected indices in any suffix is precisely the dimension of the intersection of $E$ with that coordinate suffix, by the rank of projection onto the preceding coordinates. Hence it is at most half the suffix length.

In particular, for the selected set $I$,

```math
 \prod_{i\in I}\lambda_i\ \ge\ \prod_i\lambda_i^{1/2}=|\det T|.
```

Expand $`-\ln\lambda_i`$ as a sum of nonnegative increments from the start of the list and apply the suffix inequalities. The minor on $I$ is nonzero. For a **uniform** bound on the minor, take the maximum absolute determinant over all sets of $`\dim E`$ indices obeying those same suffix inequalities. This is a continuous positive function of the block bases for each ordering. Compactness and the finitely many orderings give a positive lower bound. This maximizing choice still satisfies the product estimate. The associated squared minor term in Cauchy–Binet proves the lower bound on (20). The zero subspace is immediate.

Now suppose a unit vector $u$ in a single block satisfies $`u^\top P u\gt 1/2+\epsilon`$. Left-multiply $T$ by the contraction shrinking along $u$ by a factor $`c\in(0,1)`$. The determinant lemma gives the ratio of the new potential to the old one as

```math
 \frac{1-(1-c^2)u^\top P u}{c}.
```

Indeed $`P=TF(F^\top T^\top TF)^{-1}F^\top T^\top`$. Fix $c$ close enough to one that $`1/(1+c)\lt1/2+\epsilon`$. Each such step reduces (20) by a factor bounded strictly below one, contradicting its positive lower bound if the steps never stop. This proves the projection assertion.

The change commutes with every $`D_j`$, so it preserves all the displacements in (19). For the two orthogonal projections $P$ and $`D_jPD_j`$ the squared Frobenius norm of their difference is at most $`\Delta(E,D_jE)`$. Their difference vanishes on the intersection and on the common orthogonal complement, and its operator norm is at most one. The off-diagonal block at $x,y$ of the difference is $`2P_{xy}`$ whenever the corresponding bit differs and zero otherwise. Consequently

```math
 \begin{aligned}
 \sum_j\Delta(E,D_jE)
 &\ge4d\sum_{x\ne y}\|P_{xy}\|_F^2\\[0pt]
 &=4d\left(\dim E-\sum_x\mathrm{tr}(P_{xx}^2)\right)\\[0pt]
 &\ge4d(1/2-\epsilon)\dim E .
 \end{aligned}
```

Use $`\sum_x\mathrm{tr}(P_{xx})=\dim E`$ in the last step. Send $`\epsilon`$ to zero. This proves (19) for $E$ with $Z=0$.

### Then split off the large intersections

Take a split $Z$ minimizing $`\Delta(G,Z)`$, which exists since this is integer valued. Write $`E=G\cap Z`$ inside $Z$ and $F$ for the orthogonal projection of $G$ into $`Z^\perp`$. Then $F$ and the complement of $E$ **within** $Z$, written $E'$, both satisfy the small-intersection hypothesis in their respective block spaces.

* For split $`U\subseteq Z^\perp`$, replacing $Z$ by $`Z\oplus U`$ increases the intersection dimension by $`\dim(F\cap U)`$, proving the assertion for $F$.
* For split $`U\subseteq Z`$, removing $U$ orthogonally decreases the intersection dimension by the dimension of the projection of $E$ onto $U$, namely $`\dim U-\dim(E'\cap U)`$. Minimality proves the assertion for $E'$.

Projecting $`G\cap D_jG`$ into $`Z^\perp`$ has kernel $`E\cap D_jE`$ and image contained in $`F\cap D_jF`$. Thus

```math
 \Delta(G,D_jG)\ge\Delta(E,D_jE)+\Delta(F,D_jF)
                  =\Delta(E',D_jE')+\Delta(F,D_jF).
```

The equality uses invariance of the distance under orthogonal complementation. Sum and use the preceding estimate twice. Since $`\dim E'+\dim F=\Delta(G,Z)`$, this proves (19).

## Applying the estimate to one test

Use the graph $`G=\{(u,Wu)\}`$ in the sum of the column and row spaces, with basis vectors grouped by their tuple labels on **both** sides. Thus the signs $`D_j`$ act by $`D_{B,j},D_{A,j}`$ on the two sides. The other graph is that of $`D_{A,j} W D_{B,j}`$. Their intersection is parameterized by the kernel of the operator difference. This difference has two opposite off-diagonal blocks, twice the selected restrictions of $W$, with disjoint rows and columns. It follows that

```math
 \Delta(G,D_jG)=2(r_j^++r_j^-).
```

Use (19). For clarity, the remaining comparison, also in [the earlier graph argument](../hamming-prior/parity.md#the-graph-of-a-linear-operator), acts from $t$ copies of the ambient space to $p$ copies by the transposed tuple matrix on each label block. It sends $`Z^t`$ into $`Z^p`$ because $Z$ is split. Restrict to $`G^t`$ and take the image modulo $`G^p`$. In the graph coordinates, subtracting $W$ times the column part from the row part on each output gives exactly $L(W)$. Restricting the domain further to $`(G\cap Z)^t`$ loses at most $`t(\dim G-\dim(G\cap Z))`$ in rank, and the remaining image has rank at most $`p(\dim Z-\dim(G\cap Z))`$. Thus $`\mathrm{rank}\, L(W)\le v\Delta(G,Z)`$ and (18) follows.

## Paying for all the masks at once

The following elementary version of the [shared encoder](https://github.com/amcnamara/research-complexity/blob/9ca5cf6dedb68348d5223dd5e0c7e91eece642c5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank/rectangles.md#shared-encoder) works over the binary field. Compare [Spielman's linear-size encoding circuits, IEEE 1996, abstract](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=1). We only need existence of linear-size XOR circuits for labels of linear distance.

Pad $N$ to a power of two $`n_0\lt 2N`$. At each length $l$ produce $128l$ bits with weight at least $32l$ on every nonzero input. At length one repeat. Otherwise send each input to eight independent uniform buckets among $l/2$ buckets with multiplicity, summing modulo two. Fix choices for which no input of weight at most $`\alpha l`$, $`\alpha=1/256`$, except zero maps to zero. Indeed any failing support of size $j$ has no singleton bucket and hence at most $4j$ occupied buckets. The union bound for that size is

```math
 \binom lj\binom{l/2}{4j}(8j/l)^{8j}
 \le\left(\mathrm e^5 8^4(j/l)^3\right)^j\le4^{-j}.
```

Recurse once on the buckets and concatenate the input with the recursive output. By the sparse guarantee and the induction hypothesis, the resulting $65l$ bits have fraction at least $`\eta=\alpha/65`$ of ones for every nonzero input. For each new output bit independently sample $L$ positions with replacement, include each independently with probability $1/2$ and sum modulo two. If the intermediate fraction is $`p_0`$, the probability of an output one is $`(1-(1-p_0)^L)/2`$, by conditioning on sampling any one. Choose constant $L$ so this is at least $2/5$ for $`p_0\ge\eta`$. For the output weight $Z$ the probability of $`Z\le32l`$ is at most $`2^{32l}\mathbb E[2^{-Z}]\le2^{32l}(4/5)^{128l}`$. This is less than $`2^{-l}`$, so one choice succeeds for all nonzero inputs. This proves the induction. Each level takes $O(l)$ binary XOR gates and there is one recursive call. The choices are fixed once. Linearity gives pairwise distance at least $`32 n_0`$.

Repeat the outputs $`\lceil qv/(32 n_0)\rceil`$ times, reusing the same circuit, to reach minimum distance $`d\ge qv`$. This gives $O(N+qv)$ labels counted as bit positions. Each XOR has a four-inequality lift on its two input bits and output, as in [the parity construction](mixing.md). The resulting Boolean output lift costs $O(N)$ including the input box, since repetitions use equations. Use [(10)](completion.md) to pay a common positive coefficient times the distance of the entire label vector, plus its exact residual. Put two directed slots per output bit for the first part. In total this is a **single** factorization of distance, with complete supports and width $O(N+qv)$. The costs in (17) on its directed slots suffice for every test by (18). Unscaled or repeated uses of each rank test require no new choices. The sizes are asymptotic and the construction is nonuniform.

## Scope of the obstruction

One may reserve half the distance for its $2N$ elementary directed slots, scaling the preceding whole factorization by $1/2$. Then even if repeated tuple labels have arbitrary associated sign matrices $`X_x,Y_y`$, every entrywise weighted real-rank test for the scalar kernel $`K_\rho`$ passes on this **candidate family of supports**, extended over all signs. The distance part uses the elementary slots. The signed part is the sum of $q$ row and column contractions of $L(W)$, so (18) pays for it. This compares ranks only. It does **not** supply the perturbation factors, even for tiny $`\rho`$.

Thus replacing a worst-case per-slot allowance by the sum of the actual ranks of the restrictions, or selecting common deletions of rows and columns after inspecting the distance products, is insufficient on its own. The proof permits all real tests at once and allows repetitions. It does not address constraints relating directions chosen for different tests, numerical identities on the signed maps, or an independent reason for excluding these supports.

[Polishchuk and Ryan v1, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/2612.00906v1#page=6) approximate by an invariant subspace using a finite orbit. Here the family of signs used for the estimate may be a short list of generators with no orbit closure. The intersection condition in the proof of (19) is a dimension inequality of the type in [Garg, Gurvits, Oliveira and Wigderson, Theorem 1.1](https://arxiv.org/pdf/1607.06711#page=5) for the block projections with weights $1/2$. We need only the inequality on subspaces, without equality of the total dimensions. The elementary volume argument above proves the required one-sided normalization directly. Priority for (18)–(19) is unresolved.
