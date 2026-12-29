# Simultaneous estimates from fixed perimeter samples

Given a perimeter of $N$ signed entries in $`[-1,1]`$ of total $q$, we need $h$ integer estimates of $`q/h`$. We care about their **sum of absolute errors**. A single graph proposal will only need one estimate at a time. The index of the estimate will be called a channel.

Let $`h=dT`$ with $`d,T`$ powers of two, $`d\ge2`$ and $`1\le T\le d`$. Pad the perimeter by zeros to a multiple $`N'`$ of $h$, writing $`u=N'/h`$. There is a deterministic family $`f_c`$ with

```math
\text{entries read for any one } f_c\ \le N'/T,\qquad
\sum_{c=0}^{h-1}\left| f_c-\frac qh\right|
\le h+2N'\sqrt{T/h}. \qquad (1)
```

The inequality holds for **every** vector of signed entries. There is no random seed to store or choose on an input.

## Construction

Use the field $K$ of size $d$ and the vector space $V$ of $`\log_2 T`$ bits. Let $`\pi:K\to V`$ take that many low coordinates in a fixed binary basis. All fibers have size $`d/T`$. Label the $h$ consecutive buckets of $u$ entries by $`(x,j)\in K\times V`$ in fixed binary order. Write $`z(x,j)`$ for a bucket sum. A channel index also decodes to $`(a,b)\in K\times V`$. Use

```math
g_{a,b}=\frac1d\sum_{x\in K} z\big(x,\pi(ax)+b\big),\qquad
f_{a,b}=\mathop{\mathrm{trunc}}\nolimits(g_{a,b}).
```

Here truncation is towards zero and addition in $V$ is bitwise XOR. One value uses exactly $d$ buckets, hence at most $`du=N'/T`$ actual entries. The channel index can use different field and vector lengths at different levels of a tree, keeping the same integer index throughout.

## Why the errors add slowly

Use the standard [affine pairwise independent family, Vadhan, Construction 3.23](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-Aug12.pdf#page=51) and the second moment idea of [Proposition 3.28 and Theorem 3.30](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-Aug12.pdf#page=55). Here the summands depend on the evaluation position. We give the calculation for all channels simultaneously.

For each $x$ let $`\mu_x`$ be the average of $`z(x,j)`$ over $`j\in V`$ and put $`w(x,y)=z(x,\pi(y))-\mu_x`$ for $`y\in K`$. The sum over $y$ is zero and $`|w|\le 2u`$. Write

```math
D(a,b')=\sum_{x\in K} w(x,ax+b') ,\qquad a,b'\in K .
```

For $`x\ne x'`$ the map $`(a,b')\mapsto(ax+b',ax'+b')`$ is bijective. Subtraction determines $a$ since $`x-x'`$ is nonzero, then the first coordinate determines $`b'`$. Thus each cross term of the square summed over $`a,b'`$ vanishes by centering. The $d$ diagonal terms each sum to at most $`d^2(2u)^2`$. Cauchy–Schwarz gives

```math
\sum_{a,b'}D(a,b')^2\le d^3(2u)^2,\qquad
\left(\sum_{a,b'}|D(a,b')|\right)^2\le d^5(2u)^2.
```

Now $`D(a,b')/d=g_{a,\pi(b')}-q/h`$ because $`d^{-1}\sum_x\mu_x=q/h`$. Each projected channel occurs $`d/T`$ times. After dividing and removing repetitions the bound on the sum of absolute errors is $`2u T\sqrt d=2N'\sqrt{T/h}`$. Truncation adds at most $h$, proving (1).

[Sampling.lean](Sampling.lean) proves injectivity, cross-term cancellation and the two moment inequalities over any finite field given centered rows with a common bound. The projection, repetition and truncation calculations above are separate.

## Fixed data and checks

A binary polynomial basis of degree $`\log_2 d`$ suffices. For instance take the first monic irreducible of that degree in binary order. One exists by the elementary finite field theorem. Trying all monic candidates and all monic divisors of positive degree up to half the candidate degree uses polynomial time in $d$. Products use polynomial multiplication followed by reduction in the chosen basis. These are size-dependent choices with no reads of the labelled layout. They can be generated uniformly even if no advice is provided.

Run `python3 -B samples.py` with assertions and Python 3.10 or later. The [finite check](samples.py) verifies sample sizes, pair multiplicities and the aggregate inequality by integer arithmetic, including inputs chosen to make a **specified** channel atypical. This is a bound on total error and permits an individual estimate to be poor.
