# A promise at sparse weights suffices for the seed

**HOST · family · conditional reduction.** For the [raw odd-cut problem](consensus.md), it suffices to supply signed approximations at $`O(\ell^{5/2})`$ specified weights and ordinary polynomial size for the seed. Each approximation has two exact promises. It must accept the true words with a pivotal deletion, and reject false words within $`o(k)`$ additions of truth as quantified below. Other answers are unrestricted. The ordinary size hypothesis is used to finish the **even** cuts only.

Use $`L=\log_2 n`$, $`\ell=\log_2 L`$, the least prime $`m\ge L^2\ell^3`$ and [the fixed seed](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/result.md#common-target-and-price). Its witnesses $T$ are the eligible polynomial images. Each has size at most $`k=\Theta(L\ell^{3/2})`$, and their number is at most $`m^c\le 2^{(1/2-\gamma)k}`$ for fixed $`\gamma\gt0`$. Put

```math
D=\lfloor L/\ell^6\rfloor,\qquad
b_*=\lceil 2k/\log_2\ell\rceil.
```

Use the increasing list starting at $`p_0=2k`$ with $`p_{j+1}=p_j+\lfloor p_j L/k\rfloor+1`$. Stop before the first entry exceeding $m$. Call these weights anchors. Their number is $`O((k/L)\log_2 m)=O(\ell^{5/2})`$ since consecutive weights grow by a factor greater than $`1+L/k`$. For each $`2k\le t\le m`$ let $`p=p(t)`$ be the largest anchor at most $t$. In particular $`r=t-p\le pL/k`$.

For each anchor $p$ assume an [OR of signed CNFs](consensus.md#each-group-request-is-an-or-of-positive-cnfs), or the more general [source with local linear tests](linear.md#atoms-and-local-data), representing a Boolean function $`f_p`$. Use one polynomial description bound in $n$ over all anchors and lengths. On sets $Z$ of size $p$, require

* $`f_p(Z)=1`$ if $`h(Z)=1`$ and $`h(Z\setminus\{v\})=0`$ for some $`v\in Z`$.
* $`f_p(Z)=0`$ if $`h(Z)=0`$ and $`|T\setminus Z|\le b_*+D`$ for some witness $T$.

Here $`b_*+D=o(k)`$. The hypothesis is made only on the indicated sets. We do not assume a method for recognizing the promise. Neither the availability of these tests nor ordinary polynomial size is proved for the seed.

**Conclusion.** Under both assumptions one common rank of width $`O(m\ell^6/L)=o(m)`$ admits all raw odd comparisons and arbitrary positive even comparisons at one polynomial price. In particular a linear lower bound for the whole raw model would have consequences for signed tests on this sparse collection of partial domains.

## Restricting the possible erased positions

For each $t$ choose a polynomial list of subsets $W$ of the positions with the following two properties.

1. For every $t$-set $Y$ and every witness $`T\subseteq Y`$, some $W$ has $`|Y\cap W|=r`$ and $`W\cap T=\varnothing`$.
2. **Every** listed $W$ satisfies $`|W\cap T|\le b_*`$ for **every** witness $T$, even ones unrelated to the pair used in 1.

At $`r=0`$ take just the empty set. Otherwise include each position independently with probability $`\theta=r/t\le L/k`$. For fixed $`Y,T`$ the probability of exactly $r$ hits in $Y$ is at least $`1/(t+1)`$ by the binomial mode. Conditional on this count, the chance of missing the witness is at least

```math
\prod_{i=0}^{r-1}\left(1-\frac{k}{t-i}\right)
\ge \exp(-2kr/p)\ge \exp(-2L).
```

Indeed $`p\ge2k`$ and $`t-i\gt p`$. The chance of violating property 2 is bounded by

```math
m^c\binom{k}{b_*}\theta^{b_*}
\le 2^{(1/2-\gamma)k}(\mathrm e k\theta/b_*)^{b_*}
\le 2^{-\Omega(k)} .
```

For the last step $`\log_2(\mathrm e k\theta/b_*)\le -\tfrac32\log_2\ell+\log_2\log_2\ell+O(1)`$. Thus the second factor is at most $`2^{-(3-o(1))k}`$. Since $`k/L`$ diverges, the probability of simultaneously meeting 2 and serving the fixed pair in 1 is at least $`2^{-O(L)}`$. Take $`2^{O(L)}`$ independent samples with a large enough exponent, discard all that fail 2, and take a union bound on at most $`2^{m+k}`$ pairs. There is a fixed list serving every pair. This is an existence argument for nonuniform wires. Testing property 2 is never a gate operation.

## Only internal edges need to be separated

Leave each weight below $2k$ in its own interval. Partition the remaining weights consecutively into intervals of length $`D+1`$ with a possibly shorter last one. Fix one such interval $`[a,b]`$. For each $`t\in[a,b]`$ apply [the raw conversion](linear.md) to $`f_{p(t)}`$, obtaining $`A_p`$. Use the test

```math
B_{a,b}(X)=[|X|\ge b+1]\lor
\bigvee_{t=a}^{b}\bigvee_{W\text{ listed for }t}
\left([|X\cap W|\ge t-p(t)]\land A_{p(t)}(X\setminus W)\right). \qquad (1)
```

Both factors are raw circuits. For the first use [the raw weight construction](consensus.md#from-signed-cnfs-to-odd-cuts) with positions outside $W$ fixed to zero. In the second replace the inputs in $W$ by zero. Constants can be simplified. Their AND takes the product of the two outer term lists. Their internal requirements are concatenated. Thus no count on a subset or clipped input has been granted as a gate. The output has the required five layers. Below $a$ no term can pass since a passing pair needs at least $t$ ones. Above $b$ the upper threshold accepts.

Consider an internal boundary edge $`X\subset Y=X\cup\{v\}`$, $`h(X)=0`$, $`h(Y)=1`$, and a witnessing $`T\subseteq Y`$. At $`t=|Y|`$ choose $W$ from 1. The residual $`Y\setminus W`$ has weight $`p(t)`$ and contains $T$. Deleting $v$ leaves a subset of $X$, so this residual has a pivotal deletion. The first source promise and exactness of $`A_p`$ at $p$ give $`B_{a,b}(Y)=1`$.

Suppose a term passes at $X$, writing $`w=|X|`$ and $`p=p(t)`$. We have $`t\le w`$ and $`|X\setminus W|\le p+w-t\le p+D`$. The conversion therefore gives a $p$-set $`Z\subseteq X\setminus W`$ with $`f_p(Z)=1`$. It is false for the seed, and

```math
|T\setminus Z|\le 1+|T\cap W|+|(X\setminus W)\setminus Z|
\le 1+b_*+w-t\le b_*+D.
```

The final inequality uses $`w+1\le b`$ and $`t\ge a`$. This contradicts the second source promise. Thus the lower endpoint rejects regardless of every other answer of the signed source.

By [the score construction (4)](boundary.md#what-an-inexact-test-would-suffice-to-do) these tests have span $`O(k+m/(D+1))`$. To implement the even cuts use [the guard in (3)](boundary.md#sufficiency-and-finite-price). The extra width is $`O(m\ell/L)`$, so the resulting bound is $`O(m\ell^6/L)`$. Constants are uniform, including over the lists, all source formulas, all addresses and all weights. With exact signed sources at every weight, [linear.md](linear.md) already gives a direct weight rank and needs no separate ordinary assumption.

## Why the intersection bound matters

True sets above weight $k$ can be reduced to a required size by retaining a witness. Compare [ROOT's use of this observation](https://github.com/amcnamara/research-complexity/blob/e19a28a74d7ce77691918b238bb20e09439e9e61/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/envelope.md#one-step-on-the-seed). In (1) **every** restriction must also work on a false lower endpoint. Keeping just the first list property can leave the residual outside the promised false set.

For example on ten positions let the only witness be a fixed four-set. Take anchor four, interval six through seven and $`b_*=1`$. Let the signed predicate accept also every four-set missing at least three witness positions, as allowed. A lower endpoint of weight six just missing the last witness position can lose two more witness positions in (1) with $`t=6`$. Its residual now accepts. Including all two-sets as restrictions for this weight covers the positives, but fails at this lower endpoint. This example checks a proof condition on a small control. It is separate from the asymptotic seed.

[Sparse.lean](Sparse.lean) verifies retention of the pivotal deletion and the bound on missing witness positions given the count and containment inequalities. Its axiom lists are contained in `propext`, `Classical.choice` and `Quot.sound`. The list construction and probability estimates are hand proofs. Run `python3 -B sparse.py` with [consensus.py](consensus.py). [This control](sparse.py) tests minimal and maximal permitted answers via upward closure on the promised band, checking 2255 internal boundary edges for five-point affine images on eleven positions, and 80 for the one-witness example. It verifies the required retention for 1245 input and witness incidences. Removing property 2 corrupts all 80 one-witness edges.
