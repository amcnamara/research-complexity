# Choosing a producer after the input

Use [the same laws, gates and omissions](scores.md#information-on-hits). A fixed mixture over the producer pairs inherits the individual bounds by linearity. A mixture depending on the input requires specifying what implements that dependence. Here are two different ways to pay. They use only the [previous two-test tail estimate](../l3-weak-cuts/margin.md#what-is-measured).

## Even leaking indices if the chooser is implemented

Suppose exactly one index $`J`$ is chosen on every promised input from a menu of size $`n=2^{o(P)}`$. Let $`H_i=[J=i]`$ with arbitrary signed implementations. The chooser may use different balanced cuts for the different $`H_i`$, even independently of the two placements of $`A_i,B_i`$ in each pair. A joint computation may share gates. For each index choose prediction codes for the ordinary incoming records at these **three** cuts, given each receiver's own raw data. Use the true conditional laws under $`\mu`$ given $`J=i`$. These are valid fixed predictions for each $`i`$, even when that event is rare. Use arbitrary normalized predictions at zero mass. Write $`h_i,a_i,b_i`$ for their respective lengths on a sample, summing the two directions within each cut. Set

```math
 D_J=A_J-B_J,\qquad S=2h_J+a_J+b_J.
```

In particular $`\mathbb E_\mu S`$ sums receiver entropies under their respective selected laws with the actual selection frequencies and weight two for the chooser. All raw, return and signaling values are included. Then

```math
  \mathbb E_\mu D_J-\mathbb E_\nu D_J
  \le 2\Pr_\mu[S\gt\beta P/2]+2^{-\Omega(P)},\qquad
  \mathbb E_\mu D_J-\mathbb E_\nu D_J
  \le \frac{2\,\mathbb E_\mu S}{\beta P}+2^{-\Omega(P)} .             \qquad (12)
```

In the second inequality no cap on the lengths on individual executions is assumed. Both inequalities also bound the relative score since negative hits are nonnegative.

For the proof use the identity on both signs

```math
         D_J=\sum_i H_i A_i+\sum_i H_i(1-B_i)-1 .
```

The constant cancels. The complementary answer is a condition on the value of the second producer, without a new gate in the analysis. Apply the earlier two-cut tail to each term separately with $`t=\beta P/2`$ and $`\theta=2^{-\beta P/8}`$. Converting each estimate to an additive one costs exponentially little even summed over the menu. An expensive first event has $`J=i`$ and $`h_i+a_i\gt t`$, an expensive second has $`J=i`$ and $`h_i+b_i\gt t`$. There are at most two expensive events on any word and each implies $`S\gt t`$. Their number is also at most $`S/t`$, giving (12). Requiring simultaneous coincidence of **three** independently placed answers could have lost the common exposure.

This proof works for selecting a fixed number $`q`$ of indices without replacement using their membership bits and replacing the final one by $`q`$. Then use selected **sums** of the indicated costs and count the expensive terms with multiplicity. It also works after averaging over external randomness independent of the sample, conditioning the experiment on the random tape first. For any actual deterministic decision all chooser gates count, even if prediction lengths are small. This is a lower test of an implementation. It does not give a free chooser to the two-table decoder.

## Arbitrary side information for zero leakage

Suppose instead that every available pair is sound on $`Y`$, meaning $`D_i=0`$ there. Allow an arbitrary finite menu of any size, including the cut choices in the index if necessary. Each index must specify fixed implementations and balanced cuts with the earlier allowance. Under $`\mu`$ on raw input $`Z_0`$ let a possibly randomized input-dependent choice $`J`$ always choose a hit. There is no implementation premise for the choice. For the two selected producer records write $`S_J`$ for the sum of local predictive lengths with the true laws given the selected index. Then

```math
                 I(Z_0;J)+\tfrac12\mathbb E S_J\ge cP                \qquad (13)
```

for a fixed $`c\gt0`$. Mutual information is measured in bits. It charges only information about the actual raw input in the chosen index. It can be smaller than the entropy of the index.

Indeed let $`Q`$ denote the actual law of $`(Z_0,J)`$ and $`Q_0`$ the product of its marginals. Using the same fixed predictions define $`f=1_{\{D_J=1\}}2^{-S_J/2}`$. Under $`Q_0`$, at each index the probability of a hit with $`S_J\le\beta P/2`$ is exponentially small by the earlier estimate at $`\theta=1/2`$ and soundness. Otherwise $`f\le2^{-\beta P/4}`$. Average over the independent draw to get $`\mathbb E_{Q_0} f\le 2^{-cP}`$. On the support of $`Q`$ we have $`f=2^{-S_J/2}\gt0`$. Jensen applied to the log of $`fQ_0/Q`$ gives

```math
 -\tfrac12\mathbb E_Q S_J-I(Z_0;J)
       \le\log_2\mathbb E_{Q_0} f.
```

This proves (13), even for arbitrarily correlated menus. If the choice only sometimes hits, conditioning the choice on a hit changes the input marginal. A valid alternative keeping both original marginals uses the event of a hit of length at most $`\beta P/2`$. Its actual probability $`\alpha`$ satisfies $`I(Z_0;J)\ge cP\alpha-1`$ by grouping the log-sum inequality into this event and its complement, since the independent probability is at most $`2^{-cP}`$. Together with Markov this bounds the hit probability by $`O((1+I(Z_0;J)+\mathbb E S_J)/P)`$.

## Why sign-dependent selection needs a price

Take the first fair auxiliary bit. Let the two available events be its two separate raw rails, each paired with zero. They have local implementations and leak equally on both signs. Select the high rail on positives and the low rail on negatives. The selected score is one, the index marginal is uniform on either sign, and on each sign the selector carries only one bit of mutual information. It has used the sign itself. For a physical implementation, compute the [global signed feasibility bit](../l3-projected-budget/budget.md#physical-circuit-cost) in $`O(P^3)`$ gates as in [the rare construction](rare.md#positive-simulation-at-one-weight) and use constantly many further gates to choose the index. Missing or doubled auxiliary settings can use any fixed tie convention. Only the behavior on the laws is claimed here. Equation (12) forces linear incoming information at the selected chooser cuts in this example since the two raw producers have zero cost at their own cuts. Thus bounded index entropy or equal index marginals cannot justify treating a leaking adaptive choice as a fixed mixture.
