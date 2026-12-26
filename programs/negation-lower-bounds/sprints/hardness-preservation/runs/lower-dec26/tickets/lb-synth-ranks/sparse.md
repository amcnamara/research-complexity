# What changes with the sparse masks?

**Answer for the hour-two comparison.** The drift identity (5) in [the fixed-density argument](drift.md) needs only the directed gaps of the clipped tests. Its proof of those gaps uses two masks of density $1/16$. [HOST at a403ae523](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md) uses two masks of vanishing density. Small directed gaps for ordinary positive circuits alone do not give the hypothesis about an additional flexible gate. Reusing (4) unchanged would therefore leave a gap.

For HOST's own additions, direct counting gives the matching order of possible forward links. Below I also give a **separate candidate bound** for arbitrary common positive preprocessing, including polynomial products. It bypasses the extra gate. With $`L=\log_2 n`$, $`\ell=\log_2 L`$, the resulting upper bounds on the number of links are

| Source and transformation | Bound |
|---|---|
| HOST sparse additions with a constant fraction free in expectation | $`O_A(\ell^{3/2})`$ |
| HOST sparse pair, arbitrary common positive binary DAG at the matched price | $`O_A(\ell^{5/2}\log\ell)`$ |
| CHECK fixed density, common polynomial DAG even with the [specified nested gates](drift.md#the-cost-of-a-forward-link) | $`O_A(L)`$ |

The first two allow HOST's $`\Theta_A(\ell^{3/2})`$ steps. All are $`o(m/L)`$. These are limitations on producing [alternating witnesses](alternation.md), with every intervening gap on coordinate wires at most $1/n$ and $`O(m)`$ links. They give no upper bound on rank width.

## HOST and the extension to arbitrary tests

Use the same $m,k,c,Y,h$ as in [the fixed-density proof](drift.md). Put $`\theta=k/m`$, choose a fixed $`A\gt0`$, and take

```math
d=\max(4,\lceil AL\rceil),\qquad
p=2^{15}d\theta,\qquad U=V_1\cup V_2,\qquad
R=\lfloor1/(8\theta)\rfloor,\qquad \eta=2^{-6d}.
```

Here $d$ is a log size and term width. Each $`V_i`$ is an independent product mask of density $p$, so $U$ has density $`q=2p-p^2`$. Eventually $`2d\le c`$, $`p=\Theta_A(\ell^{-3/2})`$. Use [Sheshadri v2, Theorem 7](https://arxiv.org/pdf/2608.07611v2#page=11) throughout. A law on sets of size at most $b$ with containment bounded by $`R_0^{-j}`$ for every specified nonempty $`j`$-set has some support member contained in a density-$`p`$ product sample with probability greater than $`1-\epsilon`$ when $`p R_0\ge256\log_2(2b/\epsilon)`$. In particular $`pR\ge2^{11}d`$ suffices for $`b=2d`$ and error $`\eta`$.

The [two local errors at HOST (4) and (5)](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md#a-one-sided-estimate-at-small-density) are independent of universal acceptance. Thus for **any** positive binary circuit $G$ of size at most $`2^d`$ its DNF label $D$ of width $d$ satisfies

```math
\Pr[G(Y)=1,D(Y)=0]\le2^{-2d},\qquad
\Pr[D(U)=1,G(U)=0]\le2^{-4d}.
\qquad (6)
```

Indeed a miss at a binary operation selects a term of length at most $2d$ on the missed event. Maximizing scaled containment forces a core of size at most $d$ when that event has mass at least $`8^{-d}`$. Hitting the residual would have added the core. A spurious gain retains a matching short term in the first mask with conditional probability at least $`2^{-d}`$, after which the other mask pays error $`\eta`$. A first error of the relevant sign costs at most one charge per original gate.

**Disjoint dilution, proposed by the supervisor.** Write $`Y^+`$ for the valid image law, with conditioning mass $`v\ge1/2`$. Put $`a=\Pr[D(Y^+)=1]`$. If $a=0$ the comparison holds. Otherwise choose one matched term conditional on acceptance and place it on a uniformly random one of $`K=\lceil 1/(4a)\rceil`$ disjoint copies of the coordinates. For $`1\le j\le d`$, every specified $`j`$-set has containment probability at most

```math
\frac{\theta^j}{Kav}\le8\theta^j\le R^{-j}.
```

A set meeting two copies has probability zero. A hit on this enlarged space implies $D$ accepts on one copy of a density-$`p`$ mask. By the union bound $`K\Pr[D(U)=1]\ge1-\eta`$, using domination by $U$. When $K=1$ this is at least $`a-\eta`$ on one copy. When $`K\gt1`$, $`Ka\le 1/4+a\le1/2`$, so a single copy even attains $a$. Together with (6),

```math
\mathbb E G(Y^+)-\mathbb E G(U)\le 2^{1-2d}+\eta+2^{-4d}.
\qquad (7)
```

This is one pair of laws for all tests. Positive coordinate pinning and adjoining the **same** independent background preserve the inequality. Taking $d$ with a larger fixed coefficient if needed covers inverse polynomial errors at any fixed test exponent. The copies in the proof only certify a probability inequality. They consume no input slots in the seed.

For the forward link $`X\cup Y^+`$ to $`X\cup U`$ with $X$ independent, the increase in mean weight is exactly

```math
\mathbb E[m-|X|]\left(q-\frac{\mathbb E|Y^+|}{m}\right).
```

Translation of the output values of the polynomial preserves validity, hence all its coordinate marginals agree. Since $`|Y^+|\le k`$, the increase is $`\Theta_A(dk)`$ if the expected number of free positions is $`\Omega(m)`$. HOST's walk takes $`\lfloor1/(4p)\rfloor`$ rounds. The no sides have product density at most $1/2$, so conditioning on actual rejection costs at most $`2^{-\gamma k}`$ per link by a union bound. The next yes law contains the previous unconditioned no word under the natural coupling. Thus reverse error after conditioning is at most that same loss, while conditioning changes the weight estimate by $`o(1)`$. Summing the increases gives the first row of the table. The walk and (7) realize that order, taking the coefficient of $L$ in $d$ at least one for error $1/n$.

## A separate bound for common positive maps

Let one map with $m$ output positions use at most $`2^d`$ binary positive gates in total. Both laws use this same map. The input can be a polynomial number of independent copies of $Y$ on one side and of $U$ on the other side. Conditional on any shared external randomness, the map is fixed. Denote the output laws by $P,Q$ and the mean weight difference, no minus yes, by $`\Delta`$. If their combined wrong-sign probability is at most $1/8$, then

```math
\Delta=\Omega\!\left(\frac{dk}{\log m\,\log(2/p)}\right).
\qquad (8)
```

Here either input law may be conditioned on all copies having the intended sign. Both changes cost $`n^{-\omega(1)}`$ by the [collision bound](https://github.com/amcnamara/research-complexity/blob/0d9447e2abc5cd42cccce0f0bbf6b3618b9ce922/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/faces.md) and $`q\le1/2`$ eventually. We show the bound before input conditioning with room in the constants. Its consequence for exact forward links survives total variation error $`o(1/L)`$ on the outputs, since then the loss in drift is $`o(m/L)`$, smaller than (8).

The argument combines HOST's short labels with [COPY's first-promotion test](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/tradeoff.md#first-added-conjunction) and [reduction of long terms](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md#longer-terms-with-only-partial-spread). The new feature is to pay for **length on the image side by mass on the mask side** after a second closure with error depending on the promoted size.

### Close each output label again

Fix the external randomness. Write $Y,U$ also for the respective unconditioned products. A prescribed set of size $`j\le c`$ still has containment at most $`\theta^j`$ on $Y$, by independence between copies. The two masks are product across the entire input. Thus (6) applies verbatim to each output $`G_i`$ of the map, with label $`D_i`$. Constants and wires can be kept exactly.

Starting at $`D_i`$, whenever the current bit $F$ is false on a set $S$ of size $`0\le j\le d`$ and

```math
\Pr[F(S\cup V_2)=1]\gt1-\epsilon_j,\qquad
\epsilon_j=m^{-6}4^{-j},
```

add the conjunction on $S$ by OR. Stop at stability and call the result $`H_i`$. These are auxiliary DNFs of width at most $d$. There are finitely many possible sets and all choices precede sampling.

On $`H_i(U)=1,D_i(U)=0`$, take the first promoted set contained in $U$. For one of size $j$ the conditional probability that it lies in $`V_1`$ is at least $`2^{-j}`$. If retained, it is also the first promoted set contained in $`V_1`$ and the function immediately preceding its promotion is false on $U$. Fixing $`V_1`$ first makes this choice independent of $`V_2`$. For a first set of size $j$ the probability of the latter failure is at most $`\epsilon_j`$ by monotonicity and the promotion rule. Hence

```math
\Pr[H_i(U)=1,D_i(U)=0]\le\sum_{j=0}^d 2^j\epsilon_j\le2m^{-6}.
\qquad (9)
```

In particular this avoids multiplying the error by the number of possible cores.

### Charge length to mask acceptance

Put $`\lambda=\lceil\log_2 m\rceil`$, $`\beta_i=\Pr[H_i(U)=1]`$. For each $Y$ accepted by that label, select an inclusion-minimal true term $`T_i\subseteq Y`$ of $`H_i`$. On rejection use length zero with no selected term. For an output whose label is not identically one and $`1\le j\le d`$, let $`a_j`$ be the probability of selecting a term of length $j$. We prove

```math
a_j\le8 x_j^j\beta_i,\qquad
x_j=\frac{j+3\lambda}{32d},\qquad
\mathbb E |T_i|\le\frac{2\lambda}{d}\beta_i .
\qquad (10)
```

Take $`R_j=1024(j+3\lambda)/p`$, so $`R_j\theta=x_j`$. The case $`a_j=0`$ needs no argument. Otherwise maximize

```math
R_j^{|S|} \Pr[|T_i|=j,\ S\subseteq T_i]
```

over sets $S$. If a maximizer has size $`r\lt j`$, condition as in HOST on the displayed event. Removing $S$ gives a law spread at $`R_j`$ by maximality. Sheshadri's bound applies since

```math
pR_j\ge256\log_2(2j/\epsilon_r).
```

Hitting the remainder would make $`H_i(S\cup V_2)`$ true with probability greater than $`1-\epsilon_r`$. Stability forces $`H_i(S)=1`$, contradicting minimality of the selected term. Thus the maximizing set has size $j$. Its score is at most $`x_j^j`$ by containment. In particular $`a_j\le x_j^j`$ and **all** scaled containments have that bound.

Apply the supervisor's disjoint dilution again, now with $`K=\lceil x_j^j/a_j\rceil`$ copies of the conditional selected term. Every nonempty prescribed set has the required spread at $`R_j`$ since $`Ka_j\ge x_j^j`$. A hit with probability greater than half implies $`K\beta_i\ge1/2`$. As $`Ka_j\le2x_j^j`$, we get $`a_j\le4x_j^j\beta_i`$, stronger than required in (10). No cost depends on the reciprocal of a rare selection probability.

For the length sum, eventually $`3\lambda\le d`$, so $`x_j\le1/8`$ and $`8d x_j\le j\lambda`$. The inequality $`j^2\le4^{j-1}`$ gives

```math
d\sum_{j=1}^d j a_j
\le\lambda\beta_i\sum_{j=1}^d j^2(1/8)^{j-1}\le2\lambda\beta_i.
```

Let $I$ index the outputs whose final labels are not identically one. An identically-one label contributes zero to both length and difference of expectations. For each $`i\in I`$ the image-side acceptance costs at least one in length. Write $H$ for the vector of final labels, $G$ for the map, and put $`B=\sum_{i\in I}\beta_i`$. Equations (6), (9) and (10) give, uniformly in the fixed map,

```math
\begin{aligned}
\mathbb E_Y\sum_i |T_i| &\le 2\lambda B/d,\\[0pt]
\mathbb E|G(U)|-\mathbb E|G(Y)| &\ge (1-2\lambda/d)B -
 m(2^{-2d}+2^{-4d}+2m^{-6}).
\end{aligned}
\qquad (11)
```

### A short union would also win on the masks

Assume for this fixed map that $`h(G(Y))`$ and $`h(G(U))`$ have combined wrong-sign probability at most $1/3$. By (6), (9) and monotonicity, $`h(H(Y))`$ accepts with probability above $3/5$ and $`h(H(U))`$ with probability below $2/5$ eventually. Set

```math
b=\left\lfloor\frac{c\log_2(1/\theta)}{4\log_2(2/p)}\right\rfloor
=\Theta(k/\log(2/p)).
```

If $`\mathbb E_Y\sum_i |T_i|\le b/4`$, then with probability at least $1/4$ we have acceptance and the union $T$ of all selected terms has size at most $b$. Include the empty term for a constant one. By monotonicity, every such union forces $`h(H(T))=1`$. Conditional on this event the union has containment at most $`4\theta^j`$ through order $c$ since it lies in $Y$.

Here is the partial-spread step at this vanishing $p$. Draw $`V_1`$. Discard a label $T$ when no member $`T'`$ of the conditional support inside $`V_1\cup T`$ has $`|T'\cap T|\le c`$. The expected discarded mass is at most

```math
p^{-b} 2^b \cdot 4\theta^c\le4\theta^{3c/4}.
```

Indeed forcing a fixed $T$ into a product draw changes point probabilities by at most $`p^{-b}`$. At each resulting word fix any contained member $`T'`$, if one exists. All discarded labels mapping there contain a $`c`$-subset of this same $`T'`$, so a union bound over at most $`2^b`$ choices suffices. A word with no member has no preimages in this calculation.

With probability $`1-o(1)`$ at least half the mass survives. Fix that first mask, choose one eligible $`T'`$ per surviving label and retain $`T'\cap T`$. After normalization these sets have size at most $c$ and containment at most $`8\theta^j\le R^{-j}`$ at each positive order up to $c$, and zero above it. The second independent mask hits this support with probability greater than $7/8$, since $`pR\ge 256\log_2(16c)`$ eventually. A hit completes an original $`T'`$ in $U$, contradicting the upper bound of $2/5$. Hence the length expectation exceeds $b/4$.

By (11) this forces $`B\gt bd/(8\lambda)`$ and drift $`\Omega(bd/\lambda)`$. For a randomized common map with overall combined failure at most $1/8$ (even $1/8+o(1)$), a constant fraction of fixed choices meet the $1/3$ premise. All others have drift at least $`-o(1)`$ by (11). This proves (8). Since $`m/(dk)=\Theta_A(\ell^{3/2})`$, $`\lambda=\Theta(\ell)`$ and $`\log(2/p)=\Theta_A(\log\ell)`$, summing (8) gives the second row of the table. Equivalently even one such pair has some reverse coordinate gap of order at least $`1/(\ell^{5/2}\log\ell)`$ up to constants depending on $A$.

This argument assumes $d$ large enough to cover the entire preprocessing price, and the stated $p$ chosen with that $d$. One cannot enlarge the degree while holding the sparse law unchanged in this proof. No flexible gates, arbitrary changes of law across signs, or adaptive changes of the source distribution are covered by (8). No width bound for general ranks follows from the **cap on links**.

## Verification and scope

[Sparse.lean](Sparse.lean) checks the one-copy and many-copy inequalities (`dilution`), charging rare events (`charge`), and the finite length sum in (10) (`expected`). With the build from [the replay](verification.md#replay-from-the-repository-root) run `lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Sparse.lean"` inside the upstream checkout. All three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The external hitting theorem, probabilistic arguments, application to circuits and asymptotics are hand steps. These are SYNTH deductions using the supervisor's proposal and the cited HOST, COPY and external arguments. They have no independent CHECK verdict or priority claim.

Run `python3 -B sparse.py` here. [Exact three-bit checks](sparse.py) included 308 nonempty saturated promotion schedules with illustrative errors proportional to $`4^{-j}`$, 216 of them multistep. There were 732 split occurrences where the first term on the union differed from the first on the first mask. A separate enumeration over 1,244 choices of support family, intersection cutoff and density verified the lost-mass estimate and the surviving containment bound, with 29,356 changes of witness and 576 losses. The copy inequality passed 3,534 admissible rational cases, 2,988 with padding and three needing slack. No large-length onset is inferred.
