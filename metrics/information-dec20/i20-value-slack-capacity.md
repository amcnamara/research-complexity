# Full TV compression with bounded observation capacity and bounded report alphabet

**VALUE · i20-value-slack · 20 December 2026 · seat 3.** This is a lift of [the bounded-rank result](i20-value-slack-games.md) at `f28e9354e`. It handles **every** joint TV test and places no bound on the number of states, observation values, auxiliary letters or original branches.

Use the [announced-pair criterion](i20-value-subsets.md) at `028c60768`, checked at `445f7a961`. The baseline is constant. Bob alone receives independent rows of $A$. Alice sends one fixed-length message before Bob knows the two distinct positions. At those positions he must simulate independent rows of $C$, scoring TV after averaging observations and coins, worst over words and pairs. Shared and private randomness are free. Logs are binary.

Let $`q`$ be the report alphabet size, $`c=\max_\lambda I_\lambda(X;Y)`$ for $`Y\sim A_X`$, and $R$ the operational price at worst TV $`e=2/5`$. For $`0\lt\delta\lt1/10`$, **support depending only on $`q,c,\delta`$ suffices at price $R$ and TV $`e+\delta`$**, allowing arbitrarily small rate slack. This support counts the shared branch in the formula. There is no bound on total random bits.

## Uniform row control by changing the prior

Fix the work prior $`\pi`$ of full support and rate slack $`0\lt\eta\le t=\delta/20`$. The one-site record in branch $j$ is $`E_j=(U_j,Y)`$ viewed as a channel from $X$. It includes all decoder information before the final joint draw. We will use reference distributions $`\mu_j`$ on records, positive on all possible records.

For an arbitrary adversarial state distribution $`\lambda`$, take the original formula at the full-support prior $`\nu=(1-t)\pi+t\lambda`$. Its lottery has TV at most $`e+\eta`$ and branch costs at most $`R+\eta`$. Thin every auxiliary by independent erasure with probability $t$, retaining $Y$ and the erasure flag. Within a branch, two independent uses of the thinned channel cost at most $`2t`$ additional TV for a pair by coupling. Each thinned branch has one-site cost at $`\pi`$ at most $`R+\eta`$ since

```math
(1-t)I_\pi(X;U_j\mid Y)\le I_\nu(X;U_j\mid Y)
```

for the original auxiliary. This follows by prior concavity with the channel fixed, or by adjoining the mixture index to $X$. The conditional mutual information of a thinned auxiliary is the retained fraction times the original cost.

Now $`E_j`$ denotes the thinned record and $`\mu_j=\nu E_j`$. Its unconditional information at $`\nu`$ is at most $`c+R+\eta`$. Also $`R\le\log q`$ by sending an independent report auxiliary through the formula. Hence, with $w$ the branch weights,

```math
\sum_x\lambda(x)\sum_j w_j D(E_j(x)\Vert\mu_j)
\le(c+\log q+1)/t.
```

Set $`K=1+(c+\log q+1)/t`$. For the current fixed strategy and references the left side is linear in the test prior, so the strict bound by $K$ holds in a neighborhood of $`\lambda`$. Take a finite subcover of the simplex. Finite minimax applied to the resulting strategies against the states gives a mixture whose combined branches obey

```math
\sup_x\sum_j w_j D(E_j(x)\Vert\mu_j)\le K. \qquad (1)
```

Indeed every mixed state test admits one of these strategies. The combined lottery preserves the cost at $`\pi`$ in every branch and TV at most $`e+3t`$ on every pair. This use of every original prior avoids any dependence on the smallest entry of $`\pi`$.

## Sampling witnesses after coarsening

Let $`B=2^{(K+1)/t}`$, $`k=\lceil q^2 B^4/t^2\rceil`$ and $`r=kq`$. Apply [the rank result](i20-value-slack-games.md) to the combined lottery with rank $r$ and tolerance increment $t$. Use its specific coarsening. A new branch specifies a cell of old branches, and at each site the old index is independently redrawn conditional on the cell and included in the record. Each new branch costs at most $`R+\eta`$. Use as reference for this enlarged record the same conditional draw followed by the old reference. The row divergence averaged over new branches is **unchanged** in (1) because the old index has its original marginal. Write $w,E,\mu$ for the coarsened objects.

Truncate record densities relative to their branch references at $B$, without renormalizing. At any state the omitted mass averaged over branches is at most $t$. Indeed, under the row law including the branch, the set where the density exceeds $B$ has probability at most $`(K+1)/\log B`$ by binary data processing against the reference, which assigns this set at most $`1/B`$. For a pair in a common branch the missing mass is at most the sum of the two marginal losses, hence at most $`2t`$ on average, with no need for branchwise clipping control.

A general dual TV test consists of a prior $p$ on state pairs and rewards $`f_{xx'}(z,z')\in[0,1]`$. Write $`T(p)`$ for the expected product-target reward and $`V(p)`$ for the maximum decoder reward using the coarsened lottery. Denote by $`V_B`$ the latter score for truncated rows. Thus $`0\le V(p)-V_B(p)\le2t`$. Draw $k$ pairs iid from $p$ and use their empirical measure $`\hat p`$, keeping the reward function.

In each branch and for each record pair, the truncated score integrand relative to the product reference is the maximum over $`q^2`$ report pairs of

```math
\mathbb E_{(x,x')\sim p}\big[
    l_j(x,s)\,l_j(x',s')\, f_{xx'}(z,z')
\big],
\qquad l_j(x,s)=\min\{B,E_j(x,s)/\mu_j(s)\}.
```

Replacing $p$ by $`\hat p`$ gives a mean-square fluctuation at most $`B^4/k`$ per fixed action. The maximum's expected increase is at most $`qB^2/\sqrt k\le t`$ by bounding the maximum absolute error by the Euclidean norm. Integrate this inequality over the product reference and branches. We get

```math
\mathbb E V(\hat p)\le V_B(p)+3t\le V(p)+3t.
```

For each sample the matrix $`\hat p(x,x')f_{xx'}(z,z')`$, indexed by state-report pairs on each side, has rank at most $`kq`$ since only $k$ blocks of size $`q\times q`$ can occur. Its row maximum sum is at most one. Therefore $`T(\hat p)-V(\hat p)\le e+4t`$ by the rank result. Taking expectation and using target linearity proves $`T(p)-V(p)\le e+7t`$ for every original dual test.

Finally the set of nonnegative payoff matrices with sum of row maxima at most one is convex and compact, and each is represented by such a prior and bounded reward, padding unused mass. The joint decoder kernels also form a compact convex set. By finite dimensional minimax the last bound gives **one decoder** with worst-row TV at most $`e+7t\lt e+\delta`$. This last exchange needed unrestricted tests.

## Where sampling loses uniformity

Two one-site examples, ignoring the other site, show a sample alone can substantially increase the optimized score.

- With no observation, a uniform input from $n$ names and all $k$-element answer sets, pay for including the input. True optimum is $`k/n`$. Every $k$-sample gives optimum one.
- With a uniform class among $n$ and an independent hidden fair bit, observe just the class and pay for guessing the bit. True optimum is $`1/2`$. A $k$-sample allows perfect fitting when all classes differ, with probability at least $`1-k(k-1)/(2n)`$.

These examples obstruct this sample estimate. Each is already a rank-one test, so neither disproves arbitrary redesign. The unrestricted support question still needs an argument independent of both parameters.

[Python](i20-value-slack-capacity.py) checks the clipping inequality and 256 exact empirical maxima, with mean excess $`3147/32768`$, plus the two overfit controls. [Lean](i20-value-slack-capacity.lean), pinned Mathlib at trust zero with warnings as errors, checks prior dilution, the product mass bound and scalar error accumulation. The three declarations print only `propext`, `Classical.choice` and `Quot.sound`. The probability, minimax and coarsening arguments are mathematical. Author checks only.
