# Uniform control of every small projection

Use [the distribution and dimensions in the construction](construction.md#blocks-and-incidence). For every fixed $`a\gt0`$ and any pattern prescribing $`l\le ak`$ bits we prove

```math
\Pr_\mu[\text{pattern}]\le C_a 2^{-l}. \qquad (10)
```

The central issue is that a pattern can reach many more than a constant number of blocks. Even a constant likelihood loss per block would not suffice. All likelihood ratios below divide by the fair probability on the specified bits.

## A count estimate

For a fair block of even length $m$, condition on total count $`m/2+d`$, with $`|d|\le\sqrt m/8`$. For a pattern of $`1\le l\le m/2`$ bits let $u$ be its number of ones minus its number of zeros. The ratio is at most

```math
\exp\left(C l/m - u^2/(2m)+ 2du/m\right). \qquad (11)
```

Here $C$ is absolute. For $`l=0`$ use ratio one. To prove it write $`p_N(x)`$ for the fair mass of count $`N/2+x`$ on $N$ bits, zero off its range. Write $`c_N`$ for its maximum. The ratio in question equals $`p_{m-l}(d-u/2)/p_m(d)`$ by conditioning. On the positive side the log ratio of consecutive masses at deviations $`y+1,y`$ is

```math
\ln\frac{1-z}{1+z},\qquad z=\frac{2y+1}{N+1}.
```

It is at most $`-2z`$, and at least $`-2z-O(z^3)`$ for $`z\le1/2`$. Sum from deviation zero or one half and use symmetry. Thus

```math
p_N(x)\le c_N\exp\left(-2(x^2-1/4)/(N+1)\right),
\qquad
p_m(d)\ge c_m\exp\left(-2d^2/m-O(1/m)\right).
```

The lower error uses $`\sum z^3=O(d^4/m^3)=O(1/m)`$ on the indicated range. The central atom ratio $`c_{m-l}/c_m`$ is at most $`(m+1)/(m-l+1)`$ by successive binomial ratios $`c_{i-1}/c_i\le (i+1)/i`$. With $`m-l+1\le m`$, the squared term in the numerator contributes at most $`-2(d-u/2)^2/m+O(1/m)`$ in the exponent. Expand to obtain (11).

Each interval used for a left or a vertex block has fair mass bounded below by a positive constant independent of $s$. Indeed its length is at least a fixed multiple of the square root of the block size, all its deviations are in the range of (11), and $`c_m=\Theta(1/\sqrt m)`$. For more than half a block prescribed, bounding the ratio by the reciprocal interval mass costs at most $`\exp(C l/m)`$ with a larger fixed $C$.

## Left blocks and the two blocks at a vertex

For a left block the deviation has symmetric sign and magnitude at most $`\sqrt b/8`$. At a fixed magnitude the mean of the last exponential factor of (11) is $`\cosh(2du/b)\le\exp(2d^2u^2/b^2)`$. This is absorbed by $`\exp(-u^2/(2b))`$. Including large patterns as above, the left likelihood is at most $`\exp(C l_{\rm left}/b)`$ for a total of $`l_{\rm left}`$ queries there.

At each vertex $v$ let $`R_v(z)`$ be the pattern ratio on its two blocks given $`Z_v=z`$. For $`l_v`$ prescribed bits across those two blocks,

```math
\left(\mathbb E_{z=\pm1} R_v(z)^2\right)^{1/2}
\le \exp(C l_v/n). \qquad (12)
```

For $`l_v\gt n/2`$ use the reciprocal of the product of the two interval masses. Otherwise let $`u_+,u_-`$ be the imbalances, zero on an untouched block. Condition further on the two deviation magnitudes $`d_+,d_-`$. Their law is independent of $z$ by symmetry. Multiply (11) on the two independent blocks to bound the conditional ratio by

```math
\exp\left(C l_v/n - U/(2n)+ z W\right),\qquad
U=u_+^2+u_-^2,\qquad W=2(d_+u_+-d_-u_-)/n .
```

Here $`W^2\le U/(8n)`$ by Cauchy and the band sizes. The root mean square of $`e^{z W}`$ is at most $`e^{W^2}`$ since $`\cosh(2W)\le e^{2W^2}`$. This proves (12) at fixed magnitudes. Averaging preserves it by convexity of the squared norm.

## Conditioning on a small set of sign products

Let $I$ contain at most $`L=\lfloor s^{7/4}\rfloor`$ rows. Prescribe any signs $`\eta_e`$ for $`H_e`$ on $I$. This event has probability $`2^{-|I|}`$. Moreover, the vertices can be partitioned into two colors such that **within each color separately**, all vertex signs remain independent and fair under that conditioning.

To prove it, repeatedly delete a row with two vertices occurring there alone among remaining rows. This is possible by (6) of [the construction](construction.md#blocks-and-incidence). Give those two vertices different colors. They never appear again, so colors are consistent. Complete unused colors arbitrarily. Every nonempty subset of rows of $I$ has an earliest deleted row whose two selected vertices occur only once in that subset. Consequently every nonempty product of the row signs uses a sign of each color to an odd power. Even after fixing the entire first color, every such product has mean zero over the second color. Expand

```math
\prod_{e\in I} (1+\eta_e H_e)
=2^{|I|}\mathbf1\{\forall e\in I,\ H_e=\eta_e\}.
```

Its average is one under every fixing of the first color, and equally under every fixing of the second. This proves both assertions, including consistency of the prescribed signs.

Thus by Cauchy between the products in the two colors and by (12),

```math
\mathbb E\left[\prod_v R_v(Z_v)\ \middle|\space
   H_e=\eta_e\ (e\in I)\right]
\le \prod_v \left(\mathbb E R_v(Z_v)^2\right)^{1/2}
\le \exp\left(C\sum_v l_v/n\right). \qquad (13)
```

No conditional independence between the colors is asserted. For empty $I$ the same bound holds.

## Many partial majority observations

Fix all the left bits for now. In particular the signs $`\sigma_e`$ in (9) are fixed. For the $s$-bit majority block of row $e$ let $`m_e`$ bits be prescribed. Let $`a_e`$ be the conditional mean of its majority sign under the **fair** law given this pattern. The likelihood ratio when conditioned as in (9) is exactly

```math
1+\sigma_e a_e H_e,\qquad
|a_e|\le\min(1,C m_e/\sqrt s).
```

The identity uses the two equal prior majority probabilities, since $s$ is odd. For the bound couple by overwriting the prescribed bits in a fair sample. A change of majority requires the original count within $`m_e`$ of the majority cut, and the largest layer has mass $`O(1/\sqrt s)`$.

Select rows independently into a random set $I$ with probabilities $`|a_e|`$. Use $`\eta_e`$ equal to the sign of $`\sigma_e a_e`$ for every selected row. Thus the product of all the majority likelihoods equals

```math
\mathbb E_I\prod_{e\in I}(1+\eta_e H_e).
```

In taking the expectation over the vertex signs, multiply this by $`\prod_v R_v(Z_v)`$. For $`|I|\le L`$ the factor $`2^{|I|}`$ exactly cancels the probability of the sign constraints, so (13) applies. For larger $I$ use $`2^{|I|}`$ as an upper bound on the product and apply (13) for the empty set. This tail is harmless because

```math
\begin{aligned}
\sum_e |a_e| &\le C ak/\sqrt s=O_a(s^{3/2}),\\[0pt]
\mathbb E_I[2^{|I|}\mathbf1\{|I|\gt L\}]
&\le 2^{-L}\mathbb E_I[4^{|I|}]
\le 2^{-L}\exp\left(3\sum_e|a_e|\right)=o(1).
\end{aligned}
```

We obtain a ratio at most $`(1+o(1))\exp(Cak/n)`$ on all non-left prescribed bits, uniformly even given the entire left word. Integrate over the left bits consistent with the left pattern and apply their likelihood bound. Since $`k/n`$ and $`k/b`$ are bounded by fixed constants, this proves (10). No word-dependent choice of the observed set is needed for the estimate. An adaptive path applies it to its own fixed set.

[Phases.lean](Phases.lean) proves the simultaneous two-coloring from the deletion hypothesis, the numerical slack in the squared tilt, the finite Cauchy step from two second moments, and the nonnegative sum comparison used in (5). The distribution, binomial bounds, sign averaging, selection of rows and circuit verification above are hand arguments.
