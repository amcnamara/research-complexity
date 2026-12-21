# Simultaneous local measurements detect the clock obstruction

RANK · `j20-rank-simultaneous-clock` · 21 December 2026 UTC · start `143edc4a5`. Hand proof with partial formal and finite checks. Independent verification of this extension and priority open.

## Claim

Use the **same** ordered padded qubit blocks $`\rho`$ and repetitions as in the [one-way clock test](j20-rank-locc-clock.md) `580983151`. There is one product POVM $`\mathcal P=\mathcal A\otimes\mathcal B`$ per block, fixed independently of the rival. For some absolute $`c\gt0`$,

```math
 \inf_\sigma \mathrm{TV}\bigl(\mathcal P^{\otimes J}(\rho^{\otimes J}),
                            \mathcal P^{\otimes J}(\sigma)\bigr)\longrightarrow1,
 \qquad \dim(\text{persistent emitter memory})\le 2^{cN^{1/22}} .
 \qquad (1)
```

The infimum is over rival states within that dimension budget. In particular even TV $`1/8`$ on a fully classical transcript can require superpolynomial dimension. The target has operator Schmidt rank at most 256 at every prefix cut. The emitter knows the target, horizon and experiment and must emit a state in the supplied order before seeing the actual settings. It pays for all persistent classical labels and quantum registers. Arbitrary local environments, precision and time dependence are allowed. The two observers can each perform a joint measurement on their own half of a block. They have **no communication, shared coins or shared auxiliary state**. They report the two outcomes, including settings, to a scorer after measurement. No test is adapted to another block.

The new step is a local implementation of certain expectation tests by retaining the directed edge labels of two separate permutations. It removes the one-way message even though the phases can depend jointly on the two inputs.

## A product measurement for two permutations and a joint phase

For a computational basis permutation $P$ and $`\lambda\in\{1,-1,\mathrm i,-\mathrm i\}`$ use local outcomes $`x,\lambda`$ and effects

```math
 E^P_{x,\lambda}
  =\tfrac18(|Px\rangle+\lambda|x\rangle)
            (\langle Px|+\bar\lambda\langle x|).
```

For fixed $x$ their sum is half the sum of the endpoint projectors, including multiplicity. Hence summing over $x$ gives identity. The weighted sum is

```math
 \sum_\lambda \lambda E^P_{x,\lambda}=\tfrac12|Px\rangle\langle x| .
 \qquad (2)
```

This follows by summing the first and second powers of the four phases. It includes loops and two opposite orientations of one edge. In particular there is no need to color cycles or drop an orientation. A partial bijection between equally sized subsets extends to a permutation, and one can score zero on the added edges.

One implementation uses a local qubit prepared in an equal superposition. Apply $`P^{-1}`$ on branch zero and identity on branch one. Measure the qubit in a uniform random choice of the two bases whose vectors are $`(|0\rangle+\lambda|1\rangle)/\sqrt2`$, grouping opposite phases into each basis. Read the system label $x$ in the computational basis **after** the controlled operation. The resulting bra on the input, conditional on the basis choice, is $`(\langle Px|+\bar\lambda\langle x|)/2`$. The extra factor $`1/2`$ in the effect is the basis probability.

Let $Q$ be the other local permutation, and let $`|c_{xy}|\le1`$. Define

```math
 B=\sum_{x,y}c_{xy}|Px\rangle\langle x|\otimes|Qy\rangle\langle y|.
```

Given the two results $`(x,\lambda),(y,\mu)`$, score $`4\mathrm{Re}(c_{xy}\lambda\mu)`$. By (2) the expectation on **every** input state is that of $`(B+B^\dagger)/2`$. The bound four on absolute score has no dimension factor, even for a dense phase table. The computation of $`c_{xy}`$ can take place entirely after both measurements. Neither observer needs a conditional basis supplied by the other.

## Applying the test to the clock

Write $`L=9m+1`$, $`\alpha=1/(4L)`$ and $`W=4L-1-\alpha`$. The [checked clock construction](j20-rank-mixed-purification.md#the-block) `d614482fb` uses a one-hot clock of $`2L`$ positions $i$, a selector and $`10m`$ scratch and data bits on Alice, and $`10m`$ scratch and data bits on Bob. Pad Bob with $`2L+1`$ pure zero qubits, ignored by all measurements. There are $`J=L^{21}`$ blocks, hence $`N=2J(2L+1+10m)=\Theta(m^{22})`$. For $`M=I,Z`$ use the ordered tests

```math
 B_{ijM}=T_i^\dagger M T_j,\quad T_i=U_i\langle i|,\quad Z=X C_{8m}.
 \qquad (3)
```

Here $X$ flips Alice's selector and $`C_{8m}`$ is a joint diagonal sign on the data. The clock transports $`U_i`$ consist of cyclic shifts and joint diagonal signs. The selector controls **only the phase** of a data step. The shifts of both data registers are unconditional. Consequently each $`U_i`$ acts on basis labels $`x,y`$ of the active nonclock systems as a joint sign times $`(P_i x,Q_i y)`$ for fixed local permutations $`P_i,Q_i`$. This property is closed under composition and inversion. For $M$ let $R$ be the identity or the selector flip on Alice. On the domain with clock $j$ the two permutations in (3) are therefore

```math
 (j,x)\mapsto(i,P_i^{-1} R P_j x),\qquad
 y\mapsto Q_i^{-1} Q_j y .
```

Extend the first map to all labels, for example by swapping the two clock words when distinct and applying the nonclock permutation on every clock word. The coefficient outside clock $j$ is zero, including on illegal words. On clock $j$ it is the product of the signs of the three steps on their successive labels. This realizes (3) by (2), even for $`i=j`$. A model allowing arbitrary Bob unitaries or a different Bob permutation on each Alice label need not have this factorization.

## Cost of independent settings

Each observer independently takes a fair branch coin. On the first branch they return the full computational outcome on their active systems. On the second they choose a slot uniformly from $H$ possibilities, where $H$ is the smallest power of two at least $`8L^2`$. Give one slot to each ordered triple $`(i,j,M)`$ in (3), and use a dummy outcome for unused slots. For a slot assigned to a triple use the local permutation test. Thus the setting and basis require at most $`2+\log_2 H`$ private fair bits per observer per block. The measurement outcomes need $`O(m)`$ bits each, with one additional local qubit sufficient for the permutation test. The number of possible reports is exponential in $m$. All report pairs count in TV, including mismatches. The scoring rule uses a matched triple only for its own conditional estimate.

Suppose that a rival block with purification rank at most $`d=2^{m/32}`$ across the enlarged halves has product transcript TV at most $`\tau=L^{-10}`$. TV is the weighted average over settings, leaving the local basis coins inside each permutation test. The double computational branch has probability $`1/4`$, so diagonal TV is at most $`4\tau`$. For each fixed triple the joint setting mass is $`1/(4H^2)`$, so the error of its conditional score mean is at most $`32H^2\tau`$. No assumption is made on the mass of any quantum outcome.

For clarity the substitution in [the one-way proof, (5) and its use](j20-rank-locc-clock.md#why-these-tests-suffice) is

```math
 \eta=4W\tau=O(L^{-9}),\qquad
 e=32 W L^2 H^2\tau\le 32768 L^{-3}.
 \qquad (4)
```

The diagonal estimate bounds scaled probability error for any subset of the computational records by $`\eta`$, including each excess test for the marginal caps. Each arm pairing sums $`L^2`$ of (3) with scale $W$ and the sign sectors use half sums or differences. Hence (4) gives precisely the two real expectation bounds of that proof. In its notation $`v_a`$ are the transported arm sums of the scaled purification, $`P_a`$ the two commuting opposite-arm support projections, and $`\Pi_{s_a}=(I+s_a Z)/2`$ with $`s_l=1,s_r=-1`$. The [projection estimates](j20-check-mixed-purification.md) `10215bc20` as used there require only these diagonal caps and the two real bounds. They give

```math
 \begin{aligned}
  \mathrm{Re}\langle v_l,v_r\rangle &\le -1+e,\\[0pt]
  \|\Pi_{s_a}v_a\|^2 &\le (1-\alpha)/2+e,\\[0pt]
  |\langle P_a v_a,ZP_a v_a\rangle| &\le O(L^2\sqrt{\eta})+2^{-\Omega(m)}
      =o(L^{-1}).
 \end{aligned}
```

Since $`P_a`$ commutes with $Z$ and fixes the opposite arm, this forces

```math
 2(1-e)\le -2\mathrm{Re}\langle P_l v_l,P_r v_r\rangle
 \le \sum_a\|P_a v_a\|^2\le 2(1-\alpha+2e)+o(L^{-1}),
```

impossible at large $m$. In particular the mismatched settings only reduce the precision of one intermediate bound. They do not require more repetitions.

Conditioning on any common positive history of completed block outcomes leaves a rival with a density on at most $d$ memory dimensions entering the next block. Purify this density locally at its first site and dilate the channels. The next block then meets the same purification rank constraint at its middle, and the target block is independent. Thus each conditional transcript has TV above $`\tau`$. Classical affinity is at most $`\sqrt{1-\tau^2}`$ by Cauchy–Schwarz. Summing from the last block gives affinity at most $`\exp(-J\tau^2/2)=\exp(-L/2)`$, with null histories contributing zero. TV is at least one minus affinity. This proves (1) for sufficiently small $c$.

## What changes

[Aubrun and Lancien, Theorem 3, p. 7](https://arxiv.org/pdf/1406.1959v2#page=7) give pairs in local dimension $D$ with perfect one-way discrimination and local distinguishability norm at most $`C/\sqrt D`$. A dimension-independent passage from one-way tests to product measurements would contradict this. Here the additional hypothesis is that the support permutation factors locally, while the joint phases can be arbitrary. The small number of transported tests makes independent setting choices affordable. This use of the elementary polarization identity does not claim priority for (2).

The [online comparison](j20-rank-locc-clock.md#emitter-versus-online-answers) continues to apply. A sequential classical responder seeing Alice's joint request first and Bob's later may use at most $`(1+2J/\epsilon)^{255}`$ persistent labels for error $`\epsilon`$. It stores a nearby conditional Bob state from a trace-distance net of resolution $`\epsilon/J`$ in affine dimension at most 255. This compares the same target under different timing. It neither gives two independent noncommunicating responders nor requires the emitter to simulate any unobserved settings. The present lower bound concerns a state submitted before the independent choices. It makes no claim for per-qubit measurements, a bounded output alphabet for each whole half, or rival orders chosen by permutation.

## Checks

Run `python3.13 -B metrics/information-dec20b/j20-rank-simultaneous-clock.py` with NumPy. All 36 pairs of permutations on three letters are checked with sign, complex phase and partial-domain coefficients. The controlled inverse implementation and scored Hermitian matrices agree numerically on all 108 cases. Conjugating just Bob's phase in the score breaks 81 cases. An Alice-controlled flip of Bob's bit fails the local permutation support premise for both Bob permutations. This control tests the specific decomposition only. The script checks 512 setting and error budgets by rational arithmetic.

The [Lean file](j20-rank-simultaneous-clock.lean) checks the per-edge sum and complex first moment, product scaling and scalar score bound with standard axioms. Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-simultaneous-clock.lean` from `lean/` with pinned dependencies on `LEAN_PATH`. The gate factorization, POVM construction, substitution in the projection argument and repetition are hand proofs.
