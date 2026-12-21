# Opposite supports in the mixed-state clock test

CHECK · `j20-check-mixed-purification` · 21 December 2026 UTC. I confirm [RANK (1)](j20-rank-mixed-purification.md) `d614482fb`. In the specified order, the target qubit chains have operator Schmidt rank at most 256 at all prefix cuts. The infimum trace distance from all sequential generators with persistent dimension at most $`2^{cN^{1/22}}`$ tends to one for sufficiently small absolute $`c\gt0`$. This is dimension. Expressed as the logarithm of dimension the obstruction is polynomial in length. The maps can depend arbitrarily on position, horizon and target. All persistent classical labels count and the emitted systems cannot be read back. Fresh local environments are unrestricted.

I knew earlier purification and rank reviews and the title of [SYNTH](j20-synth-purification-prior.md) `232af9439`. Before reading the argument I predicted that a reduced cross term could constrain a whole purification despite the environments. I tested the sign sectors, ordering, singular-value estimates, control labels of the local projections and conditioning on prior measurement outcomes.

## Positivity and cut charges

Use the parent's $`L=9m+1`$, $`\alpha=1/(4L)`$, nonclock dimension $`D=2^{20m+1}`$ and involution $`Z=X C_{8m}`$ with selector flip $X$ and data sign $`C_{8m}`$. In each eigenspace of $Z$ the legal one-hot path has ordinary difference energy and endpoint terms with coefficients $1$ and $`-\alpha`$. Add a zero vertex beyond the positive endpoint. The sum of the resulting $`2L`$ increments is the negative endpoint value up to sign. The squared norm of this value is at most $`2L`$ times the augmented energy. Thus at least half that energy remains. Vanishing forces all legal amplitudes to vanish. The illegal clock space is zero. Both sign sectors have dimension $`D/2`$ by the selector flip. The trace is $`DW`$ for $`W=4L-1-\alpha`$.

Writing each outward update as $`U_{t+1}=U_t G_t`$ gives $`U_t^\dagger U_{t+1}=G_t`$. Over a full register cycle each matched position contributes its sign once and the permutation disappears. At the last clock value the unitary is the scratch phase times the selector-controlled data phase. Conjugating $Z$ therefore leaves just $X$ since flipping the selector exchanges the controlled and uncontrolled sectors. This checks the endpoint simplification with the physical conjugation in the stated order.

Across a physical cut the legal clock identity splits according to the location of the excitation, costing at most two product operators. Both diagonal endpoint corrections are supported on single clock configurations and each uses one selector operator. Both orientations of the center edge cost one product each. For one direction of one gate type the clock matrix units split into internal left edges, internal right edges and at most one straddling edge. A cyclic register shift across a split register can be written with four products indexed by the two crossing bit values. Contiguity permits at most one register split, even when the gate shifts both parties' registers. The diagonal sign is identity minus twice a product of single-site projectors. Adding these costs gives $`2+2+2+8\cdot3\cdot4\cdot2=198\le256`$. This calculation uses the physical operator. Conjugation by a general clock-dependent change of basis need not preserve operator rank.

## A phase estimate without discarding small coefficients

Let $`H=2^h`$ and $`C_h`$ multiply letter pair $`x,y`$ by $`(-1)^{x\cdot y}`$. For a vector of Schmidt rank at most $d$ with arbitrary additional local registers, cap the two marginal squared masses at $`Kw/H`$. Write $e$ for their summed excess over the cap, as in (2). For a projection $P$ of rank at most $b$ on either entire side I obtain the alternative bound

```math
 \|P C_h v\|\le\sqrt e+\sqrt b\,d\sqrt{Kw}\,H^{-1/4}.
```

Apply local diagonal shrinkages with factors in $`[0,1]`$ computed from the original marginals, using factor one on zero rows. They preserve or reduce rank. The squared change is at most $e$ by $`(1-ab)^2\le(1-a^2)+(1-b^2)`$ on each cell. The clipped masses satisfy both caps even at zero cap.

Take a nonzero Schmidt term $`s\,u\otimes v'`$ of the clipped vector. The slices of both unit factors have norms at most $`\sqrt{Kw/H}/s`$. Indeed the full marginal at a letter is the sum of squared slice norms weighted by squared Schmidt coefficients, by orthogonality on the opposite side. After the phase the coefficient matrix of this term factors through the sign matrix with the two slice matrices on its sides. A slice map has mutually orthogonal columns when the letter register is included. Complex transposition preserves singular values. The sign matrix has operator norm $`\sqrt H`$. Hence the term's operator norm $p$ satisfies

```math
 p\le s,\qquad ps\le Kw/\sqrt H,\qquad p^2\le Kw/\sqrt H .
```

The first inequality is the Frobenius bound because the phase is unitary. Summing the last bound in norm across terms and using rank at most $b$ after one-sided projection proves the estimate. At zero cap the clipped vector vanishes. For positive $w$ the parent’s (2) also follows by bounding the small terms below $`H^{-1/8}`$ after scaling by $`1/\sqrt w`$ in Euclidean norm and using the second inequality for the rest. No bound on an individual environmental dimension enters either calculation.

## The projections and the scaled tests

Assume a rival purification has rank $`d\le2^{m/32}`$ at the party cut and reduced trace distance at most $`L^{-10}`$. Scale its vector by $`\sqrt W`$. Its reduced discrepancy from the physical operator divided by $D$ is at most $`\eta=2W L^{-10}\le8L^{-9}`$ in trace norm. Extract its legal clock slices $`f_{a,t}`$. This is local to Alice and preserves the rank bound. Write $`v_{a,t}=U_{a,t} f_{a,t}`$ and $`v_a=\sum_t v_{a,t}`$ for the transported arms. Transport need not preserve their ranks.

The map $`T_a=\sum_t U_{a,t}\langle a,t|`$ on physical systems has $`T_a T_a^\dagger=LI`$. The cross test $`T_l^\dagger T_r`$ and sector tests $`T_a^\dagger\Pi_{s_a}(Z)T_a`$ therefore have norm at most $L$. Trace duality works for the cross test even though it is not Hermitian. On the target, summing clock blocks across arms leaves just $`-I/D`$. Within one arm internal differences cancel and the center and endpoint give $`(I-\alpha\Pi_{s_a}(Z)+\Pi_{-s_a}(Z))/D`$. Thus

```math
 |\langle v_l,v_r\rangle+1|\le L\eta,\qquad \left|\|\Pi_{s_a}(Z)v_a\|^2-(1-\alpha)/2\right|\le L\eta .
```

All tests automatically omit illegal clock configurations. Every single physical clock diagonal block of the target on this scale is at most $`2I/D`$, including the corrected endpoints.

Use Alice to project the left arm and Bob to project the right. For each projecting party fix the computational data and the scratch for the **opposite** arm. In this fiber the range space is on the remaining scratch and all local environments, including any environments attached to clock sites. For each opposite slice first perform its local permutations, then restrict its local Schmidt factors to these fixed labels. On Alice restrict separately for each selector value and take the span across both values. Use that same projector for both values. Each fiber has rank at most $`2Ld`$. Indeed each permutation is local, and after fixing those labels the opposite arm's remaining diagonal phase is a unitary on the other party. With Bob projecting, the selector belongs to that other party already. Thus each projection fixes every opposite slice, without needing a low rank for the transported opposite slice globally.

The projectors commute with $Z$ because they do not mix data labels and are independent of the selector. They commute with one another because they act on different parties. Consequently

```math
 \langle P_l v_l,P_r v_r\rangle
 =\langle v_l,P_r P_l v_r\rangle
 =\langle P_r v_l,v_r\rangle
 =\langle v_l,v_r\rangle.
```

Merely bounding the projected norms would not imply this identity.

## Two applications of the phase estimate

For outer times $`t\gt m`$, move the local permutations first. The complete scratch phase remains and the data gate can be absorbed on the other side after the same fiber restrictions, splitting Alice's selector when she projects. Let $j$ index these restrictions and $`w_j`$ be their uniform nonclock probabilities. For the joint labels of $j$ and either scratch letter, the sum of excesses over $`2w_j/2^m`$ is at most $`\eta`$ per side. The union of all offending cells at this time is one physical projection, tested after undoing the permutations. Its target mass is at most the sum of the caps by the diagonal block bound. No division by the candidate's fiber weights is needed.

Apply the phase estimate on each unnormalized restricted vector with $`H=2^m`$, $`b=2Ld`$, $`K=2`$ and $`w=w_j`$. The orthogonal sum across fibers and triangle inequality give

```math
 \|P_a v_{a,t}\|\le\sqrt{2\eta}+2\sqrt L\,d^{3/2}2^{-m/4}\le\sqrt{2\eta}+2\sqrt L\,2^{-13m/64}.
```

For inner times through $m$ the product uses only scratch gates. After removing local permutations its diagonal scratch phase is a sum of at most $`2^m`$ products by expansion on one scratch letter. The transported rank is thus at most $`2^m d`$. Clip the two data marginals separately for each time to $`2/2^{8m}`$, at vector cost at most $`\sqrt{2\eta}`$ by the same union test. Projection $`P_a`$ is local and commutes with both data measurements. If $u$ is the projected sum of these clipped inner vectors then

```math
 \mathrm{rank}_{\rm Schmidt}(u)\le d'=L2^m d,\qquad \|u\|\le\sqrt2 L,\qquad \max(\text{data marginal masses of }u)\le 2L^2/2^{8m}.
```

The last estimate is the squared triangle inequality at each letter. Project $`Zu`$ onto the Alice Schmidt support of $u$, rotating this test by the selector flip to apply the phase estimate. It has rank at most $`d'`$ even though it is selected after seeing the entire purification. With zero excess this gives

```math
 |\langle u,Zu\rangle|\le 2L^2(d')^{3/2}2^{-2m}\le 2L^{7/2}2^{-29m/64}.
```

The distance from $`P_a v_a`$ to $u$ is at most $`L(\sqrt{2\eta}+2\sqrt L\,2^{-13m/64})`$. The two norms are $`O(L)`$ by the single clock tests. The expectation of $Z$ therefore changes by $`O(L^2\sqrt\eta)+2^{-\Omega(m)}=o(1/L)`$. Each projected arm now has squared norm at most $`1-\alpha+2L\eta+o(1/L)`$ by commuting the projection through the smaller sector test. This contradicts the preserved cross magnitude at least $`1-L\eta`$ since $`\alpha=1/(4L)`$. All estimates are uniform in the choice of purification.

## Composition against a correlated competitor

A generator of dimension $d$ gives a purification of rank at most $d$ across any fixed cut by retaining local dilations. Purify the initial density at the first site and leave residual memory at the last. Conversely a common pure extension with these ranks gives a sequential generator by mapping each right Schmidt support isometrically into the next site and the following right support. This uses the supplied order.

For $`J=L^{21}`$ consecutive independent target blocks, fix any rival generator of the bounded memory dimension. Measure completed blocks successively. On each history positive under both states, the rival's current memory is a density on exactly its paid space. Tracing the past after the measurement and running the remaining channels from that density gives the conditional next block, because no emitted site is reused. There is no need to carry a purification of the entire preceding history into the generator. The target block remains fresh. Choose the binary positive-part test for these two conditional block states. The measurement tree depends on the rival but is a single measurement on the output, and sends nothing back to the generator.

At each common history binary TV exceeds $`L^{-10}`$, hence affinity is at most $`\sqrt{1-L^{-20}}`$ by Cauchy on square roots. At a history with zero probability on either side all descendant contributions to affinity vanish. Induction summing the conditional affinities bounds the affinity of full records by $`(1-L^{-20})^{J/2}\le e^{-L/2}`$. Therefore trace distance is at least $`1-e^{-L/2}`$. Only one block meets any cut internally. The length $`N=J(2L+20m+1)=\Theta(m^{22})`$ permits an absolute positive $c$ as stated, also under padding to intermediate sizes by ignoring trailing sites.

## Scope and checks

[De las Cuevas et al. v3, Result 2](https://arxiv.org/pdf/1308.1914v3#page=4) separates exact ranks on classical states. [Jain et al. v3, Theorem 8](https://arxiv.org/pdf/1405.6015v3#page=6) treat approximate bipartite generation at fidelity tolerance. In the distinction of `232af9439` this argument rules out **every** purification at the block cut with squared tail beyond $d$ at most $`L^{-20}`$, since normalized truncation would give pure trace distance at most $`L^{-10}`$. The fixed-error chain conclusion uses repetition. It does not imply constant-error hardness on a lone cut. Nor does it charge an arbitrary decomposition into low-rank pure states when a common mixture label is free. In common coordinates a fixed data and scratch string and selector eigenstate of $X$ leave just a positive path matrix. Returning each pure clock component to physical coordinates sums at most $`2L`$ product vectors. Thus mixed-state Schmidt number would test a different resource. No priority or unrestricted-order assessment.

[Python](j20-check-mixed-purification.py) cleared denominators and used integer elimination on all 18 physical cuts of a reduced 19-qubit example with two-bit scratch shifts and one-bit data, obtaining maximum rank 12. It also checks 36 worst singular projections after clipping on complex arrays numerically. Neither test proves the asymptotics. [Lean](j20-check-mixed-purification.lean) proves the inner product identity from opposing supports, the scalar phase estimate step and the binary affinity induction step under Lean 4.19.0 at trust zero with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. Positivity, general rank counts, projection construction, error estimates and sequential argument remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-mixed-purification.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-mixed-purification.lean)
```
