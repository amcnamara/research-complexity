# Predicting the label cost from an Ising forest

DEPEND · `cr-reuse` · [Count proof and cost model](reuse.md) at `93dec92479739a1cdf83e144696d49fee1e13f17`. Hand proof. This extends the alternating count test to heterogeneous interactions of arbitrary strength. The forest condition is on a source reference. All proposals retain unrestricted graphs, fields and couplings.

## A linear-time statistic

Let $A$ be the positive zero-field Ising law on any finite forest, proportional to $`\exp(\sum_{ij}J_{ij}s_i s_j)`$ on signs. Use one term per edge. Mark a set $M$ of sites. The statistic $T$ counts negative signs on $M$, which may be all sites. Write $`\chi=(-1)^T`$. Fix $`0\lt\rho\lt1`$. Take as source

```math
 P=\frac{A'(1+\rho\chi)}{1+\rho\mu},\qquad
 \mu=\mathbb E_{A'}\chi,\qquad A'\le C A. \qquad (10)
```

Here $A'$ is a positive quadratic law, usually $A$ itself, and $C$ is fixed. A certified bounded oscillation of the added log score suffices, allowing some cycles or fields. There is no promise of efficient evaluation of $C$ in general. All the count levels again have unit restricted cost and unit imposition cost in closure.

Keep each edge independently with probability $`t_{ij}=\tanh |J_{ij}|`$. Call a resulting connected component odd if it contains an odd number of marks. Let $F$ count the odd components and $`R=\mathbb E F`$. For $`0\lt\epsilon_0\le\epsilon\lt1`$ and $`d=(\rho-2\epsilon)_+`$, one label list with a single random index $L$ achieves the following orders, and every such list satisfies the matching lower bounds in whole-word TV.

```math
 K_\epsilon=\Theta(1+d\sqrt R),\qquad
 \inf H_2(L)=d\log_2\sqrt{1+R}+O(1). \qquad (11)
```

Constants may depend on $`\epsilon_0,\rho,C`$. Fixed address bits are $`\lceil\log_2 K_\epsilon\rceil`$. At fixed $`\epsilon\gt\rho/2`$ and $`R\to\infty`$ one component suffices eventually. At equality the claim here is bounded cost. The improvement over counting levels is that a **different** integer statistic can be chosen to impose the modulation while serving many original counts.

Root each tree arbitrarily. Write $`t_i`$ for the retention probability toward the parent, zero at a root, $`q_i=1-t_i`$ and $`m_i={\bf1}_{i\in M}`$. Let $`p_i`$ be the probability that the component containing $i$ in its descendant subtree is odd. Independent branches give

```math
 1-2p_i=(-1)^{m_i}\prod_{j\text{ child of }i}(1-2t_jp_j),
 \qquad R=\sum_i q_i p_i. \qquad (12)
```

The second identity counts the highest vertex of each odd component. This takes linear arithmetic work given the edge probabilities, without optimizing over mixtures or drawing samples. The value is invariant to rooting, relabeling and changing edge signs. It adds on disjoint union when the parity is of the **combined** marked count. With two separate parity tilts the target would instead involve two tests. No precision bound is claimed.

## The lower bound

Flip a fixed set of spins to make all edges ferromagnetic. Acyclicity permits this, and it affects the parity test by at most a global sign. In these coordinates the random components above can be colored with independent fair signs to generate $A$. Indeed a child copies its parent with probability $`t_i`$ and takes a new fair sign otherwise. Its conditional probabilities are $`(1\pm t_i)/2`$, the zero-field Ising transitions, and the product with fair roots gives the asserted density. This is the tree case of the [Edwards–Sokal representation](https://doi.org/10.1103/PhysRevD.38.2009), also discussed in [Forsström, section 1](https://arxiv.org/pdf/2001.08407#page=2). The independent **marginal** retention probabilities on a forest differ from the conditional bond probabilities given the spins.

In this proof the component coloring is a random substitution into a test. It does not give the decoder a free random partition. Fix the retained edges and the colors of even components. Then $`\chi`$ is parity up to sign on $F$ independent fair bits. Any threshold of a ratio of quadratic laws stays a quadratic threshold after identifying or flipping spins. Hence the [threshold estimate (5)](reuse.md) gives discrepancy at most $`\mathbb E b_F`$ against $A$. Identifications preserve the degree after multilinear reduction.

The expectation $R$ suffices here because

```math
 \mathrm{Var}(F)\le4\sum_i q_i t_i p_i\le4R. \qquad (13)
```

Use the [Efron–Stein inequality](https://doi.org/10.1214/aos/1176349952) for independent edge indicators, charging each expected conditional variance given the others. Equivalently, expand in the product basis of constants and centered normalized edge indicators, omitting deterministic coordinates. Each nonconstant squared coefficient is charged once per coordinate it uses. Switching the parent edge of $i$ changes $F$ by two only if both components it would join are odd. In particular the child component must be odd, an event of probability $`p_i`$ before that switch. This proves (13). Chebyshev at $`R/2`$ and the central binomial bound yield $`\mathbb E b_F=O((1+R)^{-1/2})`$.

For $`A'=A`$, $`|\mu|\le\Pr(F=0)`$. More generally apply [clipping (3)](reuse.md) with target and sole proposal both $A'$, cap $C$ relative to $A$. Thus $`|\mu|=O_C((1+R)^{-1/2})`$. Now $`P\le C(1+\rho)A/(1-\rho)`$ and $`\mathbb E_P\chi=(\mu+\rho)/(1+\rho\mu)`$. Apply (3)–(4) to get the lower bounds (11). An additive $`O((1+R)^{-1/2})`$ loss in the contrast only costs $`O(1)`$ labels in the lower estimate and $`O(1)`$ entropy. Use trivial bounds when $R$ is bounded.

## One low-variance integer statistic

After the fixed spin flips let $y$ be the transformed signs. For each integer vector $a$ with $`a_i\equiv m_i\pmod2`$, set $`Y=\sum_i a_i y_i`$. Then $`(\sum_i a_i-Y)/2`$ determines the original marked parity modulo two up to a known constant flip. We claim

```math
 R\ \le\ \min_a \mathbb E_A Y^2\ \le\ W\ \le\ 3R. \qquad (14)
```

For $W$, select some edges and some singleton vertices. Require the number of selected incidences at vertex $i$, counting its singleton if selected, to have parity $`m_i`$. Charge $`2q_i`$ for selecting the parent edge of $i$ and one for a singleton. Minimize the total. This is a minimum weight parity join with an extra vertex for singleton edges. It can be computed by a tree recursion with two choices at each vertex for whether its parent edge is selected. Combine children one at a time, tracking the parity of the number of selected child edges. Charge the unique required singleton and the parent edge if used. A root has no parent edge.

For the first inequality, condition on the random partition. The second moment of $Y$ on fair component colors is the sum over components of squared coefficient sums. Each odd component contributes at least one. For the middle inequality give each selected singleton the form $`y_i`$ and each selected edge the form $`y_i-y_{\mathrm{parent}(i)}`$. Add the forms with independent fair signs. Every realization has the right coefficient parities. Averaging over signs removes all cross terms. The individual mean squares under $A$ are exactly the stated charges. Fix signs with cost at most this average. They may also be chosen successively to make the inner product with the previous partial sum nonpositive in $`L^2(A)`$. The pair correlations are products of the $t$ values along paths, zero across different trees.

For the last inequality sample **one** edge partition for the construction argument. At vertex $i$, if the component below $i$ containing $i$ is odd, select the parent edge when retained and the singleton otherwise. If even, select neither outgoing item. The selected child edges record precisely the odd retained branches, so the parity of all selected incidences is $`m_i`$. Independence of the parent edge and descendant event gives expected cost

```math
 \sum_i p_i\big(q_i+2t_iq_i\big)\le3R.
```

This proves (14). Freeze the resulting vector before use. The construction does not select a new vector at different levels or for different draws. For a direct failed transfer, a free sign per connected component would be incorrect in the presence of an arbitrary external field. Even with independent signs, components with an even number of marks contribute nothing to the parity test.

## From the statistic to one list

Fix $Y$ as in (14). Under $A'$ its second moment is at most $`3CR`$. Each conditional law on $`Y=j`$ is obtained in closure by subtracting $`M_0(Y-j)^2`$ from the log score of $A'$ with $`M_0\to\infty`$. On the level the parity factor is constant. Since $`P/A'`$ is bounded, truncating $Y$ by its second moment and keeping one component per retained integer already suffices for $`O(1+\sqrt R)`$ labels at fixed positive error. This suffices whenever $R$ stays bounded.

For large $R$, put $`E=\{\chi=1\}`$, $`e=A'(E)=(1+\mu)/2`$, and $`\lambda_*=2\rho e/(1+\rho\mu)`$. Thus

```math
 P=(1-\lambda_*)A'+\lambda_* A'(\cdot\mid E),\qquad
 \delta_*=\mathrm{TV}(P,A')=(1-e)\lambda_*=\rho/2+O(R^{-1/2}).
```

Take $`\epsilon'=\epsilon-1/\sqrt R\ge\epsilon_0/2`$ and $`\lambda=(\delta_*-\epsilon')_+/(1-e)=d+O(R^{-1/2})`$. Use $A'$ alone if $`\lambda`$ vanishes. Otherwise choose a set $S$ of integers having the desired parity test and put

```math
 w=A'(Y\in S\mid E)\ge\frac{\lambda}{\lambda+\epsilon'},\qquad
 Q=(1-\lambda)A'+\lambda A'(\cdot\mid Y\in S).
```

The required fraction is bounded away from one and is $`O_{\epsilon_0}(\lambda)`$. Since $e$ stays bounded below, the conditional second moment on $E$ is $`O(R)`$. As in the [count list](reuse.md#the-list-and-its-error), take the heaviest levels from a window of $`O(\sqrt R)`$ integers to get $`|S|=O(1+\lambda\sqrt R)`$. On $E$, the inequality on $w$ is exactly what ensures $`Q\le P`$, since $`\lambda+\epsilon'=e\lambda+(1-e)\lambda_*`$. Off $E$ the excess is $`(1-e)(\lambda_*-\lambda)=\epsilon'`$ in total. Finite penalties can use the remaining slack. The list entropy is at most $`1+\lambda\log_2|S|`$, proving (11).

## Controls and limits

* At zero couplings $R$ is the number of marked bits. For a disjoint matching with every site marked, $`R=2\sum_{\text{edges }i}q_i`$. The bound can thus vary continuously in order even when every vertex interacts. With nearly aligned pairs the **total count** can still range across order $`\sqrt n`$ typical values. Pair differences are often cheaper because the statistic only has to impose parity.
* On a multiple of six sites compare disjoint pairs of edge strength $`2J`$ with disjoint three-vertex paths of edge strength $J$. Mark every vertex. As $`J=\log n`$ grows, both laws overwhelmingly consist of constant blocks. The pairs give $`R=o(1)`$ and the paths give $`R\ge n/3`$ because every original odd tree has at least one odd component. Thus small isolated-site probabilities cannot replace the odd-component statistic in general.
* Independence of the retained edges enters both (13) and the selection in (14). On a ferromagnetic triangle with edge correlations from common coupling $J$, write $`t=\tanh J\in(0,1)`$. Independent retention with probability $t$ predicts correlation $`t+(1-t)t^2`$ between neighboring spins by connection. Expanding the three Gibbs factors as $`1+t y_i y_j`$ gives $`(t+t^2)/(1+t^3)`$ instead. For instance $`t=1/2`$ gives $`5/8`$ versus $`2/3`$. Thus (12) cannot just be applied to a loopy graph. A bound via a dominated forest is still available when (10) holds.

The source statistic here is cheap to compute even if the proposal graph may be dense. The upper proof is an existence result with free weights. It gives no general procedure for normalizing or learning an arbitrary dense $A'$. The comparison leaves nonalternating count potentials and general graph backgrounds open.
