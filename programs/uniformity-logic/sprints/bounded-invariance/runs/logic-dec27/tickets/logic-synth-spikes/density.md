# When exact prefix transport is available

There is a stronger comparison that detects the cost of collisions. For an **effective joint clock** require a total computable $f$ bounding the shortest affirmative time by

```math
 (n+|E|+2)^{f(E)}
```

for every clean unary horizon $n$ of every tester $E$. In the deterministic version bound all pairs. This extra condition is absent from [the four questions](answers.md). Clocks per code and per code length are interchangeable here by taking maxima over the finitely many codes of each length.

Consider the following density condition.

```math
 \exists d\in\mathbb N_{\gt0}\quad
 \#\{T\le x^d:h(T)\ge x\}\ \ge x
 \quad\text{for every sufficiently large integer }x. \qquad (3)
```

**Claim.** For both versions of the effective joint clock, (3) is necessary and sufficient for the implication from $Y[h]$ to $D$ at every common charged oracle. It is also the criterion for the existence of an oracle-independent exact transport of the joint predicate by a computable tester transformation with a computably polynomial unary bound map, valid at all these oracles. Sufficiency works for ordinary machines too. Necessity in this claim is only for the all-oracle quantifier.

## Enough different lengths

Say $T$ fits $t$ if [the two inequalities](routing.md#how-far-must-one-look) in (2) hold. Under (3) there are at least $t$ fitting parameters through $`(t+2)^e`$ for some fixed positive integer $e$. Indeed take $`x=(t+2)^{16}`$ as before, and increase the power for small $t$. For each fixed $t$ the number of fits is unbounded by applying the same argument at arbitrarily large parameters.

Set $g(0)=0$. For each subsequent $t$ choose the first fit **strictly above** $g(t-1)$. To see the polynomial bound, any fit for $t$ fits every preceding positive parameter. If such a fit at most $g(t-1)$ was skipped, look at the first choice reaching or exceeding it. The skipped point was then available, contradicting greedy choice. So at most $t-1$ fitting points have been passed. This proves $`g(t)\le(t+2)^e`$.

An encoder computes $g(t)$ in polynomial time. The decoder, given $T$, reconstructs this selection **only through** $T$. Keep the next unassigned positive source parameter. Scan positions from one through $T$, incrementing it once when the current position fits that parameter. This uses the unary cap subroutine in logarithmic work and polynomial time. At $T$ permit exactly the tag just assigned there, rejecting unused positions and every other tag. The decoder is total with an effective fixed clock even on a cap failing (3). For fixed $h$ a witnessing power and finite threshold in (3) can be hardwired for bounding the encoder. No uniform extraction of either from cap codes is asserted.

Now through destination length $N(g(t))$ precisely the source parameters one through $t$ can cause errors. Include zero and untyped horizons as in [the grouped map](routing.md#clean-horizons). This gives a true joint equivalence on every individual query. Composing the given effective polynomial with the computable fixed description transformation and polynomially bounded padding gives the new effective clock. The same proof works for joint finite soundness after accounting for its custom bit. Pointwise queries on clean prefixes also stay at clean prefixes. The [ordinary proof maps](answers.md#short-proofs-and-deterministic-writers) still apply.

## The adverse case

When (3) fails, [one recursive oracle](splitting.md) gives deterministic effective joint inspection for $Y[h]$ and defeats even effective shortest affirmative times for joint absence for $D$. This excludes the claimed exact transport by composition. It also excludes a deterministic procedure querying any fixed computably specified finite list of $Y[h]$ testers per source using a computable polynomial time bound, even with adaptive horizons and common raw oracle calls, if required to work at every oracle. Indeed on that oracle replace each joint query by its effective decider and take the maximum of its exponents on the list. The same argument works with shortest affirmative times for such a nondeterministic procedure. The finite list and the computable clock are material restrictions.

## Isolated values and long gaps

Let $h(T)=T$ on a fixed unbounded support and zero otherwise. Membership in each example below is decidable from unary $T$ within the required cap resources.

* At $`T_j=2^{2^j}`$ the next point is the square of the last. Hence $`H(X)\ge\sqrt X`$ from the first point onward, even with zero budget at every neighboring length. There are only $`O_d(\log\log x)`$ positive points through $`x^d`$. Condition (1) holds and (3) fails. The unrestricted per-description comparisons are all valid. The effective joint comparison fails at some common oracle. The [mixed pair](answers.md#joint-absence) illustrates the difference.
* At $`T_j=2^{2^{j^2}}`$ the ratio of consecutive base-two logarithms is $`2^{2j+1}`$. Immediately before $`T_{j+1}`$ the prefix maximum is $`T_j`$. This violates (1) for every positive power. [All four implications can fail together](converse.md). For these examples test a power of two, test its exponent for being a power of two and, in the second example, test the latter exponent for being a square. No enumeration up to the next point is required.
* At $`T_j=2^j`$ and all integers from $`T_j`$ through $`T_j+\lfloor\sqrt{T_j}\rfloor`$, put $h(T)=T$. The first dyadic point at least $`x^2`$ provides at least $x$ positions through $`x^3`$ for large $x$, so even (3) holds. Membership uses the most recent dyadic point and an integer square comparison.

The **height** of the spikes matters separately. Keeping the first support but setting its values to $`\min(T,L(T)^4)`$ violates (1). Positive positions alone do not decide even the original comparison.

## Verification boundary

[Greedy.lean](Greedy.lean) proves that the greedy count covers each parameter with enough fits, the ordering of successful assignments and the equivalence between prefix coverage and existence of a fitting assignment in the prefix. The cap argument is the decoded capacity $B$, distinct from the physical opportunity count $h$. [gaps.py](gaps.py) checks 1,128,960 greedy prefix cases at small artificial capacities and the arithmetic of the three supports. Its stage checks include 100 allocation budgets, 400 slot layouts and 24 samples satisfying the large-size comparison, with illustrative state coefficient seven. The uniform estimates and the unbounded searches in the theorem are mathematical arguments.
