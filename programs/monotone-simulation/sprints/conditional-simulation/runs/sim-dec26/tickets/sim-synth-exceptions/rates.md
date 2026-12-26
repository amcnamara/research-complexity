# The exceptional count at a central weight

Use the [finite projection and gate model](projection.md). Write $`N=\binom v2`$ and $`k=\lceil v/2\rceil`$. At weight $w$ put $`p=w/N`$ and let $`Y_w`$ be the number of labelled words containing a $k$-clique. All logs are binary except for $`\ln`$. The count, the sufficient premise and the sharpness controls here concern **native** lengths.

```math
K=\binom k2,\qquad H(x)=-x\log x-(1-x)\log(1-x),\qquad
I(p)=\frac34 H\left(\frac{4p-1}{3}\right).
\qquad (7)
```

## Sufficient premise

Let $`u_0=a_0+z`$ be the order of the compatibility graph before adding singletons. There are absolute constants $`\alpha_0\gt0`$ and $`B\gt0`$ such that for all large $v$, all $`u_0\le\alpha_0 v`$, and **any** list of distinct central weights $`N/3\le w_i\le 2N/3`$, the projection works whenever $`d\le r+1`$ and

```math
E_i\le Y_{w_i}\,2^{-B(u_0+1)v}\qquad\text{for every }i .
\qquad (8)
```

Here and below the requested source band must fit in $`[0,r]`$. In particular, given any fixed $`\delta\gt0`$, one may use a sufficiently small **constant** fraction $`u_0\le\alpha_\delta v`$ and allow

```math
E_i\le 2^{N(I(w_i/N)-\delta)} .
\qquad (9)
```

Thus an arbitrary increasing $r$-bit source of ordinary size $s$ with $`4s+2r+2\le\alpha_\delta v`$ qualifies. Each interval of $d$ source weights gets one exact positive circuit of size (6) under the guard, bias and span conditions (5). Its choices can depend on the interval. The signed projection conclusion also applies. The proof needs a common excluded set on each weight before drawing coins. It gives no guarantee for draw-dependent holes with only a bound on their cardinalities.

## Uniform estimates and proof

In (1)–(4) take the variable placement row and $h=b$. Uniformly over the list,

```math
J=3N/4+O((u_0+1)v),\qquad
t_i=w_i-N/4+O((u_0+1)v).
\qquad (10)
```

Indeed $`C+\ell+i`$ lies between $`\binom b2`$ and $`\binom c2`$, with $`b=k-a_0`$ and $`c=k+z`$. The upper bound includes all data positions, even if $r$ exceeds $v$. Thus $`t_i/J`$ differs from $`(4p_i-1)/3\in[1/9,5/9]`$ by $`O((u_0+1)/v)`$, where $`p_i=w_i/N`$. Taking $`\alpha_0`$ small puts the ratios in $`[1/16,2/3]`$, so (2) holds. By the bounded derivative of entropy there,

```math
\log\binom J{t_i}=NI(p_i)+O((u_0+1)v).
\qquad (11)
```

The binomial estimate loses at most $`\log(J+1)`$ bits from $`JH(t_i/J)`$. In $J$ independent trials with mean count $`t_i`$, the probability of exactly that count is a mode and lies between $`1/(J+1)`$ and one.

Safety costs a vanishing fraction. In (3) $`m_u\ge u(b-1)/2\ge uv/5`$ eventually and the probability factor is at most $`(2/3)^{m_u}`$ by sampling without replacement. For $`u\ge32`$ bound the two counts together by $`2^v`$. For $`1\le u\lt32`$ use

```math
\binom{v-c}{u}\binom c{b-u}
\le v^u\binom v{u_0+u}
\le v^u 2^{v H(2\alpha_0)} .
```

Choose $`\alpha_0`$ also small enough that $`H(2\alpha_0)\lt\log(3/2)/10`$. This proves $`P_b\le 2^{-\Omega(v)}`$, including the empty initial graph. This last case counts yes words. Put a clique on a specified $k$-set and choose the rest of the $w$ edges freely. Except on the danger event that clique is unique. Counting the unique cases below and all marked cliques above gives

```math
(1-2^{-\Omega(v)})\binom vk\binom{N-K}{w-K}
\le Y_w\le\binom vk\binom{N-K}{w-K},\qquad
\log Y_w=NI(p)+O(v).
\qquad (12)
```

By (11)–(12) the loss in going from $`\log Y_{w_i}`$ to $`\log(L\binom J{t_i})`$ is at most $`B_0(u_0+1)v`$ for some absolute $`B_0`$. Taking $`B\ge B_0+1`$ in (8) leaves the second term in (4) at most $`N(N+1)2^{-v}`$, since $`m\le N`$. This proves (8). To obtain (9), reduce $`\alpha_\delta`$ so that $`B(\alpha_\delta v+1)v+O(v)\le\delta N`$ eventually. Equivalently any gap in bits dominating $`(u_0+1)v`$ suffices. The deterministic grouping in the projection note gives the same leading rate for sublinear cores but would add $`O(v^{3/2})`$ to this loss.

## Which rate is sharp?

The constant zero circuit has $`\mu=0`$, $`\gamma=1`$ and fails on exactly $`Y_w`$ words of each layer. Thus a fixed increase above $I$ in (9), replacing $`-\delta`$ by $`+\delta`$, admits a vacuous law at every width. Even the first-order expression with an unspecified $`o(N)`$ in the exponent can admit it. For transfers contradicted by sparse matching on superlogarithmically many layers this is an actual failure. For logarithmic widths this observation alone cannot decide the conclusion.

If one common absolute rate is required for the entire middle third, the minimum is $`I(1/3)=3H(1/9)/4`$, about $0.37744$. The maximum occurs at $`p=5/8`$. For a fraction of a layer, put $`D(p)=H(p)-I(p)`$. The sufficient bound with a fixed gap becomes a fraction at most $`2^{-N(D(p)+\delta)}`$. The constant zero law errs on a fraction $`2^{-ND(p)+O(v)}`$. Here $`D'(p)=\log((p-1/4)/p)\lt0`$, so the largest required decay exponent is also at $`p=1/3`$. For both worst-case comparisons one can take $`\lceil(\log N)^2\rceil`$ consecutive weights starting at $`\lceil N/3\rceil`$. The rates there converge uniformly to their endpoint values. A single atypical weight in an otherwise good long list can simply be discarded, so no converse is asserted separately for each weight of a given list.
