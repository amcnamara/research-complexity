# Which single bits can still matter after adding a mask?

For an increasing Boolean function $g$ on $m$ positions put $`X+j=X\cup\{j\}`$. Couple masks $`R_v`$ at densities $v$ by independent uniform arrivals on $`[0,1]`$ at each position, including an arrival by time $v$. Fix constants

```math
0\lt u\lt v\le z^2\lt z\lt1,\qquad q=\Pr[g(R_z)=1].
```

A position can help a sparse positive beat a larger background if it suffices to turn $g$ on at $`R_u`$ while $`R_v`$ by itself still fails. We need a bound on the **number** of such positions, with error proportional to $q$ even for rare edge functions. We also need a way of restoring the edge when the same position is unavailable.

## Two conclusions

Given any $`\epsilon\gt0`$ there exist constants $`\alpha\gt0`$ and $`C\ge1`$, independent of $`m,g`$, and a deterministic set $`D_g`$ of size at most $C$, empty if $`q\lt\alpha`$, such that

```math
\mathbb E\left[{\bf1}_{g(R_v)=0}
\left|\{j\notin D_g:g(R_u+j)=1\}\right|\right]\le\epsilon q . \qquad (6)
```

After fixing these sets choose any $`\eta,\rho\in(0,1)`$. Call $`j\in D_g`$ strong when

```math
\Pr[g(R_v+j)=1]\ge1-\eta . \qquad (7)
```

For every other $`j\in D_g`$ there is a deterministic set $`L_{gj}`$ excluding $j$, of size bounded solely in terms of the fixed densities and $`\eta,\rho`$, with

```math
\Pr[g((R_u\setminus L_{gj})+j)=1]\le\rho . \qquad (8)
```

In particular $C$ is independent of the desired accuracy in (7) and (8). There is no assumption on circuit size in (6)–(8). We give the proof to specify exactly where a product distribution is needed.

## An intermediate density

On any fixed open interval $`(a,b)`$ of densities and at any fixed error $`\xi\gt0`$, there is a density $`s\in(a,b)`$ at which $`g(R_s)`$ agrees up to probability $`\xi`$ with a Boolean function $J$ of a bounded set $D$ of coordinates of $`R_s`$. The bound depends only on $`b-a`$ and $`\xi`$. The density may depend on the function.

Indeed, write $`\mu(s)=\Pr[g(R_s)=1]`$. Differentiating the multilinear expectation in each bias and then setting all biases equal gives

```math
\mu'(s)=\sum_j\Pr[g(R_s+j)\ne g(R_s\setminus\{j\})].
```

This is the increasing case of [Margulis–Russo, in O'Donnell, §8.4 (8.9)](https://arxiv.org/pdf/2105.10386v1#page=225), written in pivotal probabilities. The integral is at most one. By continuity take a dyadic $s$ inside with $`\mu'(s)\le 2/(b-a)`$. Generate each bit by comparing a separate uniform binary fraction of the required finite precision with $s$. In one comparison flipping digit $r$ can change the result only if the preceding $`r-1`$ digits match the threshold prefix, with probability at most $`2^{1-r}`$. This event is independent of the other blocks which determine whether the original bit is pivotal. Thus the total influence on the unbiased cube is at most $`2\mu'(s)`$.

By [Friedgut's junta theorem, in O'Donnell, §9.6, Theorem 9.28 and its consequence](https://arxiv.org/pdf/2105.10386v1#page=268), the expanded function is within error $`\xi`$ of a Boolean function on a bounded number of digits. Only the dependence on the influence bound and error is used. Take $D$ to consist of their blocks. Conditioned on the comparison outcomes on $D$, the digits of these blocks give no further information on $g$, by independence of the other blocks. The more likely value of $g$ for each such outcome thus gives the required $J$. Constants cause no difficulty.

## Outside the bounded set

Use the intermediate density lemma on the middle third of $`(u,v)`$. Write $`d=(v-u)/3`$ and

```math
H=\{j\notin D:g(R_u+j)=1\},\qquad h_0=|H|.
```

On $`g(R_u)=0`$ all these positions are absent. Given $`R_u`$ and the bits of $`R_s`$ on $D$, every absent position outside $D$ enters by $s$ independently with probability $`(s-u)/(1-u)\ge d`$. If $`h_0\gt0`$, the conditional probability of $`g(R_s)=1`$ is at least $d$. This also holds when $`g(R_u)=1`$.

When $`J=0`$ and $`h_0\gt0`$ the conditional probability of a disagreement is therefore at least $d$. When $`J=1`$ and $`g(R_v)=0`$ there is already a disagreement at $s$. Hence

```math
\Pr[h_0\gt0,\ g(R_v)=0]\le \xi/d+\xi .
```

To convert to an expectation, given $`R_u`$ with $`g(R_u)=0`$ the probability of $`g(R_v)=0`$ is at most $`(1-d)^{h_0}`$ since none of $H$ may enter. For any integer $`M\ge1`$ the expectation in (6) with $`D_g=D`$ is therefore at most

```math
M(\xi/d+\xi)+\sup_{t\gt M}t(1-d)^t. \qquad (9)
```

For small $q$ use instead $`D=\varnothing`$ and $`s=(u+v)/2`$. In this case $`\Pr[h_0\gt0]\le\mu(s)/d\le q^2/d`$, using the intersection of two independent density-$`z`$ masks. The same conditional tail bound gives an expectation at most

```math
(q^2/d)\sup_{t\ge1}t(1-d)^t .
```

Choose $`\alpha\in(0,1)`$ small enough for this to be at most $`\epsilon q`$ when $`q\lt\alpha`$. For $`q\ge\alpha`$ choose $M$ large and then $`\xi`$ small to make (9) at most $`\epsilon\alpha`$. The corresponding bound on $`|D|`$ gives $C$. This proves (6).

## Within the bounded set

For $`j\in D_g`$ failing (7), apply the intermediate density lemma to $`f(X)=g(X+j)`$ on the other positions in $`(u,v)`$. Use error $`\xi'\lt\eta/2`$ so small that $`\xi'/(\eta-\xi')\le\rho`$. At the resulting density $`s'`$ let $`J'`$ depend on $`L_{gj}`$. By monotonicity, $`\Pr[f(R_{s'})=0]\gt\eta`$, so $`\Pr[J'=0]\ge\eta-\xi'`$. The event $`f(R_{s'}\setminus L_{gj})=1`$ is independent of $`J'`$ and forces $`f(R_{s'})=1`$. Consequently its probability times $`\eta-\xi'`$ is at most $`\xi'`$. Decreasing the density to $u$ proves (8).

The two uses of approximation serve different purposes. Outside the first set one controls a count averaged over the two masks. Inside it one either gets a substitute with high success probability or can suppress a bit's usefulness by excluding a fixed finite set of companions. Neither conclusion asserts a pointwise approximation of the whole graph on sparse inputs.
