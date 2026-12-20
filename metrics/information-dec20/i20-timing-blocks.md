# Two exterior blocks with the same cut dimensions can have different costs

**TIMING · `i20-timing-blocks` · 20 December 2026.** Starting revision `c44fd5752`. This extends [the two-bit receiver theorem](i20-timing-ends.md) at `2c3ec7cdd`. The [wire entropy comparison](i20-timing-wire.md) at `e73cf7042` supplies the conditional Bell transmission used below. We price receiver information throughout.

**Result.** For each mask, three binary matrix ranks determine the exact bias at zero gap charge. With fixed exterior dimensions and a growing independent center, only the distribution of the exterior cross rank remains in the asymptotic formula. Permuting the same four exterior columns can leave the span dimensions at every cut unchanged while changing total receiver information from $`\Theta(h^2)`$ to $`\Theta(g)`$ at fixed bias $`27/64`$, where $`g/h^2\to\infty`$.

## Experiment and threshold

Use three contiguous blocks with uniform independent bit strings $`x,z,y`$ of lengths $`l,n,m`$, respectively. The exterior blocks are separated from the center by gaps of $g$ unused sites with independent fair flags. Each gap contributes $`g+1`$ cuts. Keep the [parent transmission model](i20-timing-ends.md#exact-statement). Before the mask, allow input-independent finite prior entanglement and local input processing only. After the fresh public mask, use any finite schedule fixed given that mask, with routing and private branches on actual wires. Count all answer signs. Keep local environments and a full input reference. At each crossed cut, charge each actual message half its conditional mutual information in bits with that reference given the entire receiving side. Write $`C_G`$ for the mask-averaged sum over both gaps, $C$ for the total over all cuts.

For the cubic experiment take $`h=l+n+m`$ independent public field columns and a fixed offset. Each mask is a uniform binary linear functional $a$. The target exponent is $a$ applied to the cube of the affine field sum. The signed bias $`\beta`$ is the expected product of the answer signs and the target sign. Expanding over characteristic two gives, up to terms local to the three blocks,

```math
x^\top M y+x^\top Fz+y^\top Gz.
```

The entries between field columns $`u,v`$ are $`a(uv(u+v))`$. Thus $M$ joins the ends and $`F,G`$ join them to the center. The finite statement works for arbitrary such binary matrices given by the public mask. At each mask define

```math
r=\mathrm{rank}(M),\quad
p=\mathrm{rank}[M\ F]-r,\quad
q=\mathrm{rank}[M^\top\ G]-r,\quad
t_a=2^{-(r+p+q)/2}.
```

**The simultaneous threshold is $`T=\mathbb E_a t_a`$.** One protocol attains it at $`C_G=0`$ and $`C=O(h^2)`$. For any protocol,

```math
\beta\le T+\sqrt{\frac{12(\ln 2) C_G}{g+1}}. \qquad (1)
```

For fixed $`l,m`$ and growing independent cubic center, put

```math
T_*=\mathbb E_a 2^{-(l+m-r)/2}.
```

Then

```math
0\le T-T_*\le (2^l+2^m-2)\,2^{-n}.\qquad (2)
```

In particular the optimal bias under $`C=o(g)`$ differs from $`T_*`$ by at most a vanishing amount when $`h^2=o(g)`$, whether or not the mask rank laws converge. To see (2), fix a nonzero sum $u$ from one exterior. The map $`w\mapsto uw(u+w)`$ is injective on the center span by independence. The probability that the uniform mask annihilates its image is $`2^{-n}`$. A union bound on both exteriors shows both $`F,G`$ have full row ranks outside the displayed error. This does not assume the two images independent. Then $`p=l-r`$ and $`q=m-r`$. For every other mask these ranks can only decrease.

## Construction

For each mask change binary coordinates in each exterior so $`x=(i,u)`$, $`y=(j,v)`$ and $`x^\top M y=i\cdot j`$ on $r$ paired coordinates. The endpoint-center terms become

```math
i\cdot a_z+j\cdot b_z+u\cdot f_z+v\cdot q_z.
```

Here $`f_z,q_z`$ are linear functions of $z$ of ranks $`p,q`$. Indeed, taking the quotient by the column space of the cross matrix drops exactly the paired coordinates on each side. Each exterior can separately change unpaired coordinates so only $p$ and $q$ of them, respectively, have nonzero center coefficients. The flags across sides can be arbitrarily dependent.

Collect the inputs within each block at one site after the question. For each paired coordinate use [the one-qubit protocol](i20-timing-wire.md#a-common-schedule-for-the-two-prices). A Bell pair initially shared by left and center is transformed on the central half by $`H^{(b_z)_s} Z^{(a_z)_s}`$ for coordinate $s$, where $H$ is Hadamard and $Z$ is Pauli. Send that half directly to the right. The left measurements $`Z,X`$ and right measurements $`(Z\pm X)/\sqrt2`$ give the required paired sign times $`1/\sqrt2`$ in expectation. Every arriving half is maximally mixed conditional on the retained word, independently of prior arrivals. In particular all the arrived halves together have the same product marginal for each word. Tracing the retained center input makes the reference labels diagonal there. The other resources on the receiving side are independent factors before answers. Thus even successive sends have zero receiver information across the right gap. No message crosses the left gap.

For each active unpaired coordinate use one prior Bell pair with the center to play CHSH on that bit and its corresponding center flag. Each gives its sign times $`1/\sqrt2`$ pointwise. Multiply the local signs, including the removed local terms. All the trials are independent conditional on the inputs. This proves the claimed product bias even when the flags coincide. Internal collection and the at most $r$ sends across internal cuts cost $`O(h^2)`$. Counting the marginal entropy of the sends instead would charge one bit per paired crossing of the right gap.

## Converse allowing joint conditional states

Use a cut of minimum mask-averaged charge in each gap. Fix a mask and group the sites into left, middle and right. Sum the two selected charges by direction. Let $`c_L,c_R`$ count information entering the left and right exterior groups respectively, and $`c_O`$ the sum leaving them. A direct send from left to right is charged on both cuts as required. Set

```math
e_s=\sqrt{2(\ln 2)c_s}\qquad (s=L,R,O).
```

Use [the two commuting restorations](i20-timing-ends.md#restoring-both-endpoint-inputs) with the entire exterior inputs and dummy flags as the two registers. That proof uses a separate reference for each bit, the chain rule as in [Laurière and Touchette v1, Lemma 3](https://arxiv.org/pdf/1701.02062v1#page=9), and the purification comparison from [Jain and Nayak v4, Theorem 3.2](https://arxiv.org/pdf/quant-ph/0603278v4#page=6). It imposes no register size restriction. We use two consequences.

1. Apply local isometries to the two outer systems. In the resulting pure vector $`\Psi`$, projecting both restored inputs and their references onto their original maximally entangled pairs changes the unnormalized vector by at most $`e_O`$ in norm. Hence the score changes by at most $`2e_O`$.
2. For any positive contraction $D$ on the residual left system and center reference, the square root of its expectation on the projected vector is at most the square root of its expectation on the **unprojected marginal product** plus $`e_L`$. Indeed it commutes with the two projections, so projection can only decrease its unnormalized expectation. On $`\Psi`$ the mutual information of those two registers is at most $`2c_L`$ by inward flow and data processing. The parent proof compares purifications of this joint state and its marginal product within vector distance $`e_L`$. Apply the contraction $`\sqrt D`$ and the norm triangle inequality. The same argument on the right costs $`e_R`$.

There is no comparison of the joint two-end residual state to a product. After projection, let $`\psi_z`$ be the residual vector in the center reference slice $z$, so $`\sum_z\|\psi_z\|^2\le1`$. The projected outer input averages are uniform. Taking diagonal answer blocks and averaging any local dummy bits gives contractions $`A_{i,u}, B_{j,v}`$. The middle contraction is $`D_z`$. Absorb local signs. Define

```math
A_{i}^{\,s}=\mathbb E_u(-1)^{s\cdot u}A_{i,u},\qquad
B_{j}^{\,t}=\mathbb E_v(-1)^{t\cdot v}B_{j,v}.
```

For each $z$ take the arrays of vectors

```math
X_{zi}=(-1)^{i\cdot a_z} A_i^{\,f_z}\psi_z,\qquad
Y_{zj}=(-1)^{j\cdot b_z}D_z B_j^{\,q_z}\psi_z.
```

The projected score is the real part of $`\sum_z\mathbb E_{i,j}(-1)^{i\cdot j}\langle X_{zi},Y_{zj}\rangle`$. Put $`L^2=\sum_z\mathbb E_i\|X_{zi}\|^2`$ and $`R^2=\sum_z\mathbb E_j\|Y_{zj}\|^2`$. The Walsh matrix divided by $`2^r`$ has norm $`2^{-r/2}`$ because its rows are orthogonal of squared length $`2^r`$ before scaling. The same identity holds on vector arrays, so Cauchy–Schwarz gives magnitude at most $`2^{-r/2}LR`$.

Apply consequence 2 to the left effect controlled on $z$ with block $`\mathbb E_i(A_i^{\,f_z})^*A_i^{\,f_z}`$. On the marginal product the center reference is uniform, hence $`f_z`$ is uniform on $`2^p`$ frequencies. For each $i$ Walsh orthogonality gives

```math
\sum_s (A_i^{\,s})^*A_i^{\,s}
=\mathbb E_u A_{i,u}^*A_{i,u}\le I.
```

Thus $`L\le2^{-p/2}+e_L`$. Drop $`D_z`$ by contraction and obtain $`R\le2^{-q/2}+e_R`$ in the same way. Since both norms are at most one, $`LR\le 2^{-(p+q)/2}+e_L+e_R`$. Including restoration, the original conditional score is at most

```math
t_a+e_L+e_R+2e_O\le t_a+\sqrt{12(\ln 2)(c_L+c_R+c_O)} .
```

Average over masks and use concavity with the choice of the two cuts to get (1). This keeps a dimension-independent error even at unequal ranks.

## A permutation with identical span dimensions on every cut

Work in degrees $`h`$ divisible by four, using a copy of $`\mathbb F_{16}`$ inside $`\mathbb F_{2^h}`$. Encode its elements by low-first binary coefficients modulo $`X^4+X+1`$. The four elements $`1,6,8,13`$ form a binary basis of this subfield. Use two at either end and keep the same complementary basis of $`h-4`$ columns in the center. Change only the exterior permutation. Each column is part of one independent basis, so all prefix and suffix dimensions agree across layouts.

For left pair $`u_1,u_2`$ and right pair $`v_1,v_2`$, the following are the four values $`u_i v_j(u_i+v_j)`$ in row order. The rank counts enumerate all 16 restrictions of the mask to the subfield, equally likely in every extension.

| Left | Right | Four values | Counts for ranks $`0,1,2`$ | $`T_*`$ |
|---|---|---|---|---|
| 1, 6 | 8, 13 | 4, 3, 3, 7 | 4, 0, 12 | $`7/16`$ |
| 1, 8 | 6, 13 | 1, 3, 3, 10 | 2, 6, 8 | $`(1/4+3/(2\sqrt2)+2)/8`$ |
| 1, 13 | 6, 8 | 1, 4, 7, 10 | 1, 9, 6 | $`(1/4+9/(2\sqrt2)+3)/16`$ |

For example, in the first row the matrix has rows $`(a,b),(b,a+b)`$ for uniform bits $a,b$. Every nonzero such matrix has determinant one. In the last row the four field values are independent, giving the full uniform matrix law. At bias $`27/64`$ the first row permits zero gap charge whereas the last row is bounded away from the requested bias at zero charge for large $h$ by (2). Thus (1) forces $`\Omega(g)`$ in the last layout. Sending both exterior summaries to the center achieves perfect bias at $`O(g+h^2)`$. The first layout costs $`\Theta(h^2)`$ by construction and the [large-dimension lower bound](i20-timing.md#overlapping-spans-and-large-dimensions).

At finite size even the exact matrix $M$ can miss information. In the first row take the quadratic extension modulo $`T^2+T+8`$ with center basis $`T,2T,4T,8T`$. Encode its coefficients in the low and high nibbles respectively for constant and linear terms. Use masks given by binary dot product. Masks 3 and 19 both give $`M=0`$ but yield $`r+p+q=4`$ and $`2`$ respectively. Their sharp biases are $`1/4`$ and $`1/2`$.

## Verification

Run `python3.13 -B metrics/information-dec20/i20-timing-blocks.py`. The [exact replay](i20-timing-blocks.py) checks 4,096 triples of two-by-two binary matrices, including all dependencies of the two center maps. It independently computes the signed Fourier tables in original coordinates, checking support cosets, flat magnitudes, orthogonality and multiplicity. It also tests field multiplication for nonzero products, the three rank laws and the finite exception.

[TimingBlocks.transform and errors](i20-timing-blocks.lean) prove vector-valued norm scaling given column orthogonality and the squared error combination. Use realification of the physical Hilbert space. The pinned Lean 4.19.0 replay at trust zero reports `propext`, `Classical.choice` and `Quot.sound` only.

```sh
p="$PWD/metrics/information-dec20/i20-timing-blocks.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The quantum arguments and asymptotics are handwritten. These are author checks. Independent review and priority are open. The result allows arbitrary internal collection within three blocks. It does not assert that several cheap cuts inside one exterior can be imposed simultaneously. No historical class obligation changes.
