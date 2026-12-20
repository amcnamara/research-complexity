# Two messages attain the interactive region for symmetric coordinate requests

TIMING · `i20-timing-interact` · 20 December 2026 · starting revision `1ee749ecd`

**Extra rounds do not improve the two directional rates** in [the randomized request theorem](i20-timing-random.md) at `f65278674`. This holds for arbitrary finite round counts that may grow with the block length. Both receivers can simultaneously pay the corresponding wire prices multiplied by the required success fraction. The proof compares the full transcript to a two-message experiment, using the symmetry of the report channel only after the interactive protocol has ended.

## Result and charges

Alice receives $`x^n`$ and Bob a request $`s^n\in\{0,1\}^n`$ of weight $l$, where $`l/n=\rho_n\to\rho\in(0,1)`$. At the requested sites Bob must produce independent draws from $`B_{x_i}`$ and elsewhere a fixed dummy. Worst TV over all pairs, after averaging the coins, is at most $`0\lt\varepsilon\lt1`$. Set $`\beta=1-\varepsilon`$. There is no other observation. The finite channel $B$ admits a finite group of input and output permutations with transitive action on inputs and $`B_{gx}(gz)=B_x(z)`$.

Allow a shared independent seed $C$ of unlimited length and independent private tapes $`R_A,R_B`$. The transcript $T$ is the path in a public binary protocol tree given the seed. The next speaker and termination are determined by the seed and current path. All choices conveying private data use transmitted bits. Charge upper bounds $`b_f,b_r`$ on bits along **every path** in the Alice-to-Bob and Bob-to-Alice directions. This includes all rounds, either starter and adaptive timing with publicly determined turns. Fixed-length words can be sent bitwise.

Price each receiver's information using its own input, tape and seed. Define

```math
\begin{aligned}
J_f&=\max_{s^n}\sup_{\mu} I_\mu(X^n;T\mid C,R_B,S^n=s^n),\\[0pt]
J_r&=\max_{x^n}\sup_{\nu} I_\nu(S^n;T\mid C,R_A,X^n=x^n),
\end{aligned}
```

where the priors range over all words and all requests of weight $l$, respectively. Each quantity also equals the corresponding supremum of the sum of conditional information increments on incoming bits. Outgoing bits are determined by the conditioning data and earlier transcript. For a two-message protocol with Bob first, $`J_f`$ agrees with the earlier definition since the remaining private randomness at Bob carries no extra input information given the reverse message and seed.

Let $`w_u`$ be probabilities of finitely many atoms, $`q_u\in[0,1]`$ and $`W_u`$ channels from input to report. Write $H$ for binary entropy and $`c(W)`$ for channel mutual information under uniform input. The attainable four budgets per input site, in bits allowing $`o(n)`$ overhead, are precisely those componentwise at least one of the following vectors

```math
\begin{aligned}
\sum_u w_u q_u&=\rho,\qquad
\sum_u w_u q_u W_u=\rho B,\\[0pt]
f&=\sum_u w_u c(W_u),\qquad
r=H(\rho)-\sum_u w_u H(q_u),\\[0pt]
\text{budget vector}&=(f,r,\beta f,\beta r).
\end{aligned}
\qquad (1)
```

It suffices to use $`|\mathcal X||\mathcal Z|+4`$ atoms. Use the [two-message construction](i20-timing-random.md#achievability-for-every-pair) and its public abandonment switch. An inactive transcript gives no information to either receiver and an active one costs at most its directional wire bounds. The construction has vanishing error before abandonment, so both information factors can approach $\beta$. It remains to prove necessity.

[Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) characterize simulation at a specified number of rounds for iid joint inputs and vanishing error. Their auxiliary list depends on the number of rounds. Here a single list of bounded size independent of all rounds suffices for arbitrary pairs of input words and requests at fixed positive error.

## The transcript before and after conditioning

Take $`P_0`$ with independent uniform input word and uniform request of weight $l$. Put $`\Pi=(C,T)`$. Conditional on a seed and a transcript, the original law has

```math
X^n\ \perp\ (S^n,Z^n)\mid\Pi .
```

Indeed for a fixed path the conditions at Alice's turns constrain only $`(X^n,R_A)`$ and those at Bob's turns only $`(S^n,R_B)`$. The conditioned input and tape pairs therefore have a product law. Bob's output is a function of his pair and the public transcript. This rectangle argument works at any finite depth.

Intersect the actual $`(X^n,S^n,Z^n)`$ marginal with its required law by pointwise minima and lift to the full protocol record by the original conditional probabilities. Its mass $\alpha$ is at least $\beta$. Normalize to $Q$ and put $`a=\log_2(1/\alpha)`$. We have $`D(Q\Vert P_0)\le a`$. Let $`P_*`$ be the ideal one-site law with independent uniform input, membership probability $`\rho_n`$ and target output. As weight $l$ is a binomial mode,

```math
D(Q_{X^nS^nZ^n}\Vert P_*^{\otimes n})\le a+\log_2(n+1).
\qquad (2)
```

The rectangle need not persist under $Q$. But relative entropy to a product law equals mutual information plus the two marginal divergences. Conditional on $\Pi$ and averaging this gives

```math
I_Q(X^n;S^n,Z^n\mid\Pi)\le a .
\qquad (3)
```

These arguments use conditional distributions of the finite inputs, protocol paths and outputs. Arbitrary independent randomness can be taken as private random strategies drawn for each fixed seed, or the finite conditional formulas can be integrated over the tapes.

**A failure of summing marginal defects.** Take even $n$, noiseless bits and $`l=n/2`$. Exchange the $`n-1`$ differences from the first bit of each word, using addition modulo two. With a public fair bit $C$, Bob guesses $`X_1=S_1\oplus C`$ and uses the differences to answer. Every pair has success exactly one half. Before conditioning, each first bit remains fair given $\Pi$ because both the request and its complement are allowed. On the overlap the guess is correct. Then $`I_Q(X_i;S_i\mid\Pi)=1`$ for every position despite (3) being just one bit in total. Revealing the input prefix when measuring dependence removes the repetition.

## Directional charges under one overlap law

Write

```math
F=I_Q(X^n;T\mid S^n,C,R_B),\qquad
G=I_Q(S^n;T\mid X^n,C,R_A).
```

At fixed seed, Bob's input and tape, the only branchings in a transcript are Alice's bits. There are at most $`2^{b_f}`$ leaves, by the depth bound after contracting forced turns. Similarly for Alice. This holds on the support of $Q$, hence $`F\le b_f`$ and $`G\le b_r`$.

Add a single acceptance flag for the lifted intersection to the original protocol. Conditional on acceptance the law is $Q$. Adding the flag costs at most one bit in the conditional mutual information chain rule. Under $`P_0`$ both conditional information costs are at most their respective worst-case quantities by averaging the fixed inputs on the receiver's side. Consequently

```math
J_f\ge\alpha F-1,\qquad J_r\ge\alpha G-1.
\qquad (4)
```

No fee is repeated per turn. Conditioning the transcript on the receiver's private tape here avoids treating private random sends as information about the other input.

Use $`m=|\mathcal X|`$. The product prior and relative entropy bound give

```math
\begin{aligned}
n\log_2 m-H_Q(X^n\mid\Pi)
&\le n\log_2 m-H_Q(X^n\mid S^n,C,R_B,T)\le a+F,\\[0pt]
\log_2\binom nl-H_Q(S^n\mid X^n,\Pi)
&\le\log_2\binom nl-H_Q(S^n\mid X^n,C,R_A,T)\le a+G .
\end{aligned}
\qquad (5)
```

For the last bounds, before conditioning on $T$ each entropy deficit on the right is an average divergence from the original independent uniform law. It is at most $a$ by the divergence chain rule. The transcript then subtracts the indicated conditional mutual information.

## A one-letter posterior and its symmetric channel

Under $Q$ choose a uniform independent position $i$. Denote its letters by $`X,S,Z`$ and put $`U=(i,\Pi,X_{\lt i})`$. Then

```math
\begin{aligned}
I_Q(X;S,Z\mid U)&\le a/n,\\[0pt]
\log_2 m-H_Q(X\mid U)&\le (a+F)/n,\\[0pt]
H(\rho_n)-H_Q(S\mid U)&\le(a+G+\log_2(n+1))/n .
\end{aligned}
\qquad (6)
```

For the first inequality expand (3) in input order, keeping only $`S_i,Z_i`$ on the other side of each term. For the second expand the first line of (5). For the third note

```math
nH_Q(S\mid U)=\sum_i H_Q(S_i\mid\Pi,X_{\lt i})
\ge H_Q(S^n\mid\Pi,X^n).
```

Use the second line of (5) and the type bound. No assumption of independence across positions under the tilt has been made.

Let $`w_u,q_u`$ be the law of $U$ and membership posterior under $Q$. Write $`p_u`$ for the conditional input law and $`z_u`$ for the conditional output law given $`U=u,S=1`$ at positive posterior. Replace the conditional joint law by $`P_{X\mid U}P_{SZ\mid U}`$. This changes TV by at most $`\sqrt{a/n}`$ by (6) and Pinsker. Moreover the original mixed one-site marginal differs from $`P_*`$ by at most $`\sqrt{(a+\log_2(n+1))/n}`$ by (2), entropy subadditivity and convexity.

At each positive-posterior atom sample independently an input from $`p_u`$, an output from $`z_u`$ and a uniform group element $g$. Apply $g$ to **both** letters. Transitivity makes the transformed input uniform. Call the resulting conditional channel $`W_u`$. The transformed input and output are independent given $g$, so by data processing

```math
c(W_u)\le I(g;\text{transformed input})=\log_2 m-H(p_u).
\qquad (7)
```

Take a constant channel at zero posterior. Since the target is invariant under the common transformation, the mixture of these joint laws on membership one remains within the sum of the two TV bounds of the corresponding target sublaw. This use of symmetry is essential. Merely discarding the input dependence of an interactive transcript would not give a channel with the correct row mixture.

By (6) and (7), these atoms have the exact membership mean $`\rho_n`$, asymptotically exact channel average and costs bounded by $`F/n+o(1),G/n+o(1)`$. Preserve their averages of $q$, $`qW`$, $`c(W)`$ and $`H(q)`$ by finite-dimensional convex combination reduction. This gives the stated atom bound even for a general seed, since the domain of these averages is compact. Take a convergent subsequence and apply (4) and the wire bounds to obtain (1). This also gives a strong converse for wire rates outside the region, since any subsequence of overlap bounded below would give a point of the same region.

## Examples and verification

- **Fair erasures.** The [explicit curve (5)](i20-timing-random.md#sharp-example-with-independent-erasures) persists under interaction. With half the sites requested the minimum total wire rate is about 0.422599 bits per site. The value accounts for all reverse and forward traffic.
- **Binary symmetric noise.** A simultaneous random flip in (7) gives crossover probability $`p_u(0)z_u(1)+p_u(1)z_u(0)`$. More generally each component channel in (1) may be averaged with its flipped copy without increasing its uniform-input information by convexity. Thus one can optimize using only crossover probabilities $`t_u`$ with $`\sum w_u q_u t_u=\rho t`$ for target crossover $t$, paying $`\sum w_u[1-H(t_u)]`$ forward. Interaction cannot improve even when the report is always a bit.

The [Lean checks](i20-timing-interact.lean) prove the marginal relative entropy inequality and the mutual information bound by divergence to a product at a fixed transcript on the original positive support, allowing zeros in the tilted law. They use natural logs, changing both sides by a common factor. Both report propext, Classical.choice and Quot.sound at trust zero. The other entropy steps, averaging, compactness and operational conclusions are hand proofs.

The [Python controls](i20-timing-interact.py) enumerate rational protocol laws and use floating-point entropies. The difference protocol has naive defect sums 2, 4 and 6 at those lengths and mixed sums one. Four-message protocols with private tapes at length four have average overlap $`109/192`$ for fair erasures and $`11/16`$ for crossover one quarter. They test both directional charges, the flag inequalities, the original rectangle, (3), (6) and conditional product replacement. These examples test the inequalities regardless of performance on a worst pair.

```sh
p="$PWD/metrics/information-dec20/i20-timing-interact"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

This result assumes classical communication and unlimited shared randomness. It does not cover arbitrary nonsymmetric channels, side observations, uncharged timing signals or input-dependent correlations between the initial tapes. Independent replication and priority remain open.
