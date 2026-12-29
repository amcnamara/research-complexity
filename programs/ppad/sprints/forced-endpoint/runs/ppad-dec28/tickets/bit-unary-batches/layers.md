# A unary instance with a cycle of address dependencies

A hidden address cycle here describes dependencies between coordinates of a Boolean string. The **vertex graph** in the [endpoint problem](../../../../../../CONTROL.md) will have only paths of length at most three and isolated vertices.

## Layout and observations

Let $C$ have $n$ elements, with one fixed $`o\in C`$. Take nonempty finite sets $A,B$, and $`Z=C\times\{0,1\}`$. Give each $`i\in C`$ a bit $`\sigma_i`$. Exactly one label $`(i,\sigma_i)`$ over $i$ is live. Write $`\ell_z`$ for the live indicator and $`\delta(z)`$ for its first index if live, or $`\bot`$ otherwise. The remaining parameters are arbitrary functions

```math
C\xrightarrow{\gamma} B\xrightarrow{\beta} A\xrightarrow{\alpha} Z.
```

Write $`h=\delta\alpha\beta\gamma`$ with composition from right to left. Use the following two promises on $h$.

* **Intact.** It is a permutation consisting of a single cycle on all $n$ indices.
* **Broken.** It agrees with such a permutation except that one value is $`\bot`$.

Use the bits $c,d$ and the blocks $`x_z`$ for $`z\in Z`$, $`r_i`$ for $`i\in C`$, $`t_a`$ for $`a\in A`$, $`w_b`$ for $`b\in B`$ and $`y_z`$ for $`z\in Z`$. The first bit $c$ is the colour. The width is $`m=2+5n+|A|+|B|`$. Let $`L_z(f)`$ mean the wire $f$ if $z$ is live and the wire $d$ otherwise. Set $`r_{\bot}=d`$. The maps on **all** strings are

| Output | Successor $S$ | Predecessor $P$ |
|---|---|---|
| $c$ | $`\neg r_o`$ | $`r_o`$ |
| $d$ | $0$ | $0$ |
| $`x_z`$ | $`\ell_z\oplus L_z(r_o)`$ | $`L_z(r_o)`$ |
| $`r_i`$ | $c$ | $`w_{\gamma(i)}`$ |
| $`t_a`$ | $`x_{\alpha(a)}`$ | $`y_{\alpha(a)}`$ |
| $`w_b`$ | $`t_{\beta(b)}`$ | $0$ |
| $`y_z`$ | $`r_{\delta(z)}`$ | $0$ |

Every row is constant, a copy or a complement. The selector in $`L_z`$ is a parameter of a record. In particular a dead position actually copies $d$ when a probe supplies $d=1$. All arities are fixed, even with essential inputs only. The only varying tables are the successor tables on $`x_z`$, which encode the live bits. All input names have the ordinary fixed-width cost, giving $`N=\Theta(m\log m)`$.

At a supplied vertex, each response is fixed or a Boolean function of **one** value $`\sigma_i`$, $`\alpha(a)`$, $`\beta(b)`$ or $`\gamma(i)`$. The two records for $`t_a`$ test the same address. Their masks need not agree. Granting an arbitrary Boolean test of one parameter per probe therefore suffices for the lower bound, even on inconsistent strings. Conversely all tables in this family can be revealed in one extra batch of $n$ ordinary probes, by reading the successor bits of $`x_{(i,1)}`$ at zero. All fixed information in this construction can be given for free.

## Every mutual edge

Use binary addition. Define three disjointly supported nonzero vectors by their possibly nonzero blocks. The definitions apply to arbitrary choices of the parameters.

```math
\begin{aligned}
U &: c=1,\quad x_z=\ell_z,\\[0pt]
R &: r_i=1,\quad t_a=\ell_{\alpha(a)},\\[0pt]
W &: w_b=\ell_{\alpha(\beta(b))},\quad y_z=\ell_z .
\end{aligned}
```

Indeed $`W\ne0`$ because some $z$ is live. We have $`P(0)=0`$, $`S(0)=U`$ and $`P(U)=0`$. A vertex is a tail exactly when $`P(S(v))=v`$. Substitution gives the entire system

```math
d=w_b=y_z=0,\quad c=c,\quad x_z=\ell_z c,\quad
r_i=t_{\beta(\gamma(i))},\quad t_a=r_{\delta(\alpha(a))},\quad r_{\bot}=0 .
```

Here the $d$ used inside $P$ is already zero in $`S(v)`$. A dead successor wire reads the original $d$, forced to zero by the tail condition. Thus $`r_i=r_{h(i)}`$. An intact cycle forces one common bit, freely chosen. A broken cycle forces all these bits to zero since every orbit reaches the break. The $t$ bits are then determined even at indices unused by $`\beta`$. There are just two possible values of $c$, independent of this system.

* In the broken case the tails are $0,U$. The entire nonisolated graph is $`0\to U\to U+R`$. Its only other endpoint is red.
* In the intact case the tails are $`0,U,R,U+R`$. The entire nonisolated graph is

```math
0\longrightarrow U\longrightarrow U+R\longrightarrow R+W,
\qquad R\longrightarrow W .
```

The displayed successors follow by substitution. Disjoint supports separate the six vertices. Both sinks and the additional source $R$ are blue. Every head is the successor of a tail, so there is no other component to check. In particular the red sink of the broken case has become internal in the intact case.

The full promise allows both kinds of inputs and arbitrary labels on mixed inputs. This construction does use three answers on the blue side. The mechanism would fail if one ignored the second path or required just one answer on both sides.

## An adaptive lower bound on the same family

When $`|B|,|A|\ge n+1`$, realize a cycle using distinct addresses at each layer and reserve one spare $b$ pointing via an unused $a$ to a dead label. Changing any single $`\gamma(i)`$ to that $b$ breaks the cycle at $i$. Even a fully adaptive exact tree must test every $`\gamma(i)`$ along this intact path, costing at least $n$ probes. The tables and all arities are common to this whole set of inputs.
