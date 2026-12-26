# Excluding a positive subset using one sign in each block

**VALUE · cr-minimal · 26 December 2026 UTC · candidate.** Consider the [alternating four-spin source and its visible quadratic comparator](../cr-rate/result.md). The limiting list cost at whole-word TV $`1/8`$ is the one-block price $C$ in either class below. This holds at every fixed tolerance in $`(0,1)`$. The lower bound holds for a list mixing the classes, with a separate choice of graph and distinguished signs per label.

* **One sparse sign.** In every block some physical sign has at most one neighbor outside the block. The other three can have arbitrary cross interactions. This strengthens the two-sign result in [the first proof](sweep.md) at `1cd30923d23c9cb4fac16cffd931ad36fb9efd5e`.
* **One sign on a separate graph.** Designate one sign per block. All its exterior neighbors must also be designated. Allow arbitrary interactions among the remaining triples and arbitrary interactions within blocks. Partition the designated signs into five groups numbered modulo five, with edges only between consecutive groups. This includes every bipartite graph by using two consecutive groups. It includes any cycle of length at least four, since even cycles are bipartite and there is a closed walk on the five-cycle of any odd length at least five. Each consecutive pair of groups may be fully connected.

Both proofs find a nonempty subset with nonpositive **marginal** score. If the two chosen signs of a pair of blocks are each other’s only outside neighbor, the second test handles them together. We give a more general sufficient condition, its resource cost and a triangle where one step of the argument fails.

## The subset test

Fix one joint law $Q$ and write $`f(S)=H_Q(X_S)+\sum_{i\in S}\mathbb E_Q V(X_i)`$ for the score in nats as in [the first proof](sweep.md#one-joint-law). For any nonempty subset $S$ of blocks choose one sign $`T_i`$ at each block in $S$. The three others form $`R_i`$. Denote the full vector of selected signs by $T$. Partition $S$ into an ordered list $O$ and five disjoint groups $`G_0,\ldots,G_4`$. Empty parts are allowed. Use the following conditions.

1. Reveal $T$, then visit $O$ in the specified order. For each step every connected component of the remaining exterior misses at least one of the current triple's signs. The exterior here includes all still unrevealed signs outside the current block, **including those outside $S$**. Complete internal pairs as in the first proof.
2. For $`i\in G_j`$ every exterior neighbor of $`T_i`$ is among the selected signs in $`G_{j-1},G_{j+1}`$. In particular the distinguished signs in these groups have no edges to blocks outside $S$. There is no condition of independence on their actual joint marginal.

Then **$`f(S)\le0`$**, regardless of the law induced by summing out all blocks outside $S$. This excludes a shortest positive score, since in one of those every nonempty marginal score is at least the full positive score by pinning that subset. More generally the test can be repeated. Condition on the entire certified subset and apply another subset test in the induced graph. The chain rule bounds the joint score by the sum of the bounds. The graph certificate depends on a support and order, so each test works for every positive-probability pin of earlier subsets. Passing to limits is valid by continuity.

### Proof on the same marginal

Put $`L=\ln2`$ and $`D=|S|L-H(T)`$. The chain rule starts with $`-D`$ after reserving $L$ per block from the potential. Each ordinary step on $O$ contributes at most zero, by the quadratic marginal proof in [sweep.md](sweep.md#a-simultaneous-choice-of-pins-and-order). The remaining entropy, conditional on the previous reveals, is at most the sum of the individual $`H(R_i\mid T)`$ over the five groups.

For $`i\in G_j`$ write $`Z_j=(T_{G_{j-1}},T_{G_{j+1}})`$. Condition only on $`Z_j`$. After summing out the rest, all terms involving $`T_i`$ in the log weight of $`(T_i,R_i)`$ are a field and pairs inside that block. Indeed the summed variables have no edge to $`T_i`$ and the conditioned neighbors merely shift its field. The remaining log weight can include an arbitrary function of $`R_i`$. Apply the [half-deficit lemma (1)](port.md#claim) on each fiber and average. Since $T$ contains $`T_i,Z_j`$ this gives

```math
\begin{aligned}
H(R_i\mid T)+\mathbb E w_{Y_i}
&\le H(R_i\mid T_i,Z_j)+\mathbb E w_{Y_i}\\[0pt]
&\le \tfrac12\big(L-H(T_i\mid Z_j)\big).
\end{aligned} \qquad (1)
```

Write $`U_j=T_{G_j}`$, $`h_j=H(U_j)`$ and $`r_j=H(U_j\mid U_{j-1},U_{j+1})`$. The sum of arguments in parentheses in (1) is at most $`\sum_j (|G_j|L-r_j)`$ by conditional subadditivity. We claim

```math
2H(U_0,U_1,U_2,U_3,U_4)\le\sum_{j=0}^4(h_j+r_j). \qquad (2)
```

Write $`H_{23}`$ for $`H(U_2,U_3)`$ and likewise for other strings of indices. Use two entropy covers, keeping the conditional entropies when a group has both neighbors available. With $`H_*=H_{01234}`$,

```math
\begin{aligned}
H_*&\le h_0+H_{23}+r_1+r_4,\\[0pt]
H_*&\le H_{1234}+r_0,\\[0pt]
H_{1234}+H_{23}&\le H_{123}+H_{234}\le h_1+h_3+r_2+h_2+h_4+r_3.
\end{aligned}
```

The third line uses submodularity and then conditioning on two neighbors. Adding gives (2). This is the two-cover proof of [Christofides and Markström, Theorem 6.2, pp. 13–14](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p192/pdf#page=14) with all five conditional residuals restored. Their cycle guessing problem has deterministic recovery at each vertex on a winning set. Here the groups may have different sizes and arbitrary dependence. No deterministic recovery is assumed.

Put $`g=\sum_j|G_j|`$. By (2) and $`\sum h_j\le g L`$,

```math
\sum_j(|G_j|L-r_j)\le 2(gL-H_*)\le2D,
```

since $`H(T)\le H_*+|O|L`$. Thus (1) spends at most the initial deficit $D$. This proves $`f(S)\le0`$. Every entropy and conditional entropy in the sum comes from the original joint law.

### Why one sparse sign suffices

Choose one sign of exterior degree at most one per block. Any block with exterior degree zero at that sign works alone, choosing a different pin and using the ordinary step. Otherwise point each block toward the block containing the unique outside neighbor of its chosen sign. Follow arrows to a directed cycle.

* If any arrow on the cycle lands on the chosen sparse sign of its destination, those two signs must form a reciprocal pair. Use these two blocks as $S$, with the sparse signs in groups zero and one. They meet the second condition, regardless of where the other six signs connect.
* Otherwise, in each block of the cycle choose the **incoming** endpoint as its pin. This leaves the sparse sign in its triple and its sole exterior neighbor is now pinned. Use just the cycle for $S$ and put all its blocks in $O$ in any order. Its marginal has nonpositive score even if the three other signs of each block reach all blocks outside the cycle.

Remove the certified blocks by conditioning and repeat. This also identifies the precise use of strict subset positivity. A large surrounding graph cannot repair the score of any one of these subsets in a shortest violation. The argument can be implemented with a directed graph of outdegree at most one. A scan after each removal is polynomial. One can also follow the original arrows and work back from sinks and cycles.

### A class missed by all fixed transversal orders

Take five blocks, join the selected signs in a five-cycle, and put every possible cross edge between the triples of other signs. If a transversal removes two or more selected signs, two of the resulting triples have complete bipartite cross support. If at most one is removed, two adjacent selected signs survive. Their two triples use all three signs toward each other. Either pair obstructs every order in [the pointwise test](sweep.md#recognizing-failure). This holds for any nonzero strengths, and arbitrary numbers of disjoint groups are allowed. In fact it is enough that the designated graph contain two disjoint edges. In this example no spin has exterior degree one or zero.

## Price for approximate graph conditions

For the ordinary steps use the bounds in [sweep.md (1)](sweep.md#cost-of-nearly-passing), with the full unobserved exterior in the components. For a grouped block $`i\in G_j`$, sum the absolute strengths of exterior edges of $`T_i`$ whose other endpoint is **not** in $`Z_j`$. Call the sum $`\epsilon_i`$, with each pair in the log weight counted once. Add the following per-block allowance in nats.

```math
\min\left\{\ln\sum_y e^{w_y},\ 1.77\,\epsilon_i\right\}. \qquad (3)
```

To verify it, fix $`Z_j`$. After summing out the exterior, the conditional half log odds of $`T_i`$ given $`R_i`$ differ from an affine function by at most $`\epsilon_i`$. Deleting the indicated terms changes each of the two log partition functions by at most that much by the integrand ratio. For comparison keep the actual distribution of $`R_i`$ and replace its conditional field by that affine function. The mean of the binary sign changes by at most $`\epsilon_i`$ pointwise since $`\tanh`$ is Lipschitz with constant one. Thus the potential expectation changes by at most $`1.02\epsilon_i`$ by $`|d_j|\lt1.02`$ in the [local calculation](port.md#reduction-to-five-real-parameters), where the index there denotes a sign pair. The conditional sign entropy changes by at most $`\epsilon_i/2`$ since $`|B'(t)|=|t|/\cosh^2 t\le1/2`$.

The **marginal** sign entropy also changes by at most $`\epsilon_i/2`$. For random affine field $b$ average over the fixed triple law and consider $`\mu(u)=\mathbb E\tanh(b+u)`$. Since $`0\le\mu'(u)\le1-\mu(u)^2`$, the inverse hyperbolic tangent of the mean moves by at most $`|u|`$. The actual mean lies between $`\mu(-\epsilon_i)`$ and $`\mu(\epsilon_i)`$. Apply the same entropy derivative bound. In the left side of the local inequality with half the deficit added, this term has weight $`1/2`$. This proves the second allowance in (3). The other follows from $`H(R_i\mid T)+\mathbb E w_{Y_i}\le\ln\sum_y e^{w_y}`$ and the nonnegative right side of (1).

All allowances hold for arbitrary earlier pins. They do not increase after additional whole-block pins or normalized powers up to one. To see this, restrict the certificate to the remaining blocks in the same order and groups. Outside edges can disappear, and splitting a component can only decrease the sum of minima at an ordinary step. Extra fixed signs merely shift fields. Inherited empty subsets can be skipped.

Consequently if the total allowance for each label is at most $`r\beta+o(r)`$ uniformly, the same [fixed-error argument](sweep.md#fixed-error-implication) gives

```math
\liminf_r r^{-1}\log_2 M_r\ge C-\beta/\ln2 .
```

Overlap is exponentially small below this rate by a fixed gap. In particular any sublinear total allowance suffices for the sharp price when products are allowed. The order, partition, pins and auxiliary calculations cost no message bits. They are deterministic proof choices on an individual component. Given a certificate its graph conditions can be tested in polynomial time. Exhaustive search over orders and assignments is finite, with no general polynomial search claim. The upper bound uses the parent product construction. There is no bound on learning, optimal codebook search, numerical precision or sampling time.

## Triangle control on a single quadratic law

The analogue of (2) for three groups with both other groups as neighbors can fail even on selected signs from a positive visible quadratic law. Here are three blocks with first signs $`T_1,T_2,T_3`$ and second signs $`U_1,U_2,U_3`$. Use one more physical sign $B$ in block one. All remaining signs are free. Put $`P(t)=\sum_{i\lt j}t_it_j`$, $`\gamma=\ln2`$, and let $`k=k(\gamma)`$ be the cubic coefficient computed in the [local control](port.md#a-stronger-payment-can-fail). Define $`L_0(u)=\ln\cosh(\gamma(1+\sum u_i))-k u_1u_2u_3`$, a quadratic since the only cubic cancels. Take log weight

```math
6\sum_i T_iU_i+\frac{P(T)-P(U)}{10}
+\gamma B(1+\sum_i U_i)-L_0(U).
```

Each selected sign has exactly the other two selected signs as exterior neighbors. After summing $B$ the last two terms contribute $`k U_1U_2U_3`$ up to a constant. At infinite copy strength in place of six, $`U=T`$ and the selected signs have pure parity bias. Every pair is then independent and fair, while each sign conditional on the other two has the full joint deficit. At strength six [boundary.py](boundary.py) already certifies

```math
\sum_{i=1}^3\big(\ln2-H(T_i\mid T_{-i})\big)
-2\big(3\ln2-H(T)\big)\gt.0067 .
```

Each actual block marginal scores below $`-.06`$. Indeed its entropy is at most $`3\ln2`$ plus the binary entropy of the mismatch event $`T_i\ne U_i`$, checked in the same script. Thus the joint score is negative. The example refutes the three-group **entropy payment** alone. The separate [local control](port.md#a-stronger-payment-can-fail) shows that replacing one half by two thirds in the isolated-sign lemma, enough to pay for three groups by elementary conditioning, also fails. These controls do not assert simultaneous sharpness of all estimation steps or a counterexample to the global score inequality.

## Status

[Cost.lean](Cost.lean) checks the five-part cancellation, local charge after the stated entropy inequalities, summation and the curvature tangent. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors report `propext`, `Classical.choice` and `Quot.sound`. The entropy and graph arguments are hand proofs. [port.md](port.md) gives the required interval computation and its replay. Independent verification and priority are open.
