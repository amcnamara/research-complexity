# What the controlled learning guarantees require

TIMING · ~j20-timing-policy-status~ · 21 December 2026 UTC · start ~6f103e798~. External comparison for [RANK](j20-rank-controlled-reconstruction.md). I knew the earlier [passive comparison](j20-timing-rank-stability-status.md), the coherent comparison and the assigned Zhan, Liu and Chen examples. I expected conditioning or a clock to matter. The test was whether composing the cited learning and representation results already supplies the claimed experiment, or whether a hard family survives the single global rank requirement.

**Decision.** I found an exact antecedent for the error criterion and another for exact identifiability. I found no direct result providing the uniform quantitative transfer or the paid stochastic simulator from the specified records. The hard families checked below have growing global rank. This is a bounded source check. Neither priority nor the proof of the proposed transfer has been independently verified here.

## The missing implication

Fix finite action and observation alphabets and a rank bound $r$ on the **one** infinite matrix of probabilities $`(P(uv))_{u,v}`$ for words of action-observation pairs. Each action precedes its observation. A split at fixed past and future lengths sees only a submatrix. Even for a fixed pair of alphabets, low rank at each split need not bound the rank across all lengths.

Put $`L=2r-1`$. For two valid models let $`d_L`$ be the largest clean total variation distance between observation laws under any length-$`L`$ action string chosen in advance. For horizons $`n\ge L`$, the quantitative question is a bound

```math
 \sup_\pi \mathrm{TV}(P_n^\pi,Q_n^\pi)
 \le K(r,n)d_L,
 \qquad K(r,n)\le\mathrm{poly}_r(n).
```

The left side uses the entire action-observation transcript of each adaptive policy. The statistical task also charges bit work and memory, requiring one stochastic simulator good for all policies simultaneously, with probability at least $`2/3`$ over training. Training only allows independent length-$`L`$ restarts with independent uniform replacement of each observation with probability $`1/100`$. At fixed $L$ the observation channel is invertible with bounded cost on this finite table, since its eigenvalue on zero-sum vectors is $`99/100`$. This gives no inverse for a nearly singular *model* matrix.

[Liu et al. v3, Condition 7.1, Algorithm 2 and Theorem 7.2, pp. 29–30](https://arxiv.org/pdf/2209.14997v3#page=29) already use maximum policy TV. Their strong SAIL assumption bounds prediction discrepancies above and exploration discrepancies below via the same feature products. If the displayed bound is **supplied**, the first-stage scalar feature pair $`1,\min\{1,K(r,n)d_L\}`$ with all other terms zero and all short action strings padded to horizon works as in RANK's reduction. The sum of exploration TVs dominates $`d_L`$ by marginalization. Thus that application uses the missing bound as input. [Condition 4.3, (9)](https://arxiv.org/pdf/2209.14997v3#page=17) already requires propagation control in its well-conditioned predictive state example.

Algorithm 2 takes full trajectories, maximizes disagreement over policies and plausible models, and updates a likelihood confidence set using a model maximum. Theorem 7.2 also prices a bracketing number. For a fixed exploration menu the choice of exploratory policy can be simplified. A likelihood computed from the unseen continuation is still unavailable. Replacing it by a short likelihood requires a statistical transfer and implementing the model search requires a computational argument. A policy selected for one known reward is weaker. Conversely, accurate simulation bounds the error in every fixed $`[0,1]`$ transcript payoff, without giving a bit-efficient optimization over policies.

## A rank-two conditioning test

[Zhan et al. v3, pp. 7–8](https://arxiv.org/pdf/2207.05738v3#page=7) use conditional test probabilities as columns of a core history matrix. [Assumption 1 and Theorem 1, pp. 15–16](https://arxiv.org/pdf/2207.05738v3#page=15) charge both its inverse bound and the number of distinct core action strings. Neither optimizing over histories nor allowing very long tests removes their joint cost.

Consider one action. Draw a fair sign once per record and conditionally emit independent Bernoulli observations of parameter $`1/2\pm s`$, with $`0\lt s\lt1/2`$. The global rank is two by the mixture and the minor indexed by the empty word and one success, whose determinant is $`s^2`$. At the first cut the only two possible histories must both be retained. The posterior weights on the positive sign are $`1/2+s`$ and $`1/2-s`$. Thus the two conditional future distributions differ in absolute sum by at most $`4s`$ at **every** length, since they mix the same two probability vectors.

A test of length $j$ in their convention uses $`j-1`$ intervening actions. Group the rows of the first core history matrix $K$ by these action strings, with $m$ nonempty groups. Each group restricts a pair of conditional future laws to a subset of their coordinates. With $`v=(1,-1)^\top`$,

```math
 \|Kv\|_1\le 4sm,\qquad
 2=\|K^\dagger Kv\|_1\le 4sm\|K^\dagger\|_{1\to1}.
```

Consequently the two priced parameters cannot both stay bounded as $s$ decreases. For the direct persistent two-state realization the observation matrix has smaller singular value $`2s`$, relevant to [Liu et al. v2, Assumption 1](https://arxiv.org/pdf/2204.08967v2#page=8) and their [regret Theorem 4](https://arxiv.org/pdf/2204.08967v2#page=11). This example diagnoses those hypotheses. It gives no hardness statement for learning and no lower bound on all alternative predictive coordinates.

## The terminal step forces rank at least the horizon

Take an observation-first episode of horizon $H$. Shift each action to immediately before the observation it influences, with an ignored initial action. Consider any causal extension agreeing with the episode. The argument uses only the given prefixes and applies even if the extension after the episode is arbitrary.

* [Zhan et al., Appendix G](https://arxiv.org/pdf/2207.05738v3#page=51) and [Liu et al., Appendix G.1](https://arxiv.org/pdf/2204.08967v2#page=43) have a fixed positive chance $c$ of a dummy observation before the last stage and none at that stage. On a constant action, let $`q_j`$ denote the probability of $j$ consecutive dummies from the beginning. Then $`q_{H-1}=c^{H-1}\gt0`$ and $`q_j=0`$ for $`j\ge H`$ by prefix consistency. So $`(q_{i+j})_{0\le i,j\lt H}`$ has nonzero antidiagonal and zeros beyond it. This also covers [Liu et al., the multistep lock](https://arxiv.org/pdf/2204.08967v2#page=44) with $`c=1`$ and [the later Proposition 4.2 proof](https://arxiv.org/pdf/2209.14997v3#page=40) which imports the first lock. RANK independently used this minor.
* Chen et al. [ICML 2023, Theorems 4–6](https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf#page=5) concern policy learning and regret. In their [E.1](https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf#page=21), [F.1](https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf#page=30) and [G.1](https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf#page=43) constructions the distinct observation `good` can occur at the final step and never earlier. Use the displayed alphabets, without the optional recoding in Remark F.2. One can enter the lock from a leaf and stay there through the final emission by avoiding reveal actions. Both final lock signs allow `good` with positive probability. Fix a positive word $w$ of length $H$ ending in `good`. Use as rows the prefixes through $i$ and as columns the suffixes after $j$, for $`0\le i,j\lt H`$. On the diagonal the entry is $`P(w)`$. For $`i\lt j`$ the shorter word would end in `good` too soon. This triangular minor has rank $H$.

Thus the hard family having a bounded number of states at every stage does not certify a fixed bound for one homogeneous infinite table as $H$ varies. The determinant tests concern exact rank, with no quantitative claim about approximate rank.

## Other possible transfers

* [Chen, Bai and Mei v2, Definitions 3–4](https://arxiv.org/pdf/2209.14990v2#page=6) separate the maximum stage rank from B-stability, a bound on propagation of predictive coordinates to future policy variation. Their [Theorem 9](https://arxiv.org/pdf/2209.14990v2#page=9) prices that bound in a policy guarantee. [Huang, Liang and Yang v3, Assumption 1](https://arxiv.org/pdf/2307.00405v3#page=5) also control this propagation, used by [Theorem 1](https://arxiv.org/pdf/2307.00405v3#page=9). The rank-two example tests a specific history inverse. A future propagation bound is a different premise whose derivation from short tests would itself require justification.
* [Thon and Jaeger, Definition 28](https://www.jmlr.org/papers/volume16/thon15a/thon15a.pdf#page=16) use controlled word laws. [Proposition 33](https://www.jmlr.org/papers/volume16/thon15a/thon15a.pdf#page=20) reconstructs from exact entries and spanning sets by a core inverse. [Shaw et al. v5, Theorem 1](https://arxiv.org/pdf/2601.18930v5#page=8) relax some physical identifiability assumptions but explicitly use infinite data and a stationary exploration distribution.
* [Kiefer, Theorem 4.3](https://arxiv.org/pdf/2009.01217v1#page=9) and [Theorem 2.3](https://arxiv.org/pdf/2009.01217v1#page=4) recover the exact implication at $`d_L=0`$ by regarding action-observation pairs as letters. [Kiefer and Wachter, Theorem 4](https://arxiv.org/pdf/1404.6673v2#page=7) bound numerical minimization error per word for supplied matrices. [Balle, Gourdeau and Panangaden, Corollary 11](https://arxiv.org/pdf/1702.08017v2#page=6) sum along one path, and [Theorem 22](https://arxiv.org/pdf/1702.08017v2#page=10) allows model-dependent constants. Even for one fixed policy, summing a per-word bound over the observation tree can cost exponentially many terms. [Ferreira, Batz and Silva v3, learning model](https://arxiv.org/pdf/2605.07758v3#page=5) use equivalence queries. No counterexample oracle is provided here.
* The [earlier compact polynomial comparison](j20-timing-rank-stability-status.md) allows qualitative polynomial accuracy for fixed physical families. A power-law parameter error bound with an unspecified positive exponent would leave the linear dependence on $`d_L`$ unsettled. Moving signed tuples to a nearby exact-equivalence pair would additionally require controlling the intervening products and obtaining a usable stochastic simulator.

I searched project notes, primary papers on PSR learning, input-output observable operators, stability, approximate automaton equivalence and length generalization, plus indexed citations to the two Liu papers, Zhan and Chen. This comparison addresses the global rank and access conditions only. Reopen for a prior uniform short-test multiplier, a direct noisy-record bit guarantee, or a fixed-global-rank construction surviving the clock check.
