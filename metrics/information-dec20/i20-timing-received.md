# One early bit helps even when only received information is charged

TIMING · `i20-timing-received` · 20 December 2026 · start `2785bb593`

**The one-bit separation at [`8405d908c`](i20-timing-constant.md) persists without any wire budget.** At the same finite channel and forward receiver price, an initial bit permits reverse receiver price $`0.15`$ and exponentially small worst-pair TV. With Bob first, vanishing TV requires reverse receiver price above $`0.152`$. The converse also applies to the full family of incompatible tests at [`b221a52b3`](i20-timing-intersection.md). The price argument uses the public seed and Bob's message as a common record. It does not disclose either private tape.

## Charge and experiment

Alice knows a word $`x^n`$ and Bob a membership word $`s^n`$ of weight $`\lfloor n/2\rfloor`$. They have an independent shared seed $C$ and independent private tapes $`R_A,R_B`$. Bob alone reports. The maximum over word pairs of TV from the whole product report, after averaging all coins, is $`e_n`$. Compare Bob's word $B$ followed by Alice's reply $M$ against the same order preceded by one bit from Alice. All transmitted choices including framing belong to the transcript $T$. Messages need only terminate, with no prescribed path length. Use [the receiver convention](i20-timing-interact.md#result-and-charges) of `14126a207` in bits,

```math
 \begin{aligned}
 J_r &= \max_{x^n}\sup_\nu I_\nu(S^n;T\mid C,R_A,X^n=x^n),\\[0pt]
 J_f &= \max_{s^n}\sup_\mu I_\mu(X^n;T\mid C,R_B,S^n=s^n).
 \end{aligned}
 \qquad (1)
```

The priors range over all allowed sender words and are independent of the tapes. Rates $`r,f`$ bound respective limsups after division by $n$. A bit sent by the receiver is determined by that receiver's input, random tapes and earlier transcript. Thus only incoming bits contribute. Compare [Braverman and Rao, v1, Lemmas 3.13–3.14](https://arxiv.org/pdf/1106.3595v1#page=9) for the internal information sum at one joint input law. We need separate directional suprema, since the law charging Bob's first record can differ from each law charging Alice's reply.

Fix an integer $`b\ge3`$, put $`c=1/2`$, and take

```math
 m=b^3,\quad N=b(1+b)m,\quad t=1/b,\quad f=3+(1+b+c)m/2 .
 \qquad (2)
```

The short input has $m$ payload bits and is revealed with its label on request. The long input has $N$ payload bits and is revealed with its label with probability $t$ on request, blank otherwise. Dummies occur off requests. The requested draws are independent. For the explicit separation set $`b=65536`$.

## The two charges without any length estimate

Suppose Bob speaks first. His word is determined by $`S^n,C,R_B`$. Alice's reply is determined by $`X^n,C,B,R_A`$. Put $`J=(C,B)`$. For any membership law and any conditional input distribution given membership, always independent of the tapes, we have

```math
 J_r\ge I(S^n;J),\qquad
 J_f\ge I(X^n;M\mid S^n,J).
 \qquad (3)
```

To see the first bound, fix any input at Alice, and use the chosen membership marginal as prior. The reply is known given Alice's data and $B$. Her tape is independent of $`S^n,C,B`$. The resulting reverse price is precisely $`I(S^n;B\mid C)`$. Since Bob speaks first this gives the same law of $`S^n,J`$ as in the possibly correlated experiment.

For the second bound, at each fixed request use its conditional input law in (1), then average the resulting inequalities over requests. The first word is known to Bob from his conditioning data. Given membership and $J$, the posterior tape of Bob is independent of Alice's input, tape and reply. Indeed the restriction defining $B$ involves only Bob's tape when membership and the seed are fixed. The remaining randomization at Alice has no access to this tape. It follows that

```math
 I(X^n;T\mid S^n,C,R_B)
 = I(X^n;M\mid S^n,J,R_B)
 = I(X^n;M\mid S^n,J).
```

The same independence provides an output kernel from $`S^n,J,M`$ even when additionally conditioning on Alice's input. All entropy comparisons can condition on arbitrary tapes and use only finite input entropies. Neither an entropy bound on $T$ nor a finite support bound on the tapes is required.

Two traps explain the conditioning in (3).

* For fair independent binary inputs, take $`B=S\oplus R_B`$ and $`M=X\oplus R_A`$ with fair private bits. Both actual receiver informations are zero. Conditioning on both private tapes would give one bit in each direction. This is a charge test alone with a constant report. Even a full table of counterfactual deterministic actions can disclose those bits.
* If $`X=S`$ is a fair bit and $`B=S`$, conditioning the reverse price on Alice's correlated input gives zero while the fixed-input supremum is one. Thus a single internal information sum at the correlated law would miss part of the cost.

## Forward information forces a mark

Use a uniform request of the prescribed weight. Write $`\rho_n=\lfloor n/2\rfloor/n`$. Given membership, draw independent short indicators $`A_i`$ with probabilities $`a,g`$ on and off requests, where $`0\lt a\lt1`$ and $`0\lt g\le1`$. Conditional on types draw independent uniform payloads $`Y_i`$. Thus $`X_i=(A_i,Y_i)`$. By (3),

```math
 J_f\ge I(Y^n;M\mid S^n,J,A^n)
     \ge\sum_i I(Y_i;M\mid S^n,J,A^n).
 \qquad (4)
```

The first inequality drops the type information. For the second the payloads are independent before conditioning on the reply, and their entropy is subadditive afterward.

At index $i$ and context $`U_i=(J,A_{-i})`$, insert a hypothetical short letter with uniform payload at $i$, draw the remaining payloads independently according to their types, and use the actual randomized reply channel. Let $`z_i(U_i)`$ be the information between this payload and the reply divided by $m$ at that context. A mark $`D_i`$ includes $i$ with that probability using an independent coin. The channel used in this definition agrees with the actual conditional channel on short sites since no further membership information reaches Alice beyond $J$. This is a mark from $`U_i`$, even when the site is long.

At a uniform independent index $I$ let $`u=\Pr(D_I=0\mid S_I=1)`$ and $`q=\Pr(D_I=1\mid S_I=0)`$. The current type is independent of $`I,U_I`$ given current membership. Thus short inputs in (4) contribute exactly $`nm[\rho_n a(1-u)+(1-\rho_n)gq]`$. For $`e_n\le1/2`$, writing $h$ for binary entropy, the finite bounds are

```math
 \begin{aligned}
 mu &\le h(e_n)+m e_n,\\[0pt]
 J_f/n &\ge m[\rho_n a(1-u)+(1-\rho_n)gq]
 +\rho_n(1-a)[N(t-e_n)-h(e_n)] .
 \end{aligned}
 \qquad (5)
```

Indeed conditional on the current request and type the marginal output has error at most $`e_n`$ from the specified law at every payload, after averaging the tapes and other inputs. The payload is uniform independently of membership, other types and $J$ on this cell. From that context and the reply one can simulate the output. The short residual entropy is at most the entropy of the error flag plus $m$ bits on errors. On a long request a correct reveal occurs with probability at least $`t-e_n`$. Given the output, add the indicator of a wrong nonblank at entropy cost at most $`h(e_n)`$. The payload is then determined on correct reveals and costs at most $N$ bits otherwise. Data processing proves (5). No bound conditional on a particular public record's success is assumed.

## One reverse information budget covers the chain

Choose the eight laws from [the frequency-bit test](i20-timing-constant.md#bob-first-cannot-meet-1),

```math
 d_j=1-j/16,\qquad g_j=c/d_j,\qquad a_j=g_j/b^2,\qquad
 w_j=\min\{1,d_j+1/b+6/(mg_j)\},\quad 1\le j\le8 .
```

Take $`w_0=1`$. As $`e_n\to0`$, the mark misses in (5) tend to zero. At each law, any limiting false-positive probability obeys $`m[a_j+(1-a_j)(1+b)+g_jq]/2\le f`$, hence $`q\le w_j`$.

The type words can be jointly sampled as $`S^n=A_9^n\to A_8^n\to\cdots\to A_1^n`$ by thinning ones independently between consecutive tests. Given the membership, sample a single $J$ independently of those draws. The common record has exactly the right marginal for each test. The reply channels in (4) need only be used separately to define their marks. They are never jointly charged. By (3) and the chain rule,

```math
 J_r\ge I(S^n;J)\ge \sum_{j=1}^8 I(A_{j+1}^n;J\mid A_j^n).
```

For each pair write $`A^n=A_j^n`$ and $`D^n_{\rm next}=A_{j+1}^n`$. Conditional subadditivity after $J$ and mark data processing give

```math
 I(A_{j+1}^n;J\mid A_j^n)
 \ge nI(A_{j+1,I};D_I\mid A_{j,I})
 -[{\rm TC}(A_{j+1}^n)-{\rm TC}(A_j^n)] ,
 \qquad (6)
```

where $`{\rm TC}(W^n)=\sum_i H(W_i)-H(W^n)`$. For the correction, the deficit before $J$ is the sum of individual conditional entropies minus $`H(A_j^n,D_{\rm next}^n)-H(A_j^n)`$. The pair's total correlation equals that of the next type word since given it the earlier type is produced independently by coordinate. After $J$, the subadditivity bound retains $`J,A_{j,-i}`$ besides the current type. Taking a uniform index retains the index in the record because the local type pair has the same law at each site. Apply the mark kernel there. This telescoping correction, [independently verified by CHECK](i20-check-intersection.md) at `c43c15223` for `b221a52b3`, costs at most $`{\rm TC}(S^n)\le\log_2(n+1)`$ for the whole chain.

For fair membership, write $`K_w`$ for a mark certain on requests and one with probability $w$ otherwise. It is independent of the current types given membership. Put $`F_j(w)=I(S;K_w\mid A_j)`$ for the one-letter test and $`F_9=0`$. Pass to a subsequence with the eight mark rates converging. Given membership at the sampled index, each mark is independent of the current pair of types because only other sites and $J$ are used to generate the mark. Thus each limiting mark can be degraded to $`K_{w_j}`$ by adding false positives. The degraded conditional information in (6) is $`F_j(w_j)-F_{j+1}(w_j)`$ by the thinning chain. As $`F_1(1)=0`$, (6) implies

```math
 r\ge \sum_{j=1}^8 [F_j(w_j)-F_j(w_{j-1})]\gt 0.152 .
 \qquad (7)
```

The last comparison at $`b=65536`$ uses the same [exact rational enclosures](i20-timing-constant.py) as the original frequency test.

## The header and other consequences

Alice first sends whether the short proportion exceeds $`7/18`$. Use [the two frequency branches](i20-timing-constant.md#one-deterministic-header) at `8405d908c` without changing their implementation. Those codes attain worst-path reverse rate $`3/20`$, forward rate (2) including the new bit, and exponentially small worst-pair TV. At each receiver, after fixing its input, private tape and seed, every outgoing bit is determined by the earlier transcript. Conditional information on each incoming bit is bounded by one. In particular Bob learns at most one bit in the initial exchange. The resulting receiver prices fit the same caps. This proves the strict separation by (7).

More generally, (3)–(6) hold for **any fixed finite grid** of this form with $`1=d_0\gt d_1\gt\cdots\gt d_L=c`$. They replace every use of a length cap in the [many-law converse](i20-timing-intersection.md#what-one-first-message-must-provide). As the positive-error protocols there already have those wire caps, the same family gives, for each $`k\ge3`$, a channel and receiver rates attaining worst-pair overlap at least $`1-1/k-o(1)`$ while failing at some fixed smaller positive TV tolerance. The latter follows by the same subsequence argument because vanishing TV would violate the strict lower bound. This implication does not require conditioning on success or controlling information after an acceptance test.

The converse relies on a single Bob message **before** Alice transmits anything. It gives no transfer of the randomized-header collision lower bound at [`4e2158725`](i20-timing-hierarchy.md), where the tables are conditioned on a selected event.

## Reproduction and limits

[Python](i20-timing-received.py) checks 768 binary protocols and input laws, including both private-tape promotions and the correlated-input trap. The independence tests use rational masses, with numerical entropy evaluations. The [parent script](i20-timing-constant.py) verifies the finite prices and 22,375 frequency controls. [Lean](i20-timing-received.lean) checks the unnormalized residual-tape factorization, the payload entropy inequality given its scalar premises and accumulation of the chain bounds. The three declarations report only propext, Classical.choice and Quot.sound at trust zero.

```sh
p="$PWD/metrics/information-dec20/i20-timing-received"
python3.13 -B "$p.py"
python3.13 -B metrics/information-dec20/i20-timing-constant.py
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information inequalities and transfer are hand proofs. Independent verification of this receiver argument and priority remain open.
