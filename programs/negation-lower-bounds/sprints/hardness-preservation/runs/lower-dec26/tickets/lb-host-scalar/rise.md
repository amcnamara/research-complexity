# Repeated rank increases on one seed

**Unrestricted lower bound, candidate proof.** Fix [the actual K3 seed](restriction.md#statement) and let $`\tau=k/m`$. All logs are binary. Suppose one nondecreasing integer rank $r$ of width $u$ has each odd comparison

```math
G_i(X)=[2r(X)+h(X)\ge 2i+1],\qquad 0\le i\le u,
```

of positive size at most $s$, after normalizing the minimum rank to zero. Circuits have binary AND and OR with arbitrary sharing, free constants, and one charge per gate. No relation between the implementations of different cuts is required.

For all sufficiently large lengths, uniformly for integers $`4\le d\le c/2`$ and $`s\le2^d`$,

```math
u\ \ge\ \frac{1}{2}\left\lfloor\frac{1}{2^{17}d\tau}\right\rfloor
=\Omega\!\left(\frac{m}{dk}\right). \qquad (1)
```

In particular, for every fixed polynomial ambient degree $`A\gt0`$, take $`d=\max(4,\lceil A\log n\rceil)`$. This works eventually since $`c=\Theta((\log n)\sqrt{\log\log n})`$. The resulting width lower bound is $`\Omega_A((\log\log n)^{3/2})`$. It uses no cofactor promises and no ordinary size hypothesis.

The idea is to start from any background $X$ and take the comparison at its current rank. It accepts after adjoining any valid polynomial image. A small positive circuit with that much acceptance must also accept after a sparse random addition. As long as the seed itself stays false, acceptance forces a strict increase. The same cube can sustain many successive additions.

## A one-sided estimate at small density

Write $`N_p`$ for an independent product set of density $p$. Use the following parameters, with $d$ as in (1).

```math
R=\lfloor 1/(8\tau)\rfloor,\quad
p=2^{15}d\tau,\quad
\eta=2^{-6d},\quad
U=N_p^{(1)}\cup N_p^{(2)}
```

The masks in $U$ are independent. We have $`p=o(1)`$ uniformly because $`c\tau=O(1/\log m)`$. Call a law on sets spread with parameter $R$ if the probability of containing any specified $j$-set is at most $`R^{-j}`$. By [Sheshadri v2, Theorem 7, pp. 11–12](https://arxiv.org/pdf/2608.07611v2#page=11), a product set of density $p$ contains a member of the support of any such law of width at most $2d$ with probability greater than $`1-\eta`$. Indeed

```math
pR\ge 2^{11}d\ge256\log(4d/\eta)
```

since $`R\ge1/(16\tau)`$ eventually and $`\log(4d)\le2d`$. The theorem allows unequal probabilities and repeated witnesses. This is the only external estimate needed below.

Let $Y$ be the unconditioned polynomial image. We use $`\Pr[T\subseteq Y]\le\tau^{|T|}`$ through size $c$ and $`\Pr[h(Y)=1]=1-o(1)`$ from [the interpolation and collision estimates](restriction.md#two-tests-for-a-leaf).

**Claim.** For any positive circuit $H$ of size at most $`2^d`$ accepting every valid image,

```math
\Pr[H(U)=0]\le \eta+2^{-4d}. \qquad (2)
```

We give the proof because the density tends to zero, and a separate union bound over every possible short core can cost a logarithmic factor here.

Keep the literals and constants exactly. Represent each approximated gate by an arbitrary monotone DNF of width at most $d$. At the next gate the true binary operation on its two approximators gives a monotone DNF $f$ of width at most $2d$. In a single step replace $f$ by the DNF $D$ containing as terms **all** sets $S$ with

```math
|S|\le d,\qquad \Pr[f(S\cup N_p)=1]\gt1-\eta. \qquad (3)
```

All choices in this analysis are made before drawing the tests. There is no gate charge for an object used only in the proof.

**Local gain on the product test.** Conditional on the union $U$, each position in it belongs to the first mask with probability $`1/(2-p)`$, independently over those positions. When $`D(U)=1`$ and $`f(U)=0`$, fix one matched term as a function of $U$. It survives in the first mask with probability at least $`2^{-d}`$. Conversely, condition on the first mask alone. If it contains any term, choose one using only this mask. By (3) the second mask then makes $`f(U)=1`$ except with probability at most $`\eta`$. The two choices need not coincide. We obtain

```math
2^{-d}\Pr[D(U)=1,\ f(U)=0]\le
\Pr[D(N_p^{(1)})=1,\ f(U)=0]\le\eta . \qquad (4)
```

**Local loss on images.** Suppose $`E=\{f(Y)=1,\ D(Y)=0\}`$ has probability at least $`8^{-d}`$. On $E$ fix one term $`T\subseteq Y`$ of $f$ by any rule. Take a set $S$ maximizing

```math
R^{|S|}M(S),\qquad M(S)=\Pr[E,\ S\subseteq T].
```

The empty set gives at least $`8^{-d}`$. Thus $`M(S)\gt0`$ and $`|S|\le2d\le c`$. Interpolation bounds the maximum by $`(R\tau)^{|S|}\le8^{-|S|}`$, so $`|S|\le d`$. Conditional on $E$ and $`S\subseteq T`$, the law of $`T\setminus S`$ is spread with parameter $R$. For any $J$ disjoint from $S$, maximality gives $`M(S\cup J)/M(S)\le R^{-|J|}`$. The hitting estimate now implies (3) for $S$, since any matched remainder together with $S$ contains a term of $f$. This contradicts $`D(Y)=0`$ on the positive-mass event defining the conditioning. Consequently

```math
\Pr[f(Y)=1,\ D(Y)=0]\lt 8^{-d}. \qquad (5)
```

**Output.** For either error direction charge the first gate with that error in topological order. Monotonicity of the binary operation implies a local error of that direction, even with arbitrary fan-out. Write $`D_*`$ for the last approximator. By (5),

```math
\Pr[D_*(Y)=1]\ge1-o(1)-2^d 8^{-d}\ge1/2 .
```

Conditional on this hit let $`T_*`$ be any one matched term. For nonempty $J$ of size at most $d$ we have $`\Pr[J\subseteq T_*]\le2\tau^{|J|}\le R^{-|J|}`$ under the conditioning. Longer sets have probability zero. The hitting estimate applies again, so $`D_*(U)`$ rejects with probability at most $`\eta`$ already by considering the first mask. Add the gain bound (4) over at most $`2^d`$ gates to obtain (2). This proof needs near-total acceptance on images. It does not claim the same additive gap for every output probability.

## Iteration on the original coordinates

Put $`a=\lfloor1/(4p)\rfloor`$ and let $`X_0=\varnothing`$, $`X_{i+1}=X_i\cup U_i`$ for $`0\le i\lt a`$, with fresh independent copies of $U$. Each $`X_i`$ is product of density $`1-(1-p)^{2i}\le 2ip\le 1/2`$. Hence

```math
\Pr[h(X_i)=1]\le m^c 2^{-k/2}\le 2^{-\gamma k}.
```

Given $`X_i=X`$ set $`v=r(X)`$ and use the circuit $`H(Z)=G_v(X\cup Z)`$. Pinning the coordinates in $X$ to one costs nothing. Every valid image is accepted, by monotonicity of $r$ and $h$. The next mask is independent of this choice, so we can average (2) over $X$. Whenever $`G_v(X_{i+1})=1`$ but $`h(X_{i+1})=0`$, the new rank is at least $`v+1`$. Else it cannot decrease. Therefore

```math
\mathbb E[r(X_{i+1})-r(X_i)]\ge
1-\eta-2^{-4d}-2^{-\gamma k}\ge1/2.
```

The bound on the seed answer here is unconditional over the walk. We require neither a uniform rejection estimate for every fixed $X$ nor a common set of successful rounds on every path. Summing gives (1). The comparison can depend on the entire background and each step may reuse the same gates.

Equivalently for every finite maximum cut price $s$ and every $`u\ge1`$ the tradeoff is

```math
\log(s+2)=\Omega\!\left(\min\left\{c,\frac{m}{ku}\right\}\right). \qquad (6)
```

Use $`d=\max(4,\lceil\log(s+2)\rceil)`$. If $`d\gt c/2`$, the first scale already applies. Otherwise (1) applies and the floor costs at most a factor two eventually. At $`u=0`$ the first scale follows directly by contradiction from (1).

## Why this step cannot simply be made arbitrarily sparse

A test using only that $H$ accepts all valid images must allow $`H(Z)=[|Z|\ge\lceil k/2\rceil]`$. This has a quadratic-size positive counter. Achieving even half acceptance for this test needs expected added weight at least $`k/4`$. More strongly, for a typical product background $X$ at density at most $`1/2`$, every valid image misses at least $`\beta k`$ positions of $X$ for some fixed $`\beta\gt0`$. Indeed on any fixed $`\lceil k/2\rceil`$-subset of an image, the probability of fewer missing positions is at most

```math
2^{-\lceil k/2\rceil}\sum_{i\le\beta k}\binom{\lceil k/2\rceil}{i}
\le 2^{-k/2+O(\beta\log(1/\beta))k}.
```

Take $`\beta`$ small relative to $`\gamma`$ and union bound over the coefficients. At each such fixed background the rank $`r_X(W)=[|W\setminus X|\ge\lceil\beta k\rceil]`$ has $`r_X(X)=0`$ and $`h\le r_X`$. Its first odd comparison is just $`r_X`$, cheap on the whole cube. Winning with constant probability for every such first comparison requires $`\Omega(k)`$ expected **fresh** coordinates per step. At that rate only $`O(m/k)`$ steps fit in $m$ coordinates, whereas $`k/\log n\to\infty`$.

This is a limit of the inference from an isolated comparison. These examples vary with the background and supply no cheap last comparison. Using the same rank across all backgrounds could genuinely change the conclusion.

## Relation to other arguments

* The [CKR approximation](https://arxiv.org/pdf/2012.03883v2#page=7) gives the starting seed bound. Charging closure separately for every small set would require much smaller error per set. The two independent masks in (4) avoid that count. Compare [COPY's sampling and conditioning](https://github.com/amcnamara/research-complexity/blob/8e774c5693cd437ae8c149778039ce9f8ec733ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md), which uses constant negative density and handles a different gate model.
* [Sheshadri v2, Lemma 16, pp. 26–28](https://arxiv.org/pdf/2608.07611v2#page=26) selects a maximizing subset of a matched term at the output and controls simultaneous errors for compressed terms. [Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) runs through alternating inputs for disjoint copies. Here we select the subset on a missed event **at each gate**, using the weighted product estimate with vanishing density. We then accumulate additions on one seed. We need only (2) for the conditional odd cuts. Compare [SYNTH's alternating law criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) for arbitrary positive tests and the converse at a changed price. No minimax converse is used here.
* [The independent review of nested gates](../lb-check-width/review.md) applies to the number of flexible layers per gate. Rank width is a different quantity. Neither that review nor these computations verify the new asymptotic deduction independently.

## Reproduction

[The exact test](rise.py) visits all 168 increasing Boolean functions on four bits. With widths one and two and several mask densities and error thresholds, it checks 2538 compressions, including 5741 gained and 2904 lost word occurrences and 4505 maximizing subset choices. It checks the conditional split and the residual spread inequality, including ties. A separate surrogate with two minimal true pairs tests 121296 background cuts and 22743 rounds for all 7581 increasing three-valued ranks. It compares the weighted events with expected increments using integers. These examples do not meet the large-length parameter assumptions.

[Rise.lean](Rise.lean) verifies three finite steps. For `Scalar.Rise.selectCore` count the $`N=m^c`$ coefficient draws. Use for each set the count of draws in $E$ matching a term containing that set, zero above size $2d$. The lemma proves existence of a maximizing choice with size at most $d$ and the conditional spread inequalities from the count bounds. For `Scalar.Rise.split`, if the mask density is $`a/(a+b)`$, the total weight of splits at a one is $`a^2+2ab`$ and the weight retaining it in the first mask is $`a^2+ab`$. The lemma bounds their powers for any matched term. For `Scalar.Rise.width` clear denominators on the whole finite path space, summing rank over paths at each time. The lemma bounds the sum of the good path counts by width times path count. Axiom reports give `propext` and `Quot.sound` in all three cases, and `Classical.choice` for the first. The distributional identifications, application of the external hitting estimate, circuit proof and asymptotics are by hand.
