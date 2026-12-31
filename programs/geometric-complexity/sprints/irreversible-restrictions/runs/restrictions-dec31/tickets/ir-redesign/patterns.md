# Three sign patterns that remain distinguishable modulo a small space

**[Signed obligation](../../../../../../OBLIGATIONS.md) · author lemma.** The application is to errors of *formal* gradients. Even when an inner circuit has been pruned incorrectly, fixing the first block of labels forces a rank-one shape on its cross coordinates. The second factor can be an arbitrary real vector. The lemma distinguishes three classes of first factors despite those arbitrary readings.

## Statement

Fix $`K=O(\log m)`$, $`K\ge1`$. Let $b$ be a multiple of 64, a sufficiently large constant times $`K+\log_2 m+1`$ rounded up. Put $`n=m-b`$. All claims are for sufficiently large $m$. Identify a binary word with $`(\sigma,v)\in\{-1,1\}^b\times\{0,1\}^n`$ by changing its first $b$ bits to signs. Write $`D(\sigma,v)=\sigma v^\top`$. In terms of the original correlation coordinates this is the **linear** reading

```math
\Phi(p_m(x))_{ij}=2x_i x_{b+j}-x_{b+j},\qquad 1\le i\le b,\quad 1\le j\le n .
```

For sign words put $`d_\pm(s,t)=\min(d_H(s,t),d_H(s,-t))`$. This is Hamming distance modulo a global flip and obeys the triangle inequality. For each sign center $z$, let $`z^*`$ flip exactly the first half of its entries. Partition the sign cube into three classes.

* $`\mathcal A`$ consists of words at distance $`d_\pm\le b/16`$ from $z$.
* $`\mathcal B`$ uses the same radius about $`z^*`$. The two centers have distance $`b/2`$.
* $`\mathcal C`$ is the complement.

Take **any** set $S$ of at least $`2^{m-K}`$ distinct binary words. Except for an $`O(m^{-4})`$ fraction of centers, the following works for **every** subspace $`L\subseteq\mathbb R^{b\times n}`$ of dimension at most $`2Km`$, even one chosen after the center.

1. Choose $`x_A,x_B\in S`$ in their respective classes so that, for $`i=A,B`$, the matrix $`D_i=D(x_i)`$ is outside $`L+\{\tau w^\top:w\in\mathbb R^n\}`$ for every sign pattern $`\tau`$ outside its class.
2. Put $`L'=L+\mathrm{span}\{D_A,D_B\}`$. There is $`x_C\in S`$ in $`\mathcal C`$ with

```math
D_C\notin L'+\{\alpha w^\top+\beta u^\top:w,u\in\mathbb R^n\}
\qquad(\alpha\in\mathcal A,\ \beta\in\mathcal B). \qquad (5)
```

In particular either alternative can be used alone. Part 2 works for any chosen two matrices adjoined to $L$. All three representatives can depend on the subspace. The exceptional set of centers depends only on $S$.

## What one matrix space can confuse

Call $`\sigma`$ heavy if there are at least $`2^{n-K-1}`$ suffixes with that pattern in $S$. The heavy set $W$ has density at least $`2^{-K-1}`$, since light patterns together contribute at most half the required size.

Apply the following argument to $L$ or $`L'`$, denoted here by $H$. For each source sign $`\sigma`$ and a list of one or two substitute signs $`\tau_i`$, let

```math
X=\left\{v\in\mathbb R^n:\exists w_i\in\mathbb R^n,\quad
\sigma v^\top-\sum_i \tau_i w_i^\top\in H\right\}.
```

This is a subspace. Use one fixed list length at a time. For a heavy pattern, all lists with $`\dim X\lt r=n-3b`$ together can account for at most $`2^{2b}2^r=2^{n-b}`$ suffixes. Indeed a $j$-dimensional subspace contains at most $`2^j`$ binary vectors by projection onto independent coordinates. So a heavy source that has no list of the unwanted type with $`\dim X\ge r`$ has a suffix resisting every unwanted list.

There is a single subspace $`U\subseteq\mathbb R^b`$ of dimension at most $`12K`$ such that

```math
\dim X\ge r\quad\Longrightarrow\quad
\sigma\in U+\mathrm{span}\{\tau_i\}. \qquad (6)
```

Start $U$ at zero. While (6) fails, adjoin that source and its substitutes. Each step increases by at least $r$ the dimension of the part of $H$ with every column in $U$. To see this, take a linear functional vanishing on the old $U$ and all the substitutes, equal to one on the source. After the enlargement its action on the columns maps the new part onto a space containing $X$, while killing the old part. Rank-nullity gives the increase. Hence at most $`(2Km+2)/r`$ steps occur, adding at most three dimensions each. This proves (6). [Block.lean](Block.lean), `newColumns`, checks the rank payment. Take the space killed by the functional to contain the old columns and both substitutes. The formal statement allows any replacement columns in that space.

## One substitute under biased signs

Let $`d=\dim U`$. For a product law on sign words in which each atom of each **coordinate** has probability at most $`63/64`$, the probability that (6) allows a single substitute with $`d_\pm(\sigma,\tau)\ge b/32`$ is at most

```math
(2^d+4^{d+1}b+3^d)(63/64)^{b/32}. \qquad (7)
```

Indeed write $`\sigma-\lambda\tau\in U`$. Choose $d$ coordinates $J$ injective on $U$, so the remaining entries are given by linear functionals $`R_j`$ of the entries on $J$.

* There are at most $`2^d`$ choices if $`\sigma\in U`$. This includes $`\lambda=0`$.
* For $`\lambda\notin\{0,1,-1\}`$ and $`\sigma\notin U`$, fix both sign lists on $J$. Some coordinate $j$ has $`\sigma_j\ne R_j(\sigma_J)`$. Its two signs fix $`\lambda`$ uniquely by the equation $`\sigma_j-R_j(\sigma_J)=\lambda(\tau_j-R_j(\tau_J))`$. Now $`a-\lambda b'`$ distinguishes all four pairs of signs $`(a,b')`$. Every remaining entry of both words follows. This gives at most $`4^{d+1}b`$ source words.
* For $`\lambda=\pm1`$, the vector in $U$ has entries in $`\{0,2,-2\}`$, hence at most $`3^d`$ possibilities. It fixes the source signs on its support of size at least $`b/32`$.

The union bound gives (7), uniformly in $U$.

## Good centers

Let $`\mu_z`$ flip each bit of $z$ independently with probability $`1/64`$. Set $`f(z)=\mu_z(W)`$ and $`a=b/16384`$. For all but an $`O(m^{-4})`$ fraction of uniform centers both $`f(z)`$ and $`f(z^*)`$ are at least $`e^{-3a}`$.

Here are details to fix the tail sizes. For a function of independent bits changing by at most $h$ per bit, either tail at distance $s$ from the mean is at most $`\exp(-2s^2/(bh^2))`$. Indeed successive conditional expectation differences have conditional mean zero and range length at most $h$. Their conditional log moment generating functions start with value and derivative zero, and the second derivative is a tilted variance at most $`h^2/4`$ by comparison to the interval midpoint. Iterate the resulting exponential bounds and use Markov's inequality at $`4s/(bh^2)`$, also for the negative function.

Averaging $f$ gives the density of $W$, so $`f\ge2^{-K-2}`$ with probability at least $`2^{-K-2}`$. One flip of the center changes $`\ln f`$ by at most $`\ln 63`$ by likelihood ratios. Choose the constant in $b$ so $`a\ge(K+2)\ln 2`$ and $`\exp(-2a^2/(b(\ln 63)^2))\lt 2^{-K-2}m^{-4}`$. The upper tail then implies $`\mathbb E\ln f\ge-2a`$, and the lower tail proves the assertion. Flipping half the center preserves uniformity.

Under $`\mu_z`$ the probability of $`d_H(\sigma,z)\ge b/32`$ is at most $`e^{-b/2048}`$ by the same tail bound. Also $`(63/64)^{b/32}\le e^{-b/2048}`$. For a sufficiently large constant in $b$, (7) plus the distance tail is smaller than $`e^{-3a}`$, since $`d\le12K`$. Thus there is a heavy $`\sigma`$ at Hamming distance strictly less than $`b/32`$ from $z$ for which every substitute allowed by (6) has $`d_\pm(\sigma,\tau)\lt b/32`$. Such a substitute stays in $`\mathcal A`$. Choose a resisting suffix as above. Repeat at $`z^*`$ for $`\mathcal B`$. No union bound over subspaces was used.

## Two substitutes for the last word

Apply (6) anew to $`L'`$ and pairs. Each cap contains at most $`2\cdot 2^{3b/8}`$ words. Indeed weighting the sum of binomial coefficients through $`b/16`$ by powers of $`1/15`$ gives an upper bound $`15^{b/16}(16/15)^b\lt2^{3b/8}`$ per ordinary ball. For each pair, $`U+\mathrm{span}\{\alpha,\beta\}`$ contains at most $`2^{12K+2}`$ sign patterns. The union therefore has size at most $`2^{3b/4+12K+4}\lt2^{b-K-1}`$. Some heavy source avoids the union, hence also avoids both caps. Its resisting suffix gives (5).

The repeated dimension payment and the counting, including the biased signs used to prove existence, concern a fixed finite set. The computing graph itself uses no randomness.
