# Negative literals on one accepting proof of the fixed seed

**Claim.** On a suitable strip of dense weights, some yes input forces every accepting proof of every paid signed implementation of the seed to use $`\Omega(c)`$ distinct negative positions. This remains true **outside** any member of a prescribed collection of small constant-density pools. Both the collection and the implementation list may have $`2^{o(c)}`$ members of size $`2^{o(c)}`$. We give an exponentially small exceptional probability. It will let us choose a single hard input even after allowing for many subsequent deletions and changes of proof.

Here $`c=\Theta(\sqrt m/\log m)`$ in the [fixed Kardeş seed, v1, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6). At the K3 lengths $`L=\log n`$, $`m=\Theta(L^2(\log L)^3)`$, this is $`\Theta(L\sqrt{\log L})`$. In particular a list of $O(L)$ negatives on each such yes input fails at every fixed ambient polynomial price. The signed source is an implementation on complementary literals. We use only one-sided correctness there. We impose no condition on its output when the two signs are inconsistent.

## Setup and exact scope

Use binary AND and OR, free constants, wires and fan-out. A signed DAG is a positive DAG $P$ on $m$ positive input bits and $m$ negative literal bits. An ordinary DAG gives one at cost at most twice its size by propagating both signs and interchanging them at NOT gates. Identify bit vectors with their supports. A proof at $z$ chooses a true child at each visited OR and both children at each visited AND, ending only at true inputs or one. With a shared DAG it is equivalent to request a set $T$ of negative positions with

```math
T\subseteq[m]\setminus z,\qquad P(z,T)=1 .
\qquad (1)
```

The negative inputs in $T$ are one, all others zero. Any proof using only those negatives still works. Conversely backtracking through true gates supplies such a proof. Charge repeated uses of a literal just once when counting requests. Different inputs may use different proofs, with no fixed rule for breaking ties.

Let $Y$ be the image of a uniform polynomial of degree below $c$ on $`1,\ldots,k`$ in the prime field of order $m$. Use $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`\Delta=k/2-c\log m=\Omega(k)`$, the margin in [Cavalar, Kumar and Rossman, v2, proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12), abbreviated CKR. Logs are binary. The seed $h$ accepts sets containing such an image of size at least $k/2$. We sample without conditioning on validity. The evaluations are $c$-wise independent and uniform by interpolation. For any $j$ fixed distinct coordinates with $`j\le c`$ their simultaneous inclusion has probability at most $`(k/m)^j`$, by assigning them to evaluation points. The expected number of colliding pairs is $`\binom k2/m=O(1)`$, so $Y$ qualifies with probability $`1-o(1)`$.

Fix $`\mu=1/128`$. For all sufficiently small fixed $`a\gt0`$ the following holds for some fixed $`\delta,\xi,\zeta\gt0`$. Let $`D\subseteq B\subseteq[m]`$, $`|D|\ge\mu m`$, $`E\subseteq B\setminus D`$ with $`|E|=o(k)`$, and $`A\subseteq D`$ with $`|A|\le\delta m`$. All these sets are fixed before sampling. Let $R$ be independent bits of density $`\rho\in[a,4a]`$, independent of $Y$. Write

```math
z=(Y\cap D)\cup(R\cap B)\cup E .
\qquad (2)
```

Here $B$ is the remaining domain, $D$ the part still allowed to contain the random image, $E$ extra fixed ones and $A$ the pool where negative literals are free for this test. Fix $P$ of size at most $`2^{\xi c}`$. Require only that on complementary signs, for $`x\subseteq B`$,

```math
|x|\ge\mu m/8,\quad h(x)=0
\quad\Longrightarrow\quad P(x,[m]\setminus x)=0.
\qquad (3)
```

In particular honest implementations of $`h|_{[m]\setminus B=0}`$ qualify. The estimate is

```math
\Pr\big[\exists T\text{ satisfying (1) with }
|T\cap(D\setminus A)|\le\zeta c\big]\le 2^{-\zeta c}.
\qquad (4)
```

The constants are uniform for the displayed ranges, given a common $o(k)$ bound. The same statement, reducing constants, holds for $R$ a uniform set of any fixed size $r$ in $`[am,4am]`$. Condition the product law at $`\rho=r/m`$ on its modal count $r$, an event of probability at least $`1/(m+1)`$.

Condition (3) concerns the **signed source**, before any replacements. The final positive simulator can be required to reject just at its upper no endpoint. A signed gate list itself promised correct only on two exact layers may violate (3). Below we also give the alternative forced on such a list.

## Why disclosing the pool does not identify the image

Put $`V=D\setminus A`$ and expose the observation $`O=(Y\cap A)\cup(R\cap A)`$ and all filler bits outside $A$. We need a bound for lists chosen *after* seeing this information. It does not follow by treating the remaining evaluations as independent. Take an even $`u=\Theta(c)`$ with $`u\le c/4`$, with the constant made sufficiently small below. Set $`\lambda=\log m`$, $`q=\lceil\log\lambda\rceil`$ and $`J=C_0 u\lambda`$ for a fixed absolute constant $`C_0\ge1`$.

**Adaptive list estimate.** For $`u/2\le\ell\le u`$, choose at most $`J^\ell`$ sets of size $`\ell`$ in $V$ as any function of the observation and exposed bits. The probability that one is contained in $Y$ is $`2^{-\Omega(c)}`$. This is for one list rule. A union bound will handle the paid gates.

Fix the exposed bits outside $A$, which are independent of the other random variables. Take a small constant $`b\gt0`$ and truncate to $`\mathcal G=\{|Y\cap A|\le bk\}`$. If $`\delta`$ is sufficiently small relative to $b$, failure costs $`2^{-\Omega(c)}`$. Indeed, count $c$-subsets of evaluation points falling in $A$. The probability is at most $`\binom kc\delta^c/\binom{\lceil bk\rceil}c\le(2\delta/b)^c`$. We count even repeated evaluations at distinct arguments. No conditional independence is needed.

Use an independent reference observation $O_0$ of density $`\rho`$ on $A$. The likelihood for forcing the planted positions in $A$ to one is

```math
L_Y(o)={\bf1}[Y\cap A\subseteq o]\rho^{-|Y\cap A|}.
```

For a fixed $`\ell`$-set $`T\subseteq V`$ define $`f_T(o)=\mathbb E_Y[{\bf1}_{\mathcal G}{\bf1}[T\subseteq Y]L_Y(o)]`$. These are unnormalized joint weights under the reference law. For any chosen list $`\mathcal L(o)`$, a union bound and Hölder on the product of the reference law and counting measure give

```math
\mathbb E_{O_0}\sum_{T\in\mathcal L(O_0)} f_T(O_0)
\ \le\ (J^\ell)^{1-1/q}
  \left(\sum_T\mathbb E_{O_0} f_T(O_0)^q\right)^{1/q}.
\qquad (5)
```

Expand the moment for one fixed $T$ using $q$ independent images $`Y_1,\ldots,Y_q`$. Integrating the product of likelihoods over $O_0$ gives exactly

```math
\rho^{|\bigcup_i(Y_i\cap A)|-\sum_i|Y_i\cap A|}
=\prod_{i=1}^q\rho^{-|Y_i\cap U_{i-1}|},
\qquad U_{i-1}= A\cap\bigcup_{j\lt i}Y_j .
\qquad (6)
```

For any fixed $`U\subseteq A`$ with $`|U|\le qk`$, write $`s=|Y\cap U|`$, $`r_0=\lfloor c/2\rfloor`$. We claim

```math
\mathbb E_Y[{\bf1}_{\mathcal G}{\bf1}[T\subseteq Y]\rho^{-s}]
\le (k/m)^\ell \exp(O_a(q)).
\qquad (7)
```

For $`s\lt r_0`$ expand $`(1+(\rho^{-1}-1))^s`$. At order $j$ the expectation of $`{\bf1}[T\subseteq Y]\binom sj`$ is at most $`\binom{|U|}j(k/m)^{\ell+j}`$, since $T$ is disjoint from $U$ and $`\ell+j\le c`$. Summing gives a factor at most $`\exp(|U|k/(am))=\exp(O_a(q))`$ beyond $`(k/m)^\ell`$. For the remaining part $`s\ge r_0`$, the same factorial moment at order $`r_0`$ and the truncation give a factor bounded by

```math
a^{-bk}\left(\frac{\mathrm e q k^2}{m r_0}\right)^{r_0}.
```

The log of the power on the right is $`-\Omega(c\log m)=-\Omega(k)`$. Choose $b$ small relative to $a$ and the fixed seed constants, then $`\delta`$ small relative to $b$. This proves (7). Iterating (7) from the last image to the first in (6) bounds the moment by $`(k/m)^{q\ell}\exp(O_a(q^2))`$. Inserting at most $`\binom m\ell`$ choices of $T$ into (5) yields

```math
\exp(O_a(q))\left[
  J\frac{k}{m}\left(\frac{\mathrm e m}{\ell J}\right)^{1/q}
\right]^\ell .
\qquad (8)
```

For any fixed choice of $`u/c`$ up to rounding, $`m/(\ell J)=O(\lambda)`$ and the powered factor is at most four eventually. Make $u/c$ small enough that $`Jk/m\le1/16`$. Since $`q=o(c)`$, this gives the claimed bound. The growing moment order in (5) absorbs the choice of minterms depending on the disclosed pattern.

## Turning a short proof into a positive test

First suppose **no** negative position in $V$ is used. At a fixed observation and fixed outside fillers, hardwire the positions off $V$ to their exact signs in (2). For each $`i\in V`$ use the positive bit $`x_i\lor{\bf1}[i\in R]`$ and negative bit zero. Call the resulting positive circuit $G$. Its size is at most the source size plus $m$. All choices here depend only on the disclosure, not on the unknown part of $Y$. At $x=Y\cap V$, the hypothesized proof implies $G(x)=1$.

Evaluate the **same** $G$ on an independent uniform subset $N$ of $V$. By positivity in the negative wires, this output is bounded by the full signed evaluation at

```math
x'=(Y\cap A)\cup(R\cap B)\cup E\cup N .
\qquad (9)
```

Since $`|V|\ge\mu m/2`$, $`|N|\lt\mu m/8`$ has probability $`\exp(-\Omega(m))`$. On $`\mathcal G`$, after fixing $Y$ and averaging over all fillers and $N$, the probability of $h(x')=1$ is at most

```math
m^c\big((1+4a)/2\big)^{k/2-bk-|E|}=2^{-\Omega(k)}.
\qquad (10)
```

Indeed, at most $`bk+|E|`$ positions are forced and all other inclusion probabilities are independent and at most $`(1+4a)/2`$. First take $a$ small by the fixed margin $`\Delta`$ and then reduce $b$ as needed. Thus (3) bounds the joint probability of $`\mathcal G`$ and $G(N)=1$ by $`2^{-\Omega(k)}`$. This estimate averages over the observation. It makes no uniform claim for every disclosed pattern.

Apply the closure and trimming of [CKR, Lemmas 2.10–2.12, 2.16 and 2.18](https://arxiv.org/pdf/2012.03883v2#page=8) to each resulting positive $G$ on $`|V|`$ variables. Use cutoff $u$ for this analysis, leaving the seed degree $c$ unchanged. Here are the properties used.

* At each binary gate combine the two approximants, close, and trim to minterms of size at most $u/2$. Before trimming there are at most $`J^\ell`$ minterms of each size $`1\le\ell\le u`$ for a fixed sufficiently large $C_0$. No larger minterms arise because the children are trimmed and closure adds only short generators. Simplify constants first.
* On uniform $N$, closure gives at most $`|V|^{-u}`$ false-positive probability per gate and trimming can only reduce it. Thus the final approximant $G'$ satisfies $`\Pr_N[G'(N)=1]\le \Pr_N[G(N)=1]+s_G |V|^{-u}`$ for each disclosure, with $`s_G`$ the gate count. If $G'$ is nonzero its acceptance probability is at least $`2^{-u/2}`$, by one surviving minterm, including the empty one.
* If $G$ accepts a word and $G'$ rejects, some gate lost the word by trimming. Otherwise induction from the inputs preserves its acceptance. Such a loss requires a minterm of size between $u/2$ and $u$ contained in that word. These minterm families can depend on the disclosure, so the ordinary unconditioned positive error estimate cannot simply be applied.

It follows from (10) and the second item that

```math
\Pr[\mathcal G,\ G'\ne0]
\le 2^{u/2}\left(2^{-\Omega(k)}+(2^{\xi c}+m)|V|^{-u}\right)
=2^{-\Omega(k)} .
\qquad (11)
```

On the other hand, the adaptive list estimate on the gate minterms bounds the chance of a lost positive by $`(2^{\xi c}+m)(u+1)2^{-\Omega(c)}`$. Choose $`\xi`$ sufficiently small. Adding the truncation error proves $`2^{-\Omega(c)}`$ for a proof confined to negative positions outside $V$. No collection of circuits indexed by unknown data has been installed for free. The conditional positive circuits here are used for a counting contradiction.

**Allowing extra requests.** Prove the zero-extra bound just obtained for pools of size at most $`2\delta m`$, reducing $`\delta`$ first. Add a uniform $`\lfloor\delta m\rfloor`$-subset of the remaining active positions to $A$. Given any successful proof with at most $t$ extra distinct negatives, for $`t=o(m)`$ this catches them all with probability at least $`(\delta/2)^t`$, by sampling without replacement. Choose one successful proof before that sampling. Every fixed enlarged pool has the zero-extra bound. Averaging and taking $`t=\lfloor\zeta c\rfloor`$ with $`\zeta`$ sufficiently small proves (4). This is a count of proofs through an event, with no factor for their possibly enormous number.

## A dense yes and the endpoint distinction

Take $`D=B=[m]`$, $`E=\varnothing`$. Use an independent random permutation for the filler prefixes $R_r$. For each $r$ in $`[am,4am]`$ use (4) for the uniform prefix of size $r$, then union bound over the prefixes and the prescribed implementations and pools. With probability $`1-o(1)`$ the image is valid and none of the short-proof events occurs. For each integer $p$ in $`[2am,3am]`$, some prefix has $`|Y\cup R_r|=p`$ since the size grows by at most one per step and $k=o(m)$. This gives the dense yes in the claim. Implementations can be chosen separately for each weight if charged in the list.

If the signed source itself has only an exact upper-layer promise, retain the adaptive list proof and replace the first term inside (11) by $`\Pr[\mathcal G,\ G(N)=1]`$. A frequent confined proof then forces substantial acceptance on the high distribution (9). In particular, if $`\Pr[\mathcal G,\ G(N)=1]\le 2^{-u}`$, the zero-extra conclusion still holds. The quantity is bounded by the corresponding signed acceptance probability. Thus an escape needs high acceptance away from the desired layers or a different proof structure. A positive separator limited to two endpoints could simply be ORed with the threshold above the upper endpoint. It then accepts all heavier words with no negative requests. This explains why (3) cannot be silently inferred from endpoint behavior.

## Verification

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests
python3 -B "$p/moments.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Requests.lean")
```

[Exact integer replay](moments.py) sums over all polynomials of degree below two modulo five and below three modulo seven. It compares the observed likelihood calculation against repeated unions of independent images for orders one through four. It also checks the joint inclusion bound and (5) on optimal short lists chosen separately for each observed pattern. There were 566 parameter cases and 12,776 exact moment identities. In 462 cases the best adaptive singleton had strictly greater mass than the best fixed singleton. These small examples test the accounting only.

[Requests.lean](Requests.lean) checks the allowed-pool equivalence, upper domination and local loss implication on unfolded expressions in Lean 4.19.0. The first three axiom reports are empty and `firstLoss` uses `propext`, `Classical.choice` and `Quot.sound`. Unfolding is semantic. The positive restriction does not unfold the charged circuit. The probability argument, application of CKR and asymptotics remain hand proofs.
