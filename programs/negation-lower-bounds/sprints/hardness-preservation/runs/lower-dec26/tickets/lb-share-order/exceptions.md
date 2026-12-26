# Counting exceptional edges by their pinned influences

The [exclusion](exclusion.md) can be strengthened by changing which variables are conditioned on. Keep all its notation and assumptions for an arbitrary increasing pin match, with $d$ the minimum seed failure weight, $`t=jd`$, $`L=t\ln w`$ and $`x=\sqrt{s_0 L}`$.

**Fixed exceptions.** If the function is invariant under all permutations of the graph positions outside a fixed set of $b$ positions then
```math
b=\Omega\left(\frac{Q L}{x\ln w}\right)
=\Omega\left(w^{3/2}\sqrt d\right)
=\Omega\left(w^{3/2}m^{1/4}\right). \qquad (29)
```
Here $`j=\Theta(\ln w)`$, $`s_0=\Theta(w)`$ and the last bound follows from disjoint translates of a seed witness of length $`\Theta(\sqrt m)`$. In particular this strengthens (18). The size of the exceptional set refers to **positions**, without limits on how often they can be used or how they may interact.

## Proof

It suffices to treat $`b\le Q/\ln w`$, since the displayed scale is $`o(Q/\ln w)`$. Fix any set $B$ of those $b$ positions. Write $`S_*`$ for the number of missing edges on the other $`N=Q-b`$ positions, $`\mu_*=Nq`$ and $`A^*_s=\Pr(F\mid S_*=s)`$. Write $`G_Z`$ for the sum of pivotal probabilities on all graph positions. For a bit with zero indicator $X$,
```math
\mathbb E_F X-q=q(1-q)\Pr(\text{bit pivotal})/R
```
by conditioning on $X$. Hence by the individual graph pins, (14) and (20),
```math
\begin{aligned}
\mathbb E_F S_*-\mu_*&=(N/Q)(\mathbb E_F S-\mu)\le U+o(x),\\[0pt]
q G_B/R&=(b/Q)\,q G_Z/R=(b/Q)(\mathbb E_F S-\mu)/(1-q)=O(bx/Q).
\end{aligned}
```
Here $`U=\sigma\sqrt{2(g-2\eta L)}`$ as in [the count estimate](exclusion.md#4-fixing-only-the-graph-count). The full mean shift is nonnegative by monotonicity.

Repeat that count estimate for $`S_*`$. For clarity the following are all the inputs to this repetition.

* $`A_s^*`$ is nondecreasing, also when averaging over the exceptions. The upper bounds (25) and (26) hold with $`S_*,A_s^*`$, using the same total $R$ and raising **every** bias to $`32/w`$ for the second bound. The new mean of $`S_*`$ is still asymptotic to $`16w`$. The tail beyond $`10w`$ under $F$ is bounded by the previous tail since $`S_*\le S`$.
* The positive part of $`S_*-\mu_*`$ under $F$ has expectation at most $`U+o(x)`$ by the mean estimate and the same negative-part bound $`\sqrt{\mu_*}`$. Thus $`S_*\le\mu_*+V`$ has probability at least $`\eta/2`$ under $F$ with $`V=\sigma\sqrt{2(g-\eta L)}`$ unchanged.
* For the binomial $`\mathrm{Bin}(N,q)`$ at $`\lceil\mu_*+V\rceil`$, (17) still gives the log point probability $`-g+\eta L+o(L)`$ because $`\mu_*/\sigma^2\to1`$, uniformly in these $b$. The expansion uses only the new mean and the same bias.

Consequently
```math
\mathbb E_F\ln(1/A^*_{S_*})\ge L+(\eta^2/2)L-o(L).
```
Now impose the proposed symmetry on those $N$ positions. At any fixed labeled assignment there, the rejection probability on the **tree and all exceptions together** equals $`A^*_{S_*}`$. Apply (23) to those remaining inputs and average as in (24). We obtain
```math
\mathbb E_F\ln(1/A^*_{S_*})\le q\ln(1/q)(G_T+G_B)/R
\le L+o(L)+O(bx\ln w/Q).
```
Comparison proves (29).

## If the exceptional positions may depend on the tree

There is a different statement with no fixed set assumption. Draw an input conditional on $F$. With probability $`\Omega(1)`$ it has the following property. Even **given the full tree word and the missing count**, every certificate of rejection by fixing further graph positions needs $`\Omega(jd)`$ positions. Thus a version allowed to choose exceptional positions using the tree and the graph count, or to query them adaptively, still has this worst-case requirement on a positive fraction of rejections. This statement counts fixed inputs or queries. It does not assert that an arbitrary gate pays that price.

To see this, write $`W=\ln(A(Z)/A_S)`$ under $F$. By (28) its mean is at least $`c_0 L`$ for fixed $`0\lt c_0\lt1`$. The event $`A_S\lt e^{-2L}`$ has conditional probability at most $`e^{-2L}/R=\exp(-\Omega(L))`$ by averaging the rejection probabilities on these graph layers. For every positive $`A_s`$, at least one tree word and one graph contribute, so $`A_s\ge q^r/2^Q`$ at our small bias. Hence $`W\le O(Q\ln w)`$ and the exceptional event contributes at most $`o(1)`$ to the upper bound for its mean. Elsewhere $`W\le2L`$. It follows that $`W\ge c_0 L/2`$ with probability $`\Omega(1)`$.

For each tree word $y$ let $`u(y,s)`$ be its fraction of rejections at graph count $s$. Its average over the original tree law is $`A_s`$. Fix a graph $z$ with $`s=|z|`$ and $`W\ge c_0 L/2`$. Conditional on this graph and on $F$, the probability of $`u(Y,s)\ge e^{-c_0 L/4}`$ is at most
```math
e^{c_0 L/4} A_s/A(z)\le e^{-c_0 L/4}
```
by Markov's inequality before conditioning on $F$. Thus with conditional probability $`\Omega(1)`$ over the joint words, $`0\lt u(Y,S)\lt e^{-c_0 L/4}`$. Fixing any $k$ graph bits consistently at that count retains at least a $`Q^{-k}`$ fraction of the layer, by exposing their values one at a time without replacement. A certificate must have $`Q^{-k}\le u(Y,S)`$, giving the stated lower bound.
