# Linear arity on thinner blocks

Take the [exact global weight law and central old block](groups.md#assumptions) and any fixed $`C\gt0`$. Allow arbitrary positive maps with at most $`a\le Cv`$ essential old inputs per output. On the [distributed forbidden supports](robust.md) the necessary order is

```math
V=\Omega_C\!\left(v\sqrt{\frac{\ln\min(w,v)}{\ln\ln v}}\right)
\quad\text{as }\ln w/\ln\ln v\to\infty . \qquad (9)
```

The implied constant may also depend on the fixed support bound. Thus no linear enlargement suffices for all supports for a block wider than every fixed power of the logarithm. For every fixed $`\delta\gt0`$ and $`w\ge v^\delta`$ the worst-case order is sharp at $`\Theta(v\sqrt{\ln v/\ln\ln v})`$. The upper order comes from raw duplication. No signed circuit is assumed to exist for the lower example.

## Randomize which pairs are variable

Put

```math
q=\lceil64(C+1)\rceil,\quad m=\lfloor v/(64q)\rfloor,\quad
r_0=k-mq,\quad p_0=v-k-mq,\qquad
d=\lfloor\min(v,w/(16(C+1)))\rfloor .
```

Then $`d\ge(\ln v)^8`$ eventually in (9). Use the [same two choices per slot](groups.md#two-choices-per-group), mandatory core and spares. As before no edges are allowed between the two choices in the same slot, or incident to spares except from the core.

Given the map, independently mark each of the following old labels with probability $`\pi=d/v`$.

* Between first-group representatives of different slots, mark the tested pairs. This gives $J$ in [the sparse estimate](robust.md#missing-adjacencies-survive-thinning).
* Between every slot vertex and the core, mark potential variable links.
* Between the core and the spares, mark potential variable fillers.

For every output, the number of marked essential bits is a sum of independent indicators of mean at most $`Cd`$. With probability tending to one **all** outputs have at most $`a'=\lfloor4(C+1)d\rfloor`$ such bits. Indeed the upper tail at $`4(C+1)d`$ is bounded by $`(\mathrm e/4)^{4(C+1)d}`$ by counting subsets, and there are only $`2n`$ nonconstant outputs. Every slot vertex has at least $`u=\lfloor d/4\rfloor`$ marked links to the core, since its mean is at least $`31d/64`$ and the lower tail is $`\exp(-\Omega(d))`$. Also, there are at least as many marked core-spare links as tested pairs. For example, at probability tending to one the former count is at least $`vd/10`$ and the latter at most $`vd/100`$, by their means and variances.

Retain precisely $u$ marked core links per slot vertex, all tested pairs and exactly $`|J|`$ marked filler positions as **free variables**. Freeze every other position as follows. Among core and slot vertices, all allowed positions except the free ones are high. Core-spare positions outside the free ones will supply a fixed count of ones. Everything else is low. The support of every output after restriction has size at most $`a'`$. Substitution of the frozen bits into (1) leaves a positive map on the free cube with the very same slope two, including when the high frozen set is large.

## Pay for a different choice using only marked links

For each $T$ turn on the $u$ free core links of every selected vertex, the tested pairs internal to $T$ and as many free fillers as there are tested pairs **outside** the internal set. The number of free ones is always

```math
b'=mqu+|J|.
```

Before adding fixed fillers, the total number of ones equals the number of allowed pairs among core and slots minus $`mqu`$. It is at least $`\binom k2`$ and at most $`\binom{k+mq}2\le(33/64)^2v^2/2+O(v)\lt n/3`$. So choose fixed high core-spare links, common to all tests, to bring the total to $b$. Capacity holds since

```math
r_0p_0-|J|
\ \ge\ (31/64)^2v^2-O(v)-m^2/2
\ \gt\ b-\binom k2 .
```

The selected clique exists with all the remaining free bits low. Any other choice needs at least $`qu\gt2a'`$ additional free bits, even before any tested edge is deleted. On the free cube the all-ones set has size $`2b'`$. With one free label removed there is still room for $`b'`$ ones. As $`w\ge2a'`$, [the restoration test](groups.md#a-common-restricted-set-of-links) applies at free weight $`b'`$. Here its required sets are the free parts of the clique edge sets. The frozen edges complete these sets and no other kind of clique is possible. Thus for each tested pair the two positions lost on deletion at the free top give exact simultaneous certificates, including the reverse implication. This yields $`L=0`$.

To see the contradiction, suppose

```math
V/v\le (2^{18}q)^{-1}\sqrt{\ln d/\ln\ln v}.
```

Then $`m\ge v/(128q)`$, $`r=\lceil256V/m\rceil\le257\cdot128q V/v`$ and $`\ln(1/\rho)\le4\ln\ln v`$ eventually. Hence $`r^2\ln(1/\rho)\le(\ln d)/4`$. All conditions of [the lower bound on mean loss](robust.md) hold. Its high probability event for $J$ holds jointly with the thinning conditions by the union bound, even though the fixed map may depend on the forbidden support. Its positive lower bound contradicts $`L=0`$. Since $`\ln d=\ln\min(w,v)-O_C(1)`$, this proves (9).

Both the thinning and the restricted top are tests of a given map. They incur no gates and require no extra promise on the inputs on which the map is used.
