# A scalar projection attains the two-bit capacity with maximal degree

**Author control.** On the even cube a single position per orientation of a raw bit can carry **two** identical scalar directions at once. One extra position per orientation of total parity extends this to the full cube. The endpoint coefficients necessarily reach the largest possible polynomial degree on the parity fiber. Thus [high rank modulo low degree (15)](mixing.md) is compatible with attaining the exact pairwise rank bound.

## Exact identity on every ordered pair

Let $x,y$ be arbitrary binary words of length $`n\ge2`$, and let $`\lambda_x=\sum_i \alpha_i x_i`$ with nonzero real $`\alpha_i`$ of distinct absolute values. The common target is $`(\lambda_x-\lambda_y)I_2`$. For bit $i$ and orientation $`x_i=\epsilon`$, $`y_i=1-\epsilon`$, fix $`\delta_i=(2\epsilon-1)\alpha_i`$ **on that position**. Define

```math
       p_i(z)=\prod_{j\ne i:\,z_j=1}
                        \frac{\delta_i+\alpha_j}{\delta_i-\alpha_j}.
```

The row at $x$ and column at $y$ for this position, respectively, are

```math
       p_i(x)[-\lambda_x+\delta_i,1],\qquad
       p_i(y)^{-1}[1,\lambda_y+\delta_i]^\top .                     \qquad (19)
```

They vanish outside their respective states. For the two parity positions use $`[-\lambda_x,1]`$ and $`-[1,\lambda_y]^\top`$, gated by the corresponding orientation. The same coefficient is used on every occurrence of a tuple. All quantities can be rational for rational labels. There is no bit length claim.

To see the cancellation take $`S=\{i:x_i\ne y_i\}`$, $`\delta_i=(x_i-y_i)\alpha_i`$ there, and $`z=\lambda_x-\lambda_y`$. The scale multiplying the matrix in (19) for $`i\in S`$ is

```math
 w_i=\frac{p_i(x)}{p_i(y)}
     =\prod_{j\in S\setminus\{i\}}\frac{\delta_i+\delta_j}{\delta_i-\delta_j}.
```

Use the elementary partial fraction identity

```math
 \prod_{i\in S}\frac{t+\delta_i}{t-\delta_i}
          =1+\sum_{i\in S}\frac{2\delta_i w_i}{t-\delta_i}.
```

Both sides have the same residues at their simple poles and the same limit at infinity. This is the classical one-row Schur $Q$ generating product, compare [Ivanov v1, Section 8 and Theorem 8.2](https://arxiv.org/pdf/math/0305419v1#page=15) with zero parameters. At zero and by the first two coefficients at infinity we get

```math
   \sum_i w_i=[|S|\text{ odd}],\qquad
   \sum_i\delta_i w_i=z,\qquad \sum_i\delta_i^2w_i=z^2 .
```

In the last equality the coefficient of $`t^{-2}`$ on the product side is $`2\sum_i\delta_i^2+4\sum_{i\lt j}\delta_i\delta_j`$. Expanding the outer products and substituting gives

```math
       \sum_{i\in S} w_i
          \begin{pmatrix}1\\[0pt]\lambda_y+\delta_i\end{pmatrix}
          \begin{pmatrix}-\lambda_x+\delta_i&1\end{pmatrix}
       = z I_2+[|S|\text{ odd}]
          \begin{pmatrix}1\\[0pt]\lambda_y\end{pmatrix}
          \begin{pmatrix}-\lambda_x&1\end{pmatrix}.                   \qquad (20)
```

The parity positions subtract exactly the last term. The empty difference is included.

## Sharpness and limitations

On either parity class alone no parity position is needed. On a two-bit difference the target has rank two, since the labels have distinct absolute values. Thus the number of channels cannot be increased using just one raw position per orientation. Moreover **every** solution on one parity using these permissions needs degree $`\lfloor n/2\rfloor`$ somewhere on **each** side when $`n\ge4`$. In fact the proof of (15) applies verbatim with $n$ cells, $a=b=1$ and $k=2$. Every virtual bit change of this affine target has rank two. At every column the dimension of the active row span modulo degree $`d\ge1`$ is at least $n-2d-1$, and likewise transposed. At $`d=\lfloor n/2\rfloor-1`$ this is positive. Conversely a character and its complement agree up to sign at fixed parity, so degree $`\lfloor n/2\rfloor`$ suffices for every function there.

In [the Hamming system (21)](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` take $`n=N=m^2`$. Restrict $X$ to $`u v^\top`$ and contract the output against $`y_0^\top`$ on the left. Choose dense $`u,y_0`$ with products $`y_{0,i}u_j`$ successive powers of two in row order. The scalar labels are exactly $`y_0^\top A u`$, with distinct weights. This test retains **all tuples and all pairs**. It measures only the selected right labels of that contraction.

* With the original odd maps and separate lists, take $L$ copies of (19) in each list restricted on both sides to the corresponding parity. This handles $2L$ right labels. The odd maps supply the true value on all opposite pairs.
* With pooled lists and freedom to change the odd decomposition, take $2L$ copies of (20) across both parities. Use $2L$ of the existing $2N$ positions per parity orientation for the subtractions, zeroing all other signed readings there. This handles $4L$ right labels. Keeping the original odd maps while also doing this would count the odd target twice.
* Both claims hold on either sample and under arbitrary resampling, with all numerical payments unchanged. Here $`4L\le m`$. They do not assume that any particular sampler produces the needed dense masks. The sampled readings and all residual readings are zero.

For a comparison at the larger multiplicity of [the earlier hidden test (25)](../even-directions/permissions.md) at `87638ddca4e5c667928d3f0b7d49285bab69d1ac`, replace its eleven or twelve matrix directions by scalar labels times $`I_N`$. On a given coset take for each label the signed sum of the same powers of two over its support, with signs from the coset representative. These sums are nonzero of distinct absolute values since the supports are disjoint and the largest power is greater than the sum of all smaller ones. The $`LK\ge N/2`$ copies in a **single** list suffice by (19), taking $`\lceil N/2\rceil`$ repetitions and dropping an unused channel if needed. Each bit inside the support changes with its label, possibly with reversed orientation. This is a simultaneous within-coset solution, since both endpoints can recover their own coset and representative. It can be used in each parity list, without sharing. The genuine shift matrices in that test cannot be transmitted at those multiplicities. Scalarizing first loses precisely this distinction.

The partial fraction calculation is classical. Its use here is to split the residues into separately permitted endpoint factors with finite multiplicity, and to price the odd correction. Priority for that application is open. [Rational checks](scalar.py) multiply the actual directed factors on 25,856 ordered pairs, including both parities and all ties. They also evaluate the two quotient ranks for each degree through $`\lfloor n/2\rfloor`$ on the even class at the all-zero endpoint. The construction is a finite structural control, with no computational claim for the all-price problem.
