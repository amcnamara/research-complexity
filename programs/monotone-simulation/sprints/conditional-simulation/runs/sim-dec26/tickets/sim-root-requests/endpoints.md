# A bound using only the two positive endpoints

There is a boundary issue if explanations are promised only at the start of each weight interval. One interval starting very early might cover the entire dense strip. We rule this out using the positive cut alone. This argument uses no signed source, proof tree, deletion menu or order assumption. It gives a weaker estimate than the [menu bound](menu.md) where the latter applies.

## Separation at a wide gap

Use the [same fixed seed](requests.md#setup-and-exact-scope) $h$, with $`\lambda=\log m`$, $`L=\log n`$ and $`c=\Theta(L\sqrt\lambda)`$. Suppose a positive binary DAG $C$ accepts every yes at weight $p$ and rejects every no at weight $p+d$, with

```math
k\le p,\qquad p+d\le m/2,\qquad d\ge m/\sqrt\lambda .
```

Then, with absolute constants for the fixed seed, its size satisfies

```math
s\ge 2^{\Omega(dc/m)} .
\qquad (1)
```

**Reduction to two test distributions.** Take a uniform $p$-set $F$ and an independent set $N$ of bits of density $`q=d/(4m)`$, chosen independently. Consider the positive circuit $`G(x)=C(F\cup x)`$. For **every** $F$ and every valid polynomial image $Y$ we have $G(Y)=1$. Indeed $`F\cup Y`$ contains a $p$-set including $Y$ because $`|Y|\le k\le p`$.

On $`|N|\le d`$ extend $`F\cup N`$ uniformly to weight $p+d$. Given this event the resulting word is uniform at that weight by permutation invariance of the **joint** experiment. If $G(N)=1$, monotonicity and the upper promise force the extension to be a yes. Thus

```math
\mathbb E_F\Pr_N[G(N)=1]
\le \Pr[|N|\gt d]+m^c\left(\frac{p+d}{m}\right)^{k/2}
\le 2^{-\Omega(k)} .
\qquad (2)
```

Here the noise tail is $`\exp(-\Omega(d))`$ by a binomial tail bound with mean $d/4$, and $d/k$ tends to infinity. The second term uses the at most $m^c$ possible images and $`k/2-c\log m=\Omega(k)`$. Fix a single $F$ attaining at most the average. Uniformity of the extension for that particular $F$ is unnecessary.

**Biased approximation.** Adapt [Cavalar, Kumar and Rossman v2, Theorem 1.3](https://arxiv.org/pdf/2012.03883v2#page=4) and [Lemmas 2.10–2.12 and 2.16–2.18](https://arxiv.org/pdf/2012.03883v2#page=8). The robust sunflower statement allows any bias up to one half. Keep degree $c$ and take $u$ the largest even integer at most $`\alpha q c`$ for a sufficiently small fixed $`\alpha\gt0`$. Then $`u=\Theta(qc)=\Omega(L)`$ uniformly. Use error parameter $`\varepsilon=m^{-2u}`$.

At each gate combine the trimmed child functions. As long as a set of size at most $u$ is still rejected but forcing it to one on $N$ gives acceptance probability above $`1-\varepsilon`$, add its conjunction by OR. This closure increases acceptance on $N$ by at most $`\varepsilon`$ per addition, since conditioning on the set being present leaves the other bits independent. No set can be used twice at the gate. There are at most $m^u$ additions for large $m$, giving error at most $`m^{-u}`$. Then retain just the minterms of size at most $u/2$. Start the induction with the literals and constants of $G$ unchanged.

Before trimming, all minterms have size at most $u$ by binary fan-in and the rule for additions. The number at size $`1\le\ell\le u`$ is at most

```math
(B\log(\ell/\varepsilon)/q)^\ell
\le (C_0 u\log m/q)^\ell
```

for fixed constants. Otherwise a robust sunflower has a core properly contained in a minterm, with forcing probability above the closure threshold. The core must already be accepted, contradicting minimality.

On the unconditioned random image $Y$, interpolation bounds containment of each such minterm by $`(k/m)^\ell`$. Take $`\alpha`$ small enough that $`C_0u(\log m)k/(qm)\le 1/4`$, possible since $`c(\log m)k/m=O(1)`$. A loss at the output requires some gate to discard a satisfied minterm. An increase requires a closure error somewhere. Both implications follow by induction through the positive gates, so for the final approximant $G'$,

```math
\begin{aligned}
\Pr[G'(Y)=1]&\ge 1-o(1)-s\sum_{\ell=u/2}^{u}4^{-\ell},\\[0pt]
\Pr[G'(N)=1]&\le 2^{-\Omega(k)}+s m^{-u}.
\end{aligned}
```

If $`s\le2^{u/4}`$, the first bound forces a nonzero function. A minterm of size at most $u/2$ would give probability at least $`q^{u/2}`$ in the second bound. But $`u\log(1/q)=O(c)=o(k)`$ and $`q\ge1/(4\sqrt\lambda)`$, so its right hand side is $`o(q^{u/2})`$. This proves (1).

## Explanations only at the start

Let one rank $r$ depend on weight, with all positive even and odd score cuts of $2r+h$ of size at most $n^C$ for fixed $`C\ge1`$. The even cuts force nondecreasing levels. The odd cut at level $i$ agrees with $h$ throughout the interval $r=i$. Inside the strip $`[2am,3am]`$ of [the request estimate](requests.md), each such interval has at most

```math
O_C(m/\sqrt\lambda)=o(m)
```

weights. Indeed apply (1) from the first to the last weight of the overlap if the gap reaches its threshold. Then $`dc/m=O_C(L)`$. Smaller overlaps already meet the stated bound. In particular even without explanations one needs $`\Omega_C(\sqrt\lambda)`$ levels for a weight rank.

Now impose the following **additional** hypothesis at price $`n\le P_*\le n^C`$. If an interval **starts in the strip** and has at least $d_0+1$ weights, all seed yes inputs at its actual first weight have [the menu explanations](menu.md#the-representation-tested) of depth

```math
d_0=\lceil(2C+1)L/\tau\rceil,\qquad \tau=\log\lambda .
```

For honest residual computations one may truncate a longer explanation at this depth, since every internal word with a true signed proof is a yes. With weaker sources the terminal condition at the specified depth is part of the hypothesis.

At most one interval starts earlier and meets the strip. It accounts for $o(m)$ weights by the positive argument. Every interval starting in the strip has at most $`d_0`$ weights by [the menu inequality (1)](menu.md#claim), since $`H2^{H/d_0}=O_C(L\lambda^{C/(2C+1)})=o(c)`$ for $`H=\log P_*`$. The remaining $`\Theta(m)`$ weights force width $`\Omega_C(m\tau/L)`$. This version needs no request hypothesis in the interior of any interval.

**At the target width.** Suppose instead $`u\le K m/L`$ for fixed $`K\gt0`$ and require the same start rule at $`d_1=\lfloor a L/(4(K+1))\rfloor`$ in place of $`d_0`$. Then the method price is at least $`2^{\Omega_K(L\tau)}`$. Indeed if $`H=\log P_*\le L\tau`$, (1) bounds the one early overlap by $`O(m\tau/\sqrt\lambda)=o(m)`$. Here $`P_*`$ also bounds the actual positive gates. At least $am/2$ weights remain, in at most $`u+1\le(K+1)m/L`$ intervals. Some start in the strip therefore has more than $`d_1`$ weights and the [depth bound](menu.md#claim) gives $`H=\Omega_K(L\tau)`$. Larger $H$ already suffices. Conversely, the [paid dictionary construction](../sim-root-margin/bands.md) at span a large enough constant times $L$ achieves the target at that order of log price under eventual polynomial ordinary K3 size. It preserves a witness at every step, so the start rule holds at every shorter depth.

## Verification

Run `python3 -B endpoints.py` in this directory. [The exact check](endpoints.py) compares integer masses for the uniform extensions at all pairs of distinct weights through nine variables, including 492,699 successful pin and noise pairs in 165 laws. For every increasing function through four bits it takes the largest positive separator allowed by the upper no promise, checking the positive extension and the averaging inequality with the exact upper yes fraction in 1,821 cases. This tests the distributional reduction. The application of the sunflower bound and the rank conclusion are hand arguments.
