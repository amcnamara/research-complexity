# Faster simultaneous readings on the full integer grid

**BUILD · author theorem.** For every sufficiently large integer $u$, one fixed dictionary of at most $`u^3`$ real linear measurements of an arbitrary $`u\times u`$ real matrix $W$ gives

```math
 \boxed{T(u)=O\!\left(u^2\frac{(\log_2\log_2 u)^2}{(\log_2 u)^2}\right)
            =o(u^2/\log u).} \qquad (7)
```

Every $`a\in\{0,\ldots,u^4-1\}^u`$ determines one common list and a linear decoder giving all of $`W^\top a`$ exactly for **every** $W$. The dictionary depends only on the size. The indices and coefficients depend only on the request and the fixed design. Count distinct stored scalars. No precision or address-computation charge is assumed. This refutes the proposed matching lower bound. It leaves the smaller $`\Omega(u^{3/2})`$ question open.

The two inputs are [the full rectangular sign scheme](signs.md) and the signed address identity **before** final tabulation in the [published construction, (2)–(6)](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md). We use the direct product of disjoint row and column indices from the [earlier binary lift, (2)–(3)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/binary.md). Here every rectangular datum and sign word already works at a fixed worst cost. This removes the need for cropping, spanning arbitrary subspaces or converting a mean into a maximum.

## Signed address input, with the size and composition checks

Start at $`t_0=\lceil4\log_2 u\rceil`$. There are positive integers $`R,K,N`$, fixed matrices $`D_l\in\mathbb R^{R\times K}`$, fixed vectors $`v_l\in\mathbb R^K`$ and signed integer addresses $`h_l(b)`$, $`1\le l\le N`$, such that for every integer vector $b$ of length $R$ with magnitudes below $`2^{t_0}`$,

```math
 \begin{aligned}
 &\sum_{l=1}^N h_l(b)D_l(r,k)v_l(e)= b_r\mathbf1_{\{k=e\}},\quad
 |h_l(b)|\lt2^f,\quad 1\le f\lt 2^{16},\\[0pt]
 &R\le 2^{t_0/32},\quad K\le 2^{t_0/8},\quad N=O(RK).
 \end{aligned} \qquad (8)
```

Here is a verification of the input used. It follows the [reviewed signed formula](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md), including the credited Schönhage partial product, Lee's fixed weights, pruning and binary extraction, and the earlier digit construction. The local identity is given explicitly so that no inference from a rank estimate to small address coefficients is needed.

For one length $`t\ge2^{16}`$ let $`d=\lceil\log_2(2t)\rceil`$, $`w=\lfloor t/64\rfloor`$, $`M=w+2d`$. Here $`16d\lt w`$ and $`M\le t/32`$, by $`d\le \log_2 t+2`$ and comparison at the threshold and of the derivatives thereafter. Set

```math
 R_t=2^w-2M-2,\qquad K_t=2^w\binom Mw,\qquad
 N_t=\sum_{s=w}^M4^s\binom Ms .
```

Use local arrays $`A=\left(\begin{smallmatrix}a&b&c\\0&d'&e\end{smallmatrix}\right)`$, $`B=\left(\begin{smallmatrix}f'&g\\h&0\\i&0\end{smallmatrix}\right)`$ and $`C=\left(\begin{smallmatrix}j&k\\l&o\end{smallmatrix}\right)`$. Direct expansion gives

```math
 \begin{aligned}
 &(a+b)(h+f')j+(a+c)i(j-l)+(a+d')(h-g)k\\[0pt]
 &\quad +(a+e)(i+g)(k+l)-a(h+i)(j+k)\\[0pt]
 &=\mathrm{tr}(ABC)+bf'j-cil-d'gk+eil+egk+egl .
 \end{aligned}
```

For each triple $`A_{\rho\sigma}B_{\sigma'\kappa}C_{\kappa'\rho'}`$, take the weight $`2(\mathbf1_{\sigma'=1}-\mathbf1_{\sigma=1})+\mathbf1_{\kappa'=2}-\mathbf1_{\kappa=2}`$ with one-based indices. Trace triples have weight zero and the six errors have weights $`2,1,1,1,1,2`$. Multiply the coefficient arrays over $M$ coordinates, now allowing arbitrary entries indexed by words with allowed local pairs. Restrict both middle words $`\sigma,\sigma'`$ to exactly $`2d`$ ones, and both $`\kappa,\kappa'`$ to exactly $d$ twos. Total weight zero forces the trace in every coordinate. The last of the five products forces $`\sigma=1`$ locally, so paths using it more than $`2d`$ times vanish. This gives the $`N_t`$ retained products of three forms, including any further zeros.

For each of the $`K_t`$ middle words, the trace sum ranges over a product of allowed sets of $`2^w`$ row words and $`\binom{2d}d\ge 2^d\ge2t`$ digit words. The first has a forced one wherever the middle word has a one. The second chooses its twos among those same positions. There exist fixed binary column vectors $`p_\rho`$ of length $`R_t`$ and $`q_\kappa`$ of length $t$ spanning over the reals on every corresponding set. With independent uniform vectors the union bound for failure of binary spanning, counting nonzero annihilating functionals, is at most

```math
 K_t(2^{R_t-2^w}+2^{-t})\le 1/4+2^{2M-t}\lt1 .
```

An odd minor is nonsingular over the reals. Fix the vectors and bases once. For a real matrix $U$ of shape $`R_t\times K_t`$ and output test vector $z$, fill each middle column of $A$ with coefficients expressing $`U_{:\sigma}`$ in the corresponding $p$ basis and each middle row of $B$ with coefficients expressing $`z_\sigma(1,2,\ldots,2^{t-1})^\top`$ in the $q$ basis, with consecutive powers of two. Use zeros elsewhere. If $X$ is the $`t\times R_t`$ matrix of signed magnitude bits of the input vector $b$, set $`C_{\kappa\rho}=q_\kappa^\top Xp_\rho`$ on the retained words. The trace sum becomes $`b^\top Uz`$. Testing on matrix and output units gives the first identity of (8) for this stage. The inverses enter only the fixed forms in $U,z$. The address comes from the third form and is an integer of magnitude at most $`2^M t R_t`$, since each local third form has absolute coefficient sum at most two. Its bound has binary logarithm at most $`M+\log_2 t+w\le t/16\lt\lfloor t/2\rfloor`$.

For a further stage use a product row index $`(r,s)`$. At each first path $l$ feed the **entire** vector $`(h_l(b_{:s}))_s`$ into the next stage. Multiply the two fixed matrix factors on their separate indices and likewise the output factors. Summing over the inner paths first gives $`h_l(b_{:s})`$ times the inner column delta by that stage's identity. Summing over $l$ gives $`b_{rs}`$ times both deltas. Thus all three sizes multiply and no signed address is truncated or distributed over addition.

Replace $t$ by $`\lfloor t/2\rfloor`$ until the first length $`f\lt 2^{16}`$. The empty product is the scalar identity. Active lengths sum to at most $`2t_0`$. Since $`R_t\le2^{t/64}`$ and $`K_t\le 2^{2M}\le2^{t/16}`$, the two size bounds in (8) follow. The first term of $`N_t`$ is $`2^w K_t`$, and successive ratios are at most $`8d/(w+1)\lt1/2`$. Hence

```math
 0\le\log_2\frac{N_t}{R_tK_t}
 \le -\log_2\!\left(1-\frac{2M+2}{2^w}\right)
      -\log_2\!\left(1-\frac{8d}{w+1}\right)
 =O((\log t)/t).
```

At most one active length lies in each dyadic interval $`[2^k,2^{k+1})`$. Summing the log losses costs $`O(\sum_{k\ge16}(k+1)2^{-k})=O(1)`$, proving (8).

## Put a sign dictionary on each path

Choose $`\lambda=\log_2 u`$ and $`n=\lfloor\lambda/(512\log_2\lambda)\rfloor`$. Eventually $`n\ge2`$. Use $`m=n^2`$, $`c=32\lceil\log_2(2n)\rceil`$, $`D=2^{2nc}`$ and $`D/2\le j\le D`$ from [the sign theorem](signs.md). We have $`c\le64\log_2\lambda`$ eventually, whence $`D\le u^{1/4}`$.

Tile $W$ in rectangles of $`Rm`$ rows and $`Kj`$ columns, padding with zeros. In one tile write $`U_{rk}`$ for the $`m\times j`$ data block, and $`a_{ri}`$ for its row request with zeros on padding. At each path $l$ store the $`D^2`$ measurements (5) of the full real matrix

```math
 Z_l=\sum_{r=1}^R\sum_{k=1}^K D_l(r,k)U_{rk}.
```

These are fixed linear measurements of $W$. There is no need to observe $`Z_l`$ itself. From the request form the $m$ signed integers $`y_{li}=h_l((a_{ri})_{r=1}^R)`$. For each path we can recover $`Z_l^\top y_l`$ with at most $`(f+2)D`$ readings. Indeed write $`y_l=\sum_{b=0}^{f-1}2^b q_b-2^f q_f`$ using binary vectors. For each negative coordinate take the high bit one and expand that coordinate plus $`2^f`$ in the low bits. The nonnegative coordinates use high bit zero. Recover each binary vector response by averaging the sign responses at $`2q_b-\mathbf1`$ and $`\mathbf1`$. The latter list is shared. Take the union of the lists and use the corresponding linear combination.

For each output block $e$, the result is

```math
 \begin{aligned}
 \sum_l v_l(e)Z_l^\top y_l
 &=\sum_{r,k,i} (U_{rk})_{i:}^\top
      \sum_l D_l(r,k)v_l(e)h_l((a_{ri})_{r=1}^R)\\[0pt]
 &=\sum_r U_{re}^\top a_{r:}.
 \end{aligned} \qquad (9)
```

In (9) $`a_{r:}`$ denotes the request in block $r$ as a column vector. This uses (8) separately at each $i$. No output-dependent path choices are made. Sum across row tiles and discard the padded outputs. The union over tiles, paths and sign calls is the one list, determined by $a$ alone.

## Cost and controls

By (8), $`Rm=O(u^{1/8}n^2)`$ and $`Kj=O(u^{3/4})`$ are at most $u$ eventually. The number of sign dictionaries, counting a separate copy at each path of each tile, is

```math
 C=\left\lceil\frac{u}{Rm}\right\rceil
   \left\lceil\frac{u}{Kj}\right\rceil N
 \le\frac{4u^2 N}{RKmj}=O(u^2/(mj)).
```

Thus the total storage is $`CD^2=O(u^2 D/m)=O(u^{9/4}/m)\lt u^3`$ eventually. The number read is at most $`C(f+2)D=O(u^2/m)`$ since $`f\lt2^{16}`$ and $`D/j\le2`$. This proves (7). For small sizes use the paid $`u^2`$ coordinate dictionary. Every matrix unit, including those at tile boundaries, is covered by (9).

* With just one sign per row, ordinary tiling of (5) alone gives a **balanced** instance at $`m_{\rm total}=j_{\rm total}=u`$, full $`\Delta=u^2`$, storage at most $`u^3`$ and activity $`O(u^2/n^2)`$. Pad a short last sign request with fixed signs on zero rows. The same ceiling estimates apply with $`R=K=N=1`$. Thus the balanced version of the matching estimate fails as well.
* The earlier checked construction spent one table per path for a string of $`\Theta(\log u)`$ bounded addresses, without a second output factor. Here there are $`n^2`$ such addresses and $j$ independent copies of each output block. The Walsh minor and the single lookup at each group element are what let those columns share the reads. All signed digit calls are paid.
* Any invertible mixing on the data space of a **stored block** can be precomposed with its inverse in the fixed measurements. An invertible output change transports the final decoder. To make all printed forms dense, add to every matrix a common constant matrix whose entries exceed all original absolute coefficients and store that matrix once more. Subtract this one paid reading before decoding. There is room for it in the cap. An arbitrary change of basis on the **stored scalars** need not preserve sparsity. The upper bound fixes its own basis once at each size.

These are structural measurement results only. There is no implication here giving an upper bound on a physical complexity model. The argument supplies no lower bound at the remaining milestone.
