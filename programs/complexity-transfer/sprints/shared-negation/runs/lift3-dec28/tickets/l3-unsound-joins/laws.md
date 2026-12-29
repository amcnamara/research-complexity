# Small information per check under any given law

**PRIOR · compare · candidate.** The [cheap example on one layered law](escape.md) allows a generalization with a larger gate price. Let $G$ be **any** binary monotone circuit with $S$ gates on $P$ raw bits. Fix a band of $w$ weights from $a$ through $T=a+w-1$ with $`1\le w\le\ell/100`$, where $`\ell=\log_2 P`$. Fix any $d$ designated raw ports with $`d/\ell^2\to\infty`$. Fix any probability law on this band, for example the conditional law of required successes. All choices are before designing checks.

For sufficiently large $P$ there is an AND of $`O(P^4)`$ positive checks **equal to** $G$ on every input in the band, regardless of the support of the law. The total size with the AND is

```math
 O\left(P^4(S+P^2)\right).                                      \qquad (1)
```

Each check has a partition with at least a third of the designated ports on each side. The Shannon entropy of the **complete record of crossing values in its actual cone** under the given law is at most $`1+o(1)`$ bits. No random bits are used at evaluation. The construction can depend on the law. The conclusion does not supply one circuit working with small entropy under all laws simultaneously. It concerns a different parameter from the [number of positive histories](intersections.md).

## Two classes of left inputs

Let $A$ consist of $`\lfloor 2d/3\rfloor`$ of the designations. Use $X$ for a random full input under the law and $Y$ for an arbitrary full input to be covered. Put $`h=\lceil\ell\rceil`$, $`\tau=P^{-21/20}`$. Call a word $y$ on $A$ heavy when the Hamming ball of radius $h$ around it has probability at least $`\tau/2`$ under $`X_A`$.

Take a maximal set of heavy centers at pairwise distance greater than $2h$. The balls of radius $h$ are disjoint, so there are at most $`2/\tau`$ centers. Every heavy word lies within $2h$ of some center.

There is a list of $`O(P^2\ell^2)`$ subsets $B$ of $A$ of size $`\lceil d/3\rceil`$ such that every set of at most $2h$ changes is avoided by some $B$. For a specified set of $j$ changes the probability that a uniform $B$ misses them all is

```math
 \prod_{i=0}^{j-1}\frac{|A|-|B|-i}{|A|-i}
 \ge 2^{-j}\exp(-O(h^2/d))=\Omega(P^{-2})
```

as a lower bound uniform for $`0\le j\le 2h`$. A union bound over at most $`(P+1)^{2h}`$ change sets proves existence.

For each center $c$ and each $B$ use the check

```math
 \left(\bigvee_{i\in B,\ c_i=0} x_i\right)\lor G(c_B,x_{\bar B}).
```

This dominates $G$ everywhere by monotonicity, including when the modified word is outside the band. It agrees with $G$ on inputs matching $c$ on $B$. The only value crossing from $B$ is the first disjunction. Thus all $Y$ with heavy $`Y_A`$ have an exact check, for $`O(P^{61/20}\ell^2)`$ checks costing $`O(S+P)`$ each.

## A positive test for a parity profile

For the other checks use $A$ itself against its complement. Map each position of $A$ to one of $`m=\lceil2\ell\rceil`$ bins by a fixed function $f$. Write $`q_f(x_A)`$ for the vector of parities of the bin counts. For prescribed left weight $t$ and vector $q$ let $`u_i`$ be the number of ones in bin $i$. Define $`v_i`$ to be the least integer at least $`u_i`$ with parity $`q_i`$. This rounding may exceed the bin capacity. Use two guard bits

```math
 R=[|x_{\bar A}|\gt T-t],\qquad D=R\lor\left[\sum_i v_i\gt t\right].
```

Both are monotone. Use unary counts locally in each bin, reindex these thresholds to obtain those for $`v_i`$, then count all these unary bits. There are at most $`|A|+m`$ of them. This and the right threshold cost $`O(P^2)`$ positive gates per check. Parities of raw inputs need never be computed separately.

Send $R$ from right to left. Return $D$ and the bits $`x_i\lor D`$ for $`i\in A`$. On the right take $G$ on the resulting word and OR with $D$. The check computes $`D\lor G(x)`$. It dominates $G$ everywhere and agrees at $Y$ for $`t=|Y_A|`$, $`q=q_f(Y_A)`$, since $`|Y|\le T`$.

Keep only profiles $`(f,t,q)`$ for which $`\Pr[D(X)=0]\le\tau`$. The complete crossing record of a kept check has entropy at most

```math
 1+h_2(\tau)+P\tau=1+o(1)
```

by separating the first bit, then the guard outcome and then the masked inputs, which are constant when the guard is high. Here $`h_2`$ denotes binary entropy. When $`D(X)=0`$, the right threshold and $`|X|\ge a`$ give $`|X_A|\ge t-w+1`$. As $`\sum_i v_i\le t`$, the number of parity mismatches between $`q_f(X_A)`$ and $q$ is then at most $`w-1`$. This use of the right threshold is essential for arbitrary deletions within the interval.

## All light inputs have an exact retained check

Choose $f$ by assigning the positions independently and uniformly. If two words on $A$ differ at more than $h$ positions, the XOR of their profiles is given by that many independent random single-bit toggles in $m$ positions, starting at zero. Let $`2r=2\lfloor h/2\rfloor`$. At step $2r$ the largest point probability is attained at zero. Indeed the law is a convolution of the $r$-step law with itself, maximized at zero by Cauchy–Schwarz. Further independent toggles cannot increase that largest probability.

To finish at zero after $2r$ steps, all toggles can be paired into equal positions. A fixed pairing works with probability $`m^{-r}`$. A union bound over pairings gives point probabilities bounded by

```math
 \frac{(2r)!}{2^r r!\,m^r}
 =P^{-(1+\log_2 e)/2+o(1)} .
```

Here $`2r=\ell+O(1)`$ and $`\log(j!)=j\log j-j+O(\log(2j))`$ by integrating the logarithm. The number of vectors of weight at most $w$ is at most $`(em/w)^w\le P^{\log_2(200e)/100+o(1)}`$, by bounding the binomial sum with $`(1+w/m)^m(m/w)^w`$. The exponent after multiplication is less than $`-1.12`$. Thus for any such pair the probability of at most $w$ profile differences is $`o(\tau)`$.

For light $`y=Y_A`$ use $`t=|y|`$ and $`q=q_f(y)`$. Averaging $`\Pr_X[D(X)=0]`$ over $f$ gives at most $`\tau/2+o(\tau)`$, by splitting at distance $h$ from $y$ and using the mismatch implication. Thus with probability at least a third the exact profile is kept. Fix $`O(P)`$ independent maps simultaneously covering all light words by the union bound over at most $`2^P`$ choices. For each map there are at most $`(P+1)2^m`$ possible profiles including the weight. This proves (1) with all checks present in **one** circuit.

## Consequence and boundary

Each check either uses a fixed block replacement or one masked copy of $G$. The AND is outside the individual cones. Fan-out, wires and constants are free, but the proof pays separately for the producers, even when a more economical sharing might exist. Every required failure has a rejecting check, with no need that any particular check reject many failures.

This rules out an obstruction based solely on large Shannon entropy in **some** check under one preselected successful law at unrestricted fixed polynomial degree. For either width scale up to the stated constant, a monotone supplier of size $`O(P^{4-\epsilon})`$ would even give this form at $`O(P^{8-\epsilon})`$ for $`0\lt\epsilon\le2`$. The general conversion has a fourth-power overhead. The [one-law construction](escape.md#add-only-one-copy-of-a-general-supplier) has only an additive cost on its specific law. Neither assumes any relation between numbers of gates and sums of entropies. A law chosen **after** the circuit can instead maximize entropy on a large support of successful records of one of the checks.
