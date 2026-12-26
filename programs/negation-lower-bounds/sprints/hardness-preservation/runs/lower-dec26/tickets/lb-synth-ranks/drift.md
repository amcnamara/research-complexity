# How often can the reviewed pair occur?

**Candidate obstruction for HOST.** In a long [alternating list](alternation.md) on the K3 seed, at most $`O_C(\log n)`$ forward links can be obtained from the two [reviewed width laws](https://github.com/amcnamara/research-complexity/blob/12d0c1f184602eefdad603c6b6ddf44efb884b73/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-width/review.md) by common positive circuits of size $`n^C`$. This remains true with polynomial products, a different map at every such link, random choices of the map, and small perturbations. In particular these links are a vanishing fraction of the $`\Theta(m/\log n)`$ required in that test. Even using the pair just once as a **signed** obstruction at this width fails. A single coordinate already gives too large a reverse gap.

The reason is quantitative. Passing the width test after a common map forces the no side to gain $`\Omega_C(m/\log n)`$ in expected Hamming weight. In a list where all directed gaps are tiny there is almost no way to lose weight. The reviewed proof alone gives an error tending to zero, which need not suffice for this calculation. We first sharpen its final step.

## A small-term comparison

Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`m=\Theta(L^2\ell^3)`$ for the fixed prime size. Use the same seed $h$, evaluation count $`k=\Theta(\sqrt m)`$ and degree cutoff $`c=\Theta(k/\log m)`$ with $`c\log_2 m\le(1/2-\gamma)k`$ for fixed $`\gamma\gt0`$. Let $Y$ be the set of the first $k$ values of a uniform polynomial of degree below $c$, including short images. Let $N$ be the union of two independent product subsets each of density $1/16$. Thus $N$ is product with density $`p=31/256`$. As in [CKR v2, Lemma 2.5](https://arxiv.org/pdf/2012.03883v2#page=7), interpolation and a union bound give

```math
\Pr[A\subseteq Y]\le \theta^{|A|},\qquad \theta=k/m,\qquad |A|\le c.
```

Let $f$ be a disjunction of positive terms of size at most $`v\le c`$. Put $`\alpha=\Pr[f(Y)=1]`$ and $`z=1/p-1`$. Then

```math
\alpha+(1+z\theta)^v-1\le 1
\quad\Longrightarrow\quad \Pr[f(N)=1]\ge\alpha .
\qquad (3)
```

On each accepting $Y$ select any one true term. Let $`w_T`$ be the **unconditional** mass selecting $T$, so the weights sum to $`\alpha`$. Set

```math
V_T(X)=p^{-|T|}\mathbf 1_{\{T\subseteq X\}},\qquad W(X)=\sum_T w_T V_T(X).
```

Independence under $N$ gives $`\mathbb E V_T(N)=1`$ and $`\mathbb E[V_T(N)V_U(N)]=p^{-|T\cap U|}`$. For each selected $T$, expand over subsets of the intersection. The empty subset contributes just $`\alpha`$. For every other $`A\subseteq T`$, the mass of selected terms containing $A$ is at most $`\theta^{|A|}`$, since they lie in the drawn $Y$. Hence

```math
\sum_U w_U p^{-|T\cap U|}
=\sum_{A\subseteq T} z^{|A|}\sum_{U\supseteq A}w_U
\le\alpha+(1+z\theta)^{|T|}-1\le1.
```

Thus $`\mathbb E W(N)^2\le\alpha=\mathbb E W(N)`$. Pointwise $`2W\le W^2+f`$ by the square of $W-1$ on acceptance, and $W=0$ otherwise. This proves (3) even at zero mass. There is no independence assumption on the selection events.

## Exponentially small directed error

Use [the verified revision of the nested multislice estimate](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/tradeoff.md) and [CHECK's proof with constants](https://github.com/amcnamara/research-complexity/blob/12d0c1f184602eefdad603c6b6ddf44efb884b73/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-width/review.md#scales-and-the-gate-invariant). Each gate is an increasing bit on an arbitrary list of positions, zero below some integer $a$, one above $a+d$, arbitrary subject to monotonicity in between. Repetitions count in weight. Binary AND and OR are included. Count each gate once, with wires and constants free. Use $H=5$, $`w=\lfloor\eta_0 k/\lceil\log_2 m\rceil\rfloor`$ for the same small fixed $`\eta_0`$, and

```math
B=w\lceil\log_2 m\rceil,\qquad
v=\min\left\{w,\left\lfloor\frac{B^2}{256H(d+1)}\right\rfloor\right\}.
```

Suppose $`v\to\infty`$. For every deterministic such circuit $G$ of size $`s\le2^{v/8}`$ that proof supplies an output label $f$ of term size at most $v$. Its two separate error bounds are

```math
\Pr[G(Y)=1,f(Y)=0]\le s2^{-v/4},\qquad
\Pr[f(N)=1,G(N)=0]\le s2^{-62v}.
```

If $f$ accepts the empty word it is one on all $N$. Otherwise the extension count at the empty base in the review gives $`\alpha\le v/(256HB)=o(1)`$. Also $`v\theta\le w k/m=O(1/\log m)`$, so (3) applies eventually. Either way the final label contributes **no positive gap**. It follows that

```math
\mathbb E G(Y)-\mathbb E G(N)\le s(2^{-v/4}+2^{-62v}).
\qquad (4)
```

The error reduction from (3) is proposed here. The earlier CHECK confirmation stops before this step.

We may also condition $Y$ on acceptance and $N$ on rejection. The change costs at most $`2^{-\Omega(k)}`$ in (4). Indeed the [HOST collision estimate](https://github.com/amcnamara/research-complexity/blob/0d9447e2abc5cd42cccce0f0bbf6b3618b9ce922/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/faces.md) pairs equal positions in each fibre when the image is too short. For $`r=\lfloor c/2\rfloor`$ this supplies $r$ disjoint pairs eventually, and the failure probability is at most $`k^{2r}/(2^r r! m^r)=2^{-\Omega(k)}`$ by independence at $2r$ points. A too-short image cannot contain an eligible one. For $N$ the bound is $`m^c p^{k/2}\le2^{-k}`$. Here $`k/L\to\infty`$. This use of exponentially rare events avoids accumulating a large loss over many conditioned copies.

## The cost of a forward link

Fix any $`C,J\gt0`$. Choose a sufficiently small **constant** $`\delta=\delta(C,J)\gt0`$ and take

```math
d=\lfloor\delta m/L\rfloor,\qquad e=d+1.
```

Consider one common map to $m$ output bits, given by a positive DAG with at most $`n^C`$ gates. It may even use the preceding nested gates with span at most $d$. The two input laws are products of at most $`n^C`$ independent copies, with each copy changed from $Y$ to $N$, either with or without the indicated input conditioning. Permit any extra common independent random input and any common input-independent mixture of maps obeying these caps.

Append **one** gate to the map for each separate test. We use the clip $`F_{a,d}`$ of $h$ that is zero below weight $a$, agrees with $h$ at weights $`a,\ldots,a+d`$, and is one above. This is an admissible gate because $h$ is increasing. We require no positive implementation of $h$ to use this gate in (4).

The directed gap of every such test on the transformed laws is at most $`n^{-J}`$ eventually. To see this, replace the input copies one by one. Freeze the common randomness and all other copies. What remains now has one seed input, span at most $d$ and size at most $`n^C+1`$. For the displayed $v$ above we can ensure

```math
v\ge 8(2C+J+3)L
```

eventually, since $`w/L=\Theta(\sqrt\ell)`$ and $`B^2/m`$ is bounded below by a fixed positive constant independent of $d$. This covers both the size cap in (4) and the sum of the errors over all replacements. Average over the fixed inputs. Sharing, repeated input positions and different choices of map on different links are allowed. A change of the map **between signs** of one pair would break the argument.

Let $P,Q$ now be laws supported on actual yes and no words respectively. Assume that the sum of their total variation distances from the two map outputs is at most $`\rho`$. In particular one can condition outputs of the right respective signs at the cost of their total failure probabilities. For $`X\sim P`$, $`Z\sim Q`$, write $`\Delta=\mathbb E|Z|-\mathbb E|X|`$. On these supports the same clipped predicate tests **different** tails. Thus for every $`1-e\le a\le m`$,

```math
\Pr[|X|\ge a]\le \Pr[|Z|\ge a+e]+\eta,
\qquad \eta=n^{-J}+\rho.
```

Summing over $a$ gives the exact drift bound

```math
\Delta\ge e-(m+e)\eta . \qquad (5)
```

The $e$ nonpositive starts contribute one each on the left. All other terms on the left sum to the mean yes weight. The tails on the right sum to the mean no weight, including the vanishing terms beyond $m$. No coupling is assumed.

## Two consequences

Take $J=1$ and $`\rho=o(1/L)`$ uniformly. Then (5) gives $`\Delta\ge e/2`$ eventually.

* **Alternating laws.** Suppose every link in a list of length $t+1$, $`t=O(m)`$, has forward-in-list gap at most $`1/n`$ for every positive test at the proposed price. All coordinate wires are available. Thus even on an unmarked link, including a no-to-yes link, mean weight increases by at least $`-m/n`$. Mark any $r$ yes-to-no links of the preceding form. The total increase is at most $m$. Hence $`re/2\le m+(t-r)m/n`$, giving $`r=O_C(L)`$. This is $`o(m/L)`$ since $`m/L=\Theta(L\ell^3)`$. Increasing couplings on intervening links only strengthen the conclusion.
* **One signed pair.** Let $`a_s`$ be the greatest gap from $P$ to $Q$ over positive tests of size at most $s$, and $`b_s`$ the greatest gap from $Q$ to $P$. A coordinate gives $`b_s\ge\Delta/m=\Omega_C(1/L)`$. A violation of $`(u+1)a_s+u b_s\ge1`$ at $`u=\Theta(m/L)`$ would need $`b_s\lt1/u=O(L/m)`$, since constants give $`a_s\ge0`$. Even averaging over choices of common maps cannot produce such a violation. The admissible maps already allow such mixtures.

More generally take **any** yes and no laws one wants to use. If their drift is at most $D$, the same sum shows there is a clip of $e$ consecutive weights with gap at least $`(e-D)/(m+e)`$. For a proposed signed violation we have $`D=m/u`$. Taking $`e=\lceil 3m/u\rceil`$ at the target width locates a test on $`O(L)`$ weights with gap strictly greater than $`1/(u+1)`$ for all large $u$. It must cost more than $s$. This observation alone does not give the laws.

The argument rules out a particular source of witnesses. General laws can have small drift. Conditioning that changes mass substantially, correlating the source copies across the replacement steps, using different maps for the two signs, or superpolynomial preprocessing is outside this claim. In particular [HOST's adaptive leaf measures](https://github.com/amcnamara/research-complexity/blob/c52e5647a0efcd3f367b3b552a714ac5f5a94e26/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/restriction.md) depend on the probe answers and reweight the positive law. Their high-order moment bounds are different from (3). No decision about their power follows from this obstruction.

## Checks and limits

[Drift.lean](Drift.lean) uses the same Mathlib build as [the finite criterion](verification.md#replay-from-the-repository-root). In the recipe there, also run the following command inside the upstream project with `ticket` absolute.

```sh
lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Drift.lean"
```

`rowBound` checks the intersection expansion with the containment and smallness hypotheses. `dominate` checks the second-moment comparison assuming normalized terms and the weighted joint moment bound. The calculation of those moments from product probabilities is by hand. `advance` sums the two shifted tails for normalized laws. `capacity` checks the telescope for an arbitrary marked subset. All four declarations passed, with only `propext`, `Classical.choice` and `Quot.sound`. The gate estimates from the pin, product replacements, asymptotics and application to polynomially priced tests are hand arguments. Independent review and priority are open.

Run `python3 -B drift.py` in this directory. [The finite test](drift.py) compares direct integration to the intersection calculation for 2,900 choices on five bits. Of 2,376 satisfying the row premise, 440 have repeated selected witnesses. It also checks a small-density failure without that premise, 436,490 tail shifts with 1,286 equalities and 7,501 marked lists with 15 equalities. These finite models test the inequalities independently of the seed onset.
