# Removing one shared negation on positive guard trees

**BAND · reuse · candidate.** The new positive construction composes through AND and OR using only monotonicity of the total output. It is polynomial on a weighted class of depth-three guards and on growing trees assembled from such pieces, including examples with exponential optimized boundary price and superpolynomial first-hit length. On all read-once trees it gives a subexponential bound. The question of polynomial positive DAGs for every such source remains open.

There is a precise limit to using just the two frozen branches. On the depth-three class the weighted test exactly characterizes polynomial common simulation, even allowing polynomially many wirings chosen after seeing the source. On two fixed guard families, linear-size sources can require **linearly many bits of wiring selection**. The outputs used to prove this last statement have short positive circuits.

## Prediction and test

The initial prediction, informed by [the known two-port obstruction](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md), was that a shared branch-query rule could not be polynomial for all trees. The prospective part was that separate extension and restriction costs would still compose and give polynomial cases beyond optimized boundary replacement. The first test was disjoint ORs of unequal conjunctions joined by AND, also testing the dual. The prediction survives. A useful strengthening is to permit arbitrary formal replies at each node and instantiate the branches only once the whole tree is assembled.

Count all $s$ gates including one unary NOT on the positive guard $G$. Inputs, constants and sharing are free. Other gates are binary AND and OR. The output $`F=A\lor(B\land\neg G)`$ is increasing on all $n$ independent bits. Obtain ordered positive $`A\le B`$ by freezing the same NOT at every use. Depth and fan-out are unrestricted.

## What is proved about actual circuit size

| Guard class | Positive DAG upper bound for every compatible source |
|---|---|
| AND or OR of two guards already admitting unrestricted polynomial elimination | Polynomial by [patching the first output](compose.md#closure-for-unrestricted-redesign). Either elimination may inspect its full input circuit. Iteration can multiply exponents. |
| Any tree of pieces with formal replies | For root slot counts $p,q$ and combining cost $h$, at most $`(p+q)(s-1)+h`$. [Equations (2) and (3)](compose.md) give the hypotheses and composition costs. |
| Depth three with disjoint ports | $`(s+1)n^{O(1)}2^{O(\tau)}`$, with $`\tau=O(\sqrt n)`$. [Equations (4)–(7)](rows.md) handle arbitrary positive gate sizes. |
| Arbitrary positive formula with $N$ leaf occurrences | $`(2s+N)2^{2\sqrt{N\log_2(2N)}}`$ by [projecting the two boundaries](trees.md). Read-once gives $`N\le n`$. |

For the depth-three test, in the dual orientation write $`G=\bigvee_i\bigwedge_j\bigvee_{k=1}^{r_{ij}}x_{ijk}`$. Each row has log count $`W_i=\sum_j\log_2 r_{ij}`$. Use

```math
\tau=\max_{d\in\mathbb Z_{\ge1}}\min\left(d,\sum_i\log_2\max(1,W_i/d)\right).
```

In particular $`\tau=O(\log(n+2))`$ suffices. [The separating family](lists.md#one-example-separating-the-tests) has this property with every variable essential, even though $`P=2^{\Theta(n)}`$ after optimizing the replacement guard and both directions. Its shortest signed first-hit list is superpolynomial by (8)–(9). Explicit two-port row covers in both orientations also require exponential length. [Substitution of the pieces](trees.md#substituting-stronger-pieces) retains the first two separations at growing alternation. Thus neither counting projected boundaries on individual leaves nor a single signed decision list exhausts (2).

## What fails for whole classes of simulations

* [The ordered query experiment](rows.md#the-lower-test-with-unequal-choices) allows both branch answers at each positively computed word, adaptation and free positive processing. On disjoint rows a polynomial simulation common to all branches exists exactly when $`\tau=O(\log(n+2))`$. [Equation (16)](menus.md) preserves that criterion even with polynomially many entries and fixed pointwise advantage. The construction uses the original guard ports.
* For the [perfect alternating binary tree](balanced.md) the sharp common count is $`2^{\Theta(\sqrt N)}`$ with $N$ leaves. The obstruction already works on essential linear-size sources. For this family and the square two-port family, [equations (17)–(18)](linear.md) force $`\Omega_c(N)`$ bits to select from a menu when each wiring has at most $`N^c`$ sites. The test sources cost at most $`32N`$ for every fixed $c$ at sufficiently large lengths.
* [Equation (19)](information.md) permits an arbitrary random compiler. On the constructed families with $`K=\Theta_c(N)`$ addresses, the optimal information about the source in a wiring is $`K(1-H_2(\epsilon))+o(K)`$ bits at fixed pointwise error $`\epsilon\lt1/2`$. The same rate holds for the log menu size with random selection. Fixed assignment with random evaluation needs $`K-o(K)`$ bits. The extra argument beyond classical random access coding is to bound information from adaptive oracle calls.

## Remaining decision

By [monotone balancing, projection and the essential-input construction](balanced.md#equivalence), polynomial elimination for all polynomial-size positive formula guards is equivalent to polynomial elimination on just the perfect alternating family with linear-size sources and every input essential. This equivalence permits arbitrary redesign. General positive guard DAGs of unbounded formula size lie outside it.

The first missing implication is a way to exploit **internal** branch gates at the balanced test, or a superpolynomial lower bound against every positive DAG for a particular compatible output. Counting selections does not supply that implication. The concrete next check is independent scrutiny of (14)–(19), especially whether an arbitrary first differing query still passes through the decoder, and the information conditioning when the wiring itself is random. For further construction the balanced test gives one fixed family on which a branch-specific rewrite would change the full formula-guard answer.

[Checks, external comparisons and replay](checks.md) separate semantic Lean proofs, finite controls and hand arguments. No independent review or priority determination is claimed.
