# Pricing the seed when only the report is tested

TIMING · `i20-timing-side-seed` · 20 December 2026 · start `a4d53e6ad`

**There is an exact regularized test at every error tolerance.** It uses private interaction trees, with a pointwise bound on the mass they can contribute to a target cell. After a paid header, the only adversarial choices are one input type and one payoff on empirical input-report counts. The conflict between two input distributions in the [half-overlap example](i20-timing-tolerance.md) therefore cannot by itself cause error dependence here.

An expected-information test on approximate transcripts is weaker. It fails at fixed error even without an observation. At exact fixed blocks an entropy criterion is sufficient by [SYNTH's recycling argument](i20-synth-bins.md). We prove error independence when the observation rows are pairwise identical or disjoint in support, and extend the zero-reverse minimum-forward converse to sublinear feedback. Equality of fixed and vanishing error regions for general overlapping observation rows at intermediate seed budgets remains open.

## Model

Use [the private observation experiment](i20-timing-side.md#region) at `5f5ba1372`, [checked independently](i20-check-side.md) at `9a64d320e`. Alice knows an arbitrary word $`x^n`$. Only Bob sees $`Y^n`$, drawn independently from the finite rows $`A_{x_i}`$. After arbitrary finite interaction Bob produces one report $`Z^n`$ for reuse. At every input word the law **after averaging observations and coins** is tested in TV against the product of rows $`B_{x_i}`$. The joint law with the actual observations is free.

Use independent private tapes and an independent uniform shared seed. Public framing determines the next speaker and stopping from the seed and exchanged bits. Charge every header and every replacement seed bit. Write $`f,r,s`$ for asymptotic caps per site on worst forward bits, worst reverse bits and fixed seed bits, allowing sublinear overhead. Here we price physical resources. The two conditional informations below are lower bounds on communication in their respective directions. All logs use bits unless indicated.

## A finite game with no shared seed variable

Take any one finite experiment, possibly an entire block. Let $`a,b`$ be integer forward and reverse budgets. Recursively build compact sets of stochastic arrays $`D(z\mid x,y)`$.

- Include all arrays depending on $y$ alone at every budget.
- At $`a\gt0`$ include $`\lambda_x D_0+(1-\lambda_x)D_1`$ for any two arrays of budgets $`a-1,b`$ and any choice $`0\le\lambda_x\le1`$.
- At $`b\gt0`$ include the analogous mixtures using $`\lambda_y`$ and arrays of budgets $`a,b-1`$.

Use just this union. Call the result $`\mathcal D_{a,b}`$. These are exactly the private interaction laws at those budgets. At any fixed path, the restrictions on the two independent tapes factor by party given inputs. Thus the next probability is a function only of the path and speaker input and the final kernel depends only on path and observation. Conversely the indicated transitions can be sampled with fresh private randomness. Compactness follows by induction. No random choice of starter from an uncharged shared source enters this recursion.

For seed exponent $c$ and array $D$ put

```math
 P_D(z\mid x)=\sum_y A_x(y)D(z\mid x,y),\qquad
 L_D(x,z)=\min\{P_D(z\mid x),2^c B_x(z)\}.
```

Define the following deficit for any input distribution $p$ and test $`0\le v(x,z)\le1`$.

```math
 \Delta(p,v)=
 \sum_{x,z}p_x v(x,z)B_x(z)
 -\max_{D\in\mathcal D_{a,b}}\sum_{x,z}p_xv(x,z)L_D(x,z).
 \qquad (1)
```

Let $`e(a,b,c)=\max_{p,v}\Delta(p,v)`$. For the actual minimum worst-row TV $`e_{\rm op}`$ at integer resources and any positive integer $g$, set $`w=\lceil\log_2(1+\ln|\mathcal X|)\rceil`$. Then

```math
 e_{\rm op}(a,b,c+4g+w)\le e(a,b,c)+2^{1-g},
 \qquad e(a,b,c)\le e_{\rm op}(a,b,c).
 \qquad (2)
```

Only the external seed length changes. Any such additional bits can instead be sent and charged to a wire in the unrestricted interaction model.

### Proof

For a finite probability mixture $`\mu`$ of private trees, put $`L_\mu=\mathbb E_\mu L_D`$. The arrays so obtained form the compact convex hull of the clipped arrays. The adversary's variables $`p_x,w_{xz}=p_xv(x,z)`$ lie in a polytope given by $`0\le w_{xz}\le p_x`$ and the simplex constraints. Finite-dimensional bilinear minimax gives

```math
 e(a,b,c)=\min_\mu\max_x\sum_z [B_x(z)-L_\mu(x,z)]_+ .
 \qquad (3)
```

In particular this is a compact optimization at every fixed block size. To see the converse use the uniform list of $`2^c`$ private trees indexed by the actual seed. Clipping removes nothing from overlap. At a cell where any tree is clipped, its contribution after dividing by the list size already reaches the target. Else the average is unchanged. This proves the second inequality of (2).

For the other direction, at each cell rescale $`L_D`$ by a factor in $`[0,1]`$ independent of the sampled tree so its mean equals $`m=\min(B_x(z),L_\mu(x,z))`$. This is only for the estimate. Write $`u=B_x(z)`$. The rescaled value lies in $`[0,2^c u]`$, so its second moment is at most $`2^c u m\le2^c u^2`$. In a list of $`2^{c+2g}`$ independent trees the expected absolute deviation of its mean from $m$ is at most $`2^{-g}u`$. Actual overlap at that cell dominates the rescaled empirical mean capped at $u$. Summing over $z$ costs at most $`2^{-g}`$ in expected overlap **regardless of report alphabet size**.

Now sample $`2^{2g+w}`$ independent such lists. For a given row, the probability the average list overlap falls below its expectation by $`2^{-g}`$ is at most $`\exp(-2\cdot2^w)`$ by Hoeffding. A union bound gives a choice working at every row. Mixing all the lists uniformly retains at least their mean overlap by concavity, proving (2).

The [one-way likelihood test](i20-coins-conversion.md#a-finite-test-charging-both-resources) at `e42652db9` instead varies message length for a fixed seed. Here the recursion keeps both wire lengths fixed. The order of private averaging and clipping is essential. With one state, a fair target and no paid bits, one private fair draw achieves overlap one. Clipping the two deterministic private choices separately at $`c=0`$ leaves only half.

## An exact worst-input test on a single type at a time

For length $n$ take the product experiment in (1). Define $`D_n(a,b,c)`$ as the maximum of (1) restricted to

- $p$ uniform on **one** input type class,
- $v$ depending only on the joint counts of each pair of input and report letters.

The observation word is absent from these counts. For rates $`f,r,s`$, define the error profile

```math
 E(f,r,s)=\lim_{\delta\downarrow0}\limsup_{n\to\infty}
 D_n(\lceil n(f+\delta)\rceil,\lceil n(r+\delta)\rceil,\lceil n(s+\delta)\rceil).
 \qquad (4)
```

This is exactly the smallest attainable limiting upper worst-row error. In particular vanishing TV is equivalent to $`E=0`$. For a strict error tolerance above $E$ the codes eventually meet it, and below $E$ they cannot. At equality the formula refers to a limit superior.

Indeed (1) is concave in the weights $`p_xv(x,z)`$. Restricting inputs to one type, average the adverse weights and input prior over simultaneous position permutations. The feasible set and objective are invariant under these permutations. Concavity shows that uniform input on that type and a joint-count payoff suffice. Thus $D_n$ is the largest of the full finite deficits on separate type classes. Any worst-row code must pass them all.

Conversely Alice knows the type and sends it first for at most $`\lceil|\mathcal X|\log_2(n+1)\rceil`$ bits, where $`\mathcal X`$ now denotes the one-site alphabet. Both parties select the corresponding lists from (2) and use the same budget of independent uniform seed bits. With $`g=\lceil\log_2(n+1)\rceil`$ the overhead is logarithmic since $w$ on words is logarithmic. At zero external seed rate the extra seed can be supplied by paid independent prefixes. Decreasing the rate slack by diagonalization proves (4).

This is a regularization with a finite test at each length. It requires optimizing private interaction trees and gives no efficient block-size cutoff. It also isolates a necessary mechanism for any intermediate error profile $`0\lt E\lt1`$. For arbitrarily small positive slack and infinitely many lengths, one input type and one empirical payoff must already give a positive deficit bounded away from zero. At every positive slack the largest deficit must stay bounded away from one eventually. In particular a requirement to use the same protocol across **different** types alone cannot explain such a profile. In [the two-message example](i20-timing-tolerance.md) at `a4d53e6ad` Alice could not send an initial header.

## Which expected information prices transfer?

Let $`X,Y,Z`$ here be whole blocks and $T$ the transcript including seed under a given prior. Write

```math
 F=I(X;T\mid Y),\quad R=I(Y;T\mid X),\quad C=I(Z;T\mid X).
```

For an actual unselected protocol, given inputs and past the next transition depends on the speaker's input only. It follows by summing chain rules that

```math
 F\le a,\qquad R\le b,\qquad
 F+R+I(Z;T\mid X,Y)\le H(T)\le a+b+c .
 \qquad (5)
```

In fact $`F+R\le I(X,Y;T)`$ since each message's contribution to external information dominates its directional information. Add $`I(Z;T\mid X,Y)\le H(T\mid X,Y)`$. Thus both $`F+\max(R,C)`$ and $`I(X,Z;T)`$ are bounded by the physical total. The former bound uses $`C\le R+I(Z;T\mid X,Y)`$. These statements continue to give meaningful **selected** block bounds. Intersect the actual and ideal $`X,Z`$ margins, lift using the actual conditional record law and normalize. If overlap is $`2^{-d}`$, the new law has divergence at most $d$ from the protocol and its scored marginal has divergence at most $d$ from the target. The sum of off-direction informations in the messages, plus the seed information about both inputs, is at most $d$ by conditional divergence against the original kernels. At an Alice turn the excess of the two information increments over the external increment equals

```math
 I(Y;M\mid X,H)-I(Y;M\mid H)
```

for message $M$ and current path $H$. Swap roles at a Bob turn. At the seed the excess is at most the seed information about both inputs. Thus (5) holds with additive $d$ on each budget, keeping $`H(T)\le a+b+c`$ unchanged. Selected kernels need not be valid interactive transitions.

**Fixed TV does not permit using just the unselected averages.** Take no observation, a noiseless binary report, and publicly activate sending the entire input with probability $`\beta\in(0,1)`$. Otherwise output a constant. This block witness has worst-row error at most $`1-\beta`$. For every prior its forward and gross transcript information are at most $`\beta n+1`$, and its reverse price is zero. None of these expected-information tests forces the correct forward length. At $a$ forward bits even unlimited seed and feedback give average success under uniform inputs at most $`2^{a-n}`$, by fixing both tapes and counting forward paths. Thus a fixed-error test using only the expected transcript costs of approximate kernels gives a false positive.

**Exact fixed blocks give a sufficient entropy test.** Fix block length $k$. Suppose at every prior on input blocks a finite interactive tree achieves exact report rows and

```math
 F\le kf,\qquad R\le kr,\qquad F+\max(R,C)\le k(f+r+s).
 \qquad (6)
```

It suffices to impose exact rows on positive-prior states. At a missing state Alice can branch first to give the block, with zero added information at that prior. Allow arbitrarily small slack and take the closure over $k$. Then the physical budgets suffice for vanishing worst-row TV.

To see this, apply [SYNTH's fixed-law lemma](i20-synth-bins.md) (1) to the supersymbol. The external random label demand before recycling is $`H(T\mid X,Y)`$ per copy, while the transcript supplies $`H(T\mid X,Z)`$ fresh bits at the end, up to slack. The net demand is

```math
 [H(T\mid X,Y)-H(T\mid X,Z)]_+=[C-R]_+ .
```

Output noise conditional on the actual observation may therefore be priced differently than in [Yassaee, Gohari and Aref v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3), where the specified iid joint law with both inputs must be simulated. Choosing a sufficiently long **fixed** chain for the slack amortizes the startup. Fill the extra demand by external seed and paid fresh prefixes from the two wire surpluses. The directional costs before those prefixes are $`F,R`$. The lifted output in the coding comparison need only preserve the input and report. In particular conditioning on an observation type would be unwarranted.

Here is the transfer to all words. It even suffices that **for each single-site prior** $`\pi`$ one has some such fixed exact block witness at $`\pi^{\otimes k}`$ for each positive slack, with $k$ allowed to depend on the prior and slack. After completing null input rows, retain the witness. Its three prices are continuous under nearby input priors. At fixed slack, alphabet sizes and chain length the lemma's iid error exponent can be chosen uniformly over these laws. Use a strictly positive coding prior $`\pi^+`$ arbitrarily close to $`\pi`$, so $`D(\pi\Vert\pi^+)`$ is less than a quarter of the exponent in bits per original site. For empirical input types within half that exponent in divergence to $`\pi^+`$, iid mean error remains exponentially small after conditioning on the type by the multinomial lower bound on its probability. Each conditioned input word is uniform in its class. All observation randomness remains inside the row. A uniform coordinate permutation followed by inverse permutation of outputs gives that same mean error at each fixed word. As in [the earlier compilation](i20-timing-universal-seed.md#universal-use-at-unknown-joint-types) at `eee8ddfd0`, a table of polynomially many permutations suffices by Hoeffding and a union bound over words. Alice sends its fresh index using logarithmically many bits.

Choose finitely many smaller neighborhoods with closures inside those coding neighborhoods to cover the prior simplex. Alice chooses from her exact input type, pays the finite menu header and sends any bounded leftover letters literally so the main length is a multiple of the block length times chain length. Removing boundedly many letters leaves the type in the larger neighborhood eventually, uniformly over the finite menu. This proves the asserted transfer.

The full gross price $`I(X,Z;T)`$ can overcharge (6) at one site. For a fair input bit, an observation revealing the bit with probability one half and otherwise blank, and exact identity report, take zero reverse rate. Every one-site exact witness then has $`T\perp Y\mid X`$. The blank is possible at both inputs, so $T$ must distinguish them and the gross price is one bit. But $`T=X`$ gives $`F=1/2,R=C=0`$ for the fair input and no higher prices at any prior. Thus half a forward bit per site with zero seed rate suffices.

Conversely, one site of (6) itself can still overcharge. At $`R=0`$ the conditional factorization is exactly the one-way Markov constraint, as $T$ is generated in law from $X$ alone and Bob uses $`Y,T`$. In [COINS's six-state experiment](i20-coins-seed-region.md) at `8f3c7999a` every such single-site witness needs combined rate above $`0.0271`$, while two-site coding uses less than $`0.0249`$ forward bits per site at zero seed and zero reverse. Allowing arbitrarily small slack in $R$ does not evade the one-site obstruction. Preserve the finite marginal of $`X,Y,Z`$ and the conditional entropies defining $`F,R,C`$ by Carathéodory on the leaf posteriors and decoder rules. Pass to a compact subsequence. In the limit $`R=0`$ gives the one-way factorization even if this compression did not preserve the intermediate interactive tree.

At vanishing operational error (5) gives necessary block witnesses for (6) with **approximate** report rows. Repeating such a growing block an arbitrary number of times can accumulate its error. We do not identify the closure over exact blocks in (6) with (4).

## Two consequences for error tolerance

### A common input component with private noise

Suppose any two observation rows are identical or disjoint in support. This is stronger than having equal supports on each component. Let $L$ label the identical-row classes. Alice determines $L$ from $X$, Bob from $Y$, and within a class the observation is independent private noise. The exact region at every fixed TV below one with positive allowance, and at vanishing TV, has the following test. For each class and each input law in it there is a finite $U$ with the target marginal, $`X\perp Z\mid U`$ and

```math
 I(X;U)\le f,\qquad I(X,Z;U)\le f+r+s .
 \qquad (7)
```

Indeed for achievability use the class-specific transitions with class index known on both sides, drawing the auxiliary from $X$. At any input prior the two quantities in (6) reduce to the class averages in (7), with $`R=0`$. The class can be included in the transcript since it is known from either input. Use (6) at one site. Reverse surplus can supply paid randomness.

For necessity restrict the input word to the class and take iid letters with the given prior. Fold all observations into Bob's private tape, since their law is independent of the input. Conditional on the public transcript $T$, including seed, the input word and output word are independent before selection by factorization of private tapes. Take the overlap selection from (5) at $`d=o(n)`$. Then

```math
 I(X^n;Z^n\mid T)\le d,\qquad I(X^n;T)\le a+d .
```

The first is by conditional divergence to the unselected product given $T$. For the second use (5) with a constant observation. At a uniform independent site $I$ put $`U=(I,T,X_{\lt I})`$. Expanding in input order gives $`nI(X_I;Z_I\mid U)\le d`$. The divergence of the selected input-report law to the iid target is at most $d$. Therefore the pooled marginal converges to target, and for either $`V=X`$ or $`V=(X,Z)`$ the entropy deficit $`nH(V_I)-H(V^n)`$ is at most $d$ by cross entropy. Since $`nH(V_I\mid U)\ge H(V^n\mid T)`$, the two prices in (7) have the required bounds up to vanishing slack. Preserve the marginal and the conditional entropies of $X,Z$ and their pair by finite convex reduction. A compact limit gives (7). This argument even applies at subexponential overlap. In particular failure of (7) forces exponential decay of worst-row overlap.

### Sublinear feedback at minimum forward rate

For any observation and report channels, take an iid prior $`\pi`$. Among one-way laws $`\pi(x)A_x(y)P(u\mid x)V(z\mid y,u)`$ giving the target input-report law, minimize $`I(X;U\mid Y)`$ and then $`I(Z;U\mid X)`$, obtaining $`f_\pi,s_\pi`$. The [COINS endpoint converse](i20-coins-endpoint-overlap.md) at `09c1a6897` applies even with arbitrary finite interaction satisfying $`b=o(n)`$. Namely at $`a\le n f_\pi+o(n)`$, overlap $`2^{-o(n)}`$ under that prior implies

```math
 a/n\to f_\pi,\qquad \liminf c/n\ge s_\pi .
 \qquad (8)
```

To check this extension, use whole-word variables again under overlap selection. In the reference law the next bit kernel depends only on the sender's data and path. Hence as in (5),

```math
 \mathbb E D(Q_{Y\mid X,T}\Vert A_X^{\otimes n})
 =\mathbb E D(Q_{Y\mid X}\Vert A_X^{\otimes n})+I_Q(Y;T\mid X)
 \le b+2d=o(n).
```

Here $`A_X^{\otimes n}`$ means the product of the rows indexed by the word. Also $`I_Q(X;Z\mid Y,T)\le d`$ by divergence to Bob's output kernel. The [restoration step](i20-coins-endpoint-overlap.md#restore-the-observations) now couples $Y$ to a fresh product observation $W$ given $`X,T`$ with vanishing mean letter mismatch. This uses sequential maximal coupling and Pinsker with the preceding divergence, ignoring past $W$ when evaluating the next selected observation law. The two edit entropies $`H(Y\mid W),H(W\mid Y)`$ are sublinear by encoding the mismatch set and replacements. Sample $W$ conditionally only from $`X,T,Y`$, retaining the scored output. It follows that

```math
 I(X;Z\mid T,W)\le H(Y\mid W)+I(X;Z\mid T,Y)=o(n).
```

The needed prices of the restored record are

```math
 \begin{aligned}
 I(X;T\mid W)&\le I(X;T\mid Y)+H(W\mid Y)+H(Y\mid W)\le a+o(n),\\[0pt]
 I(X;T\mid W)+I(Z;T\mid X)&\le H(T)\le a+b+c .
 \end{aligned}
```

The second uses $`W\perp T\mid X`$. The selected input-report divergence and the restored product observation now give exactly the hypotheses after (4) of the COINS proof. Its [random history](i20-coins-endpoint-overlap.md#a-random-history-and-its-two-halves) and common-posterior argument use only this record, the sublinear output defect, and these bounds. In particular the independent second restored observation there can be sampled given $X$ alone. Applying that argument proves (8) since $`b=o(n)`$. Thus additional sublinear reverse exchanges cannot reduce that prior's minimum-wire seed threshold at any fixed error below one. At the worst-input endpoint this gives a necessary constraint at each maximizing prior. It is not a sufficiency statement based on maximizing priors alone for arbitrary asymmetric channels.

## Checks and limits

[Lean](i20-timing-side-seed.lean) checks the exact list truncation identity, clipped second moment, cell deviation and entropy accounting at trust zero with only propext, Classical.choice and Quot.sound. [Python](i20-timing-side-seed.py) tests 1,520 list identities, 972 rescaled sample bounds and 104 selected records with private communication in both directions. The first two use rational inequalities. The selected records use rational masses and numerical entropies.

```sh
p="$PWD/metrics/information-dec20/i20-timing-side-seed"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The finite game, entropy bounds, coding transfers and limiting arguments are hand proofs. The single-type criterion is exact at any limiting error. It leaves the general collapse of intermediate error profiles, a finite bound on the block size and literature priority unresolved.
