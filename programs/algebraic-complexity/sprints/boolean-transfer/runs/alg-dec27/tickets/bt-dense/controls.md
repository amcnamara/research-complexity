# What the label price buys

In [the charge lemma](charge.md), a nonnegative table is a sum of unary products and the price of a list is the sum of the individual maxima. The charge $\kappa$ is the infimum of such prices. Here are controls on mean-one densities. A marginal averages unsampled bits uniformly. These calculations separate the price of a particular expansion, the minimum possible charge and the law of a selected label.

## Positive background and a spike

On $b$ bits take $`f=(1-p)+p2^b1_{\{0^b\}}`$ for $`0\lt p\lt1`$. The two labels have probabilities $`1-p,p`$ and peaks $`1,2^b`$. For any set of $a$ positions the projected charge is exactly

```math
1-p+p2^a .
```

The same two terms attain this price and the marginal at all zeroes equals it. If $`p=1-2^{-b}`$, the background is tiny but no pin need kill the table. If $`p=2^{-b}`$ the full density is below two yet one label still peaks at $`2^b`$. Excluding that label would change the output. Its contribution is $`p2^a`$. Given all sampled bits are zero under the mixture law, its posterior probability is $`p2^a/(1-p+p2^a)`$, which can be much higher than the prior. The proof chooses labels by their **data means before observing any data values**.

## Rare forbidden words with unbiased bits

For $`b\ge2`$ let $`d=1-2^{1-b}`$ and $`f=1_{\{x\notin\{0^b,1^b\}\}}/d`$. This density has maximum $`1/d`$ and every one-bit marginal is uniform. For $`1\le a\le b`$ and $`t=2^{a-b}`$ the joint marginal is

```math
f_a(x)=\frac{1-t+t1_{\{x\notin\{0^a,1^a\}\}}}{d}.
```

Enumerate the first bit and the location of the first different bit. This partitions the nonconstant words into $`2(a-1)`$ cylinders, so the price is at most $`(1-t+2(a-1)t)/d`$. It gives a short mixture on the full cube too. A joint marginal is not determined by the singletons.

For two bits the exact minimum charge is $`1+3\beta`$ with $`\beta=1/(2^{b-1}-1)`$. Indeed $`f_2=1-\beta+2\beta1_{\{x_1\ne x_2\}}`$ attains this cost by two point indicators and a constant. In signs the coefficient of $`z_1z_2`$ is $`-\beta`$. Any nonzero unary product of mean $p$ can be written as $`p(1+u z_1)(1+v z_2)`$, with $`|u|,|v|\le1`$. Its maximum is at least $`p(1+3|uv|)`$. Summing and using the triangle inequality gives the matching lower bound.

## A label can be irrelevant

Represent the constant one on $b$ bits by choosing a uniform word on a fixed set of $k$ bits and using the associated point indicator times $`2^k`$. A marginal with $j$ hits there has charge one, but keeping the label pays $`2^j`$. For a uniform sample of $a$ positions the expected list price is

```math
\binom ba^{-1}\sum_j\binom kj\binom{b-k}{a-j}2^j .
```

For $`(b,k,a)=(12,3,5)`$ this is $`11/4`$. Formula (A) bounds an explicit list. No equality between its price and the optimal marginal charge is required.

## An inadmissible conditioning step

Use four data locations in halves of size two. Roles have independent addresses $`a,b,c`$ in $`\{0,1,2,3\}`$. The left factor reads $c$ and the right reads $`a,b`$. At a factor write $x$ for its first local raw word and $y$ for its last, including the case $`x=y`$. Include the following labels.

| Density on the pair | Weight |
|---|---|
| Constant one | $`1/4`$ |
| Point density four at $`(x\bmod 2,\lfloor y/2\rfloor)`$ | $`(x+1)/32`$ |
| Density $`3/2`$ on equal bits and $`1/2`$ on unequal bits | $`1/8`$ |

The factor is their weighted sum and is at most one. The unused probability belongs to a dummy with constant density one for the cost bound alone. Retain the left factor, reveal $`c=0`$ and fix its uniform, nondummy label. First remove the injection condition, as in (E). Now impose a cutoff of two on the product of the two label peaks. This excludes the point label at the right. Its complement has probability $`1-(a+1)/32`$, hence the conditional probability of $`a=0`$ becomes $`31/118`$. Ignoring the right label in the cutoff restores $`1/4`$. This is why one must relax the full cutoff to the retained one in the upper bound before using the unread bits. Conditioning on an actual draw from the product density could also tilt the law by the local means.

[mixtures.py](mixtures.py) performs these comparisons with rational arithmetic. It checks 104 spike projections, 88 posterior increases, 2,024 entries of the forbidden-pattern marginals and the exact hypergeometric price. It enumerates 1,024 address and label tuples including collisions, 216 nondummy price comparisons, and reconstructs the coefficients after averaging for each of the 24 injections. This small exposure example tests the conditional laws. It is below the size and selector thresholds of the asymptotic application.
