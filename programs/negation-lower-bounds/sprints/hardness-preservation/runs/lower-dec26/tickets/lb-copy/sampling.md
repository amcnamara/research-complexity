# Short certificates on the K3 seed

These are the distributional estimates for [the comparison argument](gates.md). The small-set closure follows [Cavalar, Kumar and Rossman, §2 of v2](https://arxiv.org/pdf/2012.03883v2#page=7) (CKR). We use the product sampling argument of [Nunley, v1, §3, p. 6](https://hexagonmath.org/pdf/2612.04373v1#page=6) and give details for the parameters here. The point of the extra sampling step below is to handle terms of order $`\sqrt m`$ even though the guaranteed independence is smaller by a logarithm.

## Parameters

Identify a bit vector with its support. Write $`h_m`$ for the [K3 seed](copies.md#cost-on-the-actual-seed), with $m$ prime, $`k=\Theta(\sqrt m)`$ and polynomial degree strictly less than $`c_0=\Theta(k/\log m)`$. All estimates hold for sufficiently large $m$ with these fixed conventions. Write $`\tau=k/m`$. Draw $Y$ as the set of the first $k$ evaluation values of a uniformly random polynomial in this family. For each $A$ of size at most $`c_0`$,

```math
\Pr[A\subseteq Y]\le\tau^{|A|}.
```

Indeed any $`r\le c_0`$ distinct evaluation positions give independent uniform values by interpolation. Assign the specified values to distinct positions and union bound. The expected number of equal pairs is $`\binom{k}{2}/m`$, so $`\Pr[h_m(Y)=0]\le(k-1)/m`$. Write $N$ for an independent product subset of the field, including each point with probability $`p=2^{1-H}`$. Choose a fixed integer $`H\ge2`$ large enough that $`\Pr[h_m(N)=1]\le m^{c_0}p^{k/2}\le 2^{-k}`$ by the union bound. The labels below approximate in one direction on each distribution. Neither distribution needs to be conditioned on its target answer.

Set

```math
\ell=\lceil\log_2 m\rceil,\qquad
w=\lfloor\eta k/\ell\rfloor,\qquad B=w\ell,\qquad
D=2^{16} B/p,\qquad L=\lfloor B/H\rfloor .
```

Take $`\eta\gt0`$ fixed and sufficiently small that $`1024w\le c_0`$ and $`D\tau\le 2^{-16}/H`$. This is possible since $`k^2/m=O(1)`$. Thus $`B=\Theta(k)`$, $`w=\Theta(k/\log m)`$ and $`L\ge B/(2H)`$.

## Product sampling

Call a law on sets spread with parameter $D$ if containment of each nonempty prescribed $r$-set has probability at most $`D^{-r}`$. A product set of density $`p/2`$ misses every member of the support of such a law on sets of size at most $`512w`$ with probability at most $`2^{-256B}`$. Here and below a hit means containing some member in full.

For the proof keep the original probability masses as labels. A surviving label carries a subset of its original set such that this subset together with the masks already used contains some original support member. At current size bound $u$ keep active mass at least $`1-2^{-u-1}`$. Take $`512B`$ independent product masks of density $`z=p/(1024B)`$. Their union is dominated by a product set of density $`p/2`$.

At $`u\gt0`$, try to reduce the size bound by one using a new mask $Z$. For a label carrying $T$, look for a current carried set $`T'\subseteq Z\cup T`$ with $`|T'\cap T|\lt u`$. Use $`T'\cap T`$ as the new set if possible. This preserves the invariant, including when the other label is later discarded. A loss requires $`|T|=u`$ and $T$ to be the unique distinct carried set contained in $`Z\cup T`$. For fixed $T$ the law of this union is dominated pointwise by $`z^{-u}`$ times the mask law. At any fixed image the possible lost labels have mass at most $`D^{-u}`$ by spread of the originals. So expected lost mass is at most $`(Dz)^{-u}=64^{-u}`$. With probability at least $`3/4`$ it is at most $`2^{-u-1}`$, permitting the reduction. Otherwise ignore this mask. At size zero we have a hit. With $a$ masks remaining the failure probability is at most $`4^u2^{-a}`$ by induction, using $`1/4`$ times the bound at unchanged size plus the full bound at reduced size for the next step. At $`u=512w`$ and $`a=512B`$ this gives the assertion.

## Longer terms with only partial spread

Suppose $T$ is a random set of size at most $L$ satisfying

```math
\Pr[A\subseteq T]\le(64\tau)^{|A|}
\quad\text{for } |A|\le r=512w .
\qquad (5)
```

Then $N$ hits its support with probability at least $`1-2^{-128B}`$. Take a first mask $Z$ of density $`p/2`$. Lose a label $T$ if no support member $`T'\subseteq Z\cup T`$ has $`|T'\cap T|\le r`$. Forcing $T$ into $Z$ costs a factor at most $`(2/p)^L\le2^B`$ in probability. At each fixed image choose any contained support member $`T'`$ if one exists. Every lost label mapping there contains at least $r$ of its elements. Its total possible mass is at most $`2^L(64\tau)^r`$ by (5) and a union bound. An image without a member contributes nothing. Thus

```math
\mathbb E_Z[\text{lost mass}]
\le 2^{B+L}(64\tau)^{512w}\le 2^{-160B}
```

since $`64\tau\le 2^{-\ell/3}`$ eventually. Except with probability at most $`2^{1-160B}`$, at least half the mass survives. For each surviving label keep one $`T'\cap T`$ as above. Conditional on this mask and normalized to mass one, the retained sets have size at most $r$ and spread parameter $D$ since $`2(64\tau)^j\le D^{-j}`$ for $`1\le j\le r`$. Apply product sampling with an independent second mask of density $`p/2`$. A hit of a retained set completes an original member. Domination of the union by $N$ proves the assertion.

## Closing and shortening a label

For an increasing bit $g$ on the $m$ inputs, start at $g$ and add the conjunction on $A$ by OR whenever $`|A|\le2w`$, the current bit is zero at $A$ and its probability of zero at $`N\cup A`$ is at most $`2^{-64B}`$. Iterate to stability, obtaining $C$. This is a proof device, with no circuit-size charge claimed for constructing it. Define

```math
a(X)=1\quad\Longleftrightarrow\quad
\exists A\subseteq X,\quad |A|\le w,\quad C(A)=1 .
```

On sets of size at most $w$, $`a=C`$. Each closure addition creates a false positive on $N$ with probability at most $`2^{-64B}`$ since whenever $`A\subseteq N`$ we have $`N=N\cup A`$. There are at most $`(m+1)^{2w}\le2^{4B}`$ additions. Thus $`\Pr[a(N)=1,g(N)=0]\le2^{-60B}`$. Constants and individual input wires are unchanged.

If $`|S|\le w/4`$ and $`a(S)=0`$, the number of inclusion-minimal extensions $U$ disjoint from $S$ with $`|U|=j`$ and $`a(S\cup U)=1`$ is at most $`(2D)^j`$ for $`1\le j\le w`$. Larger minimal extensions do not occur. To see this, first count minimal extensions for $C$ from any fixed base $`S'`$ of size at most $w$ with $`C(S')=0`$. If more than $`D^j`$ exist, take the uniform law on them and maximize

```math
D^{|A|}\Pr[A\subseteq U]
```

over subsets of size at most $j$ outside the base. The maximum is at least one and occurs at a proper subset of an extension, since a full extension scores less than one. Condition on containing $A$ and remove $A$. The remaining law has spread parameter $D$ by maximality. Product sampling now forces $`C(S'\cup A)=1`$ by closure, since $`|S'\cup A|\le2w`$. This contradicts minimality.

For $`|S|+j\le w`$ use the result directly. Otherwise a witnessing term for $`a(S\cup U)`$ contains all of $U$ by minimality. Its other elements form $`S'\subseteq S`$ with $`|S'|+j\le w`$. Then $U$ is minimal for $C$ over $`S'`$ by agreement on those small sets. There are at most $`2^{|S|}\le2^j`$ possible bases in this case. This accounts for shortening at a nonempty base.

## Conditioning on missed positives

If an event $E$ of probability greater than $`2^{-w/4}`$ on $Y$ has $`a(Y)=0`$, maximize

```math
(2\tau)^{-|S|}\Pr[S\subseteq Y\mid E]
```

over $`|S|\le c_0`$. The maximum is at least one and its value is at most $`2^{w/4-|S|}`$ by the evaluation bound. Thus $`|S|\lt w/4`$. For the law $`\mu`$ of $Y$ given $E$ and $`S\subseteq Y`$ we have $`a(S)=C(S)=0`$ and, by maximality,

```math
\Pr_\mu[A\subseteq Y\setminus S]\le (2\tau)^{|A|}\quad (|A|\le512w).
\qquad (6)
```

Two consequences will be used.

1. If on a fraction at least $`1/32`$ under $`\mu`$ there is $`T\subseteq Y\setminus S`$ of size at most $L$ with $`g(S\cup T)=1`$, choose one such $T$ per success and condition on success. Its law meets (5). Hence $`g(N\cup S)`$ is one except with probability at most $`2^{-128B}`$, contradicting closure at $S$.
2. For **any** other shortened label $`a_i`$ zero at $S$, let $`e_i(Y)`$ be zero on rejection and otherwise the minimum size of an extension in $`Y\setminus S`$ witnessing acceptance by $`a_i`$ over $S$. By the extension count and (6),

```math
\Pr_\mu[a_i(Y)=1]\le\mathbb E_\mu e_i(Y)
\le\sum_{j=1}^{w}j(4D\tau)^j\le 1/(256H).
\qquad (7)
```

The same fixed core $S$ works for every input label. No independence between these labels or their chosen extensions is used.
