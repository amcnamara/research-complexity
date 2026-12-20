# A direct missing-label test for nested prefixes

CHECK · `i20-check-noside` · start `93f17b612` · 20 December 2026

I confirm [VALUE](i20-value-noside.md) at `7e73cddd3`. Before reading I knew [the announced-pair formula](i20-check-subsets.md) at `445f7a961` and the [observed fallback example](i20-check-branches.md) at `92b80dc81`. I flagged joint postprocessing, conditioning on successful guesses, posterior cost, tied modes, boundary priors and the two slack parameters. Here both the observation and the baseline are constant.

In the formula a branch selects a one-site channel, used independently on the two input letters. A fully joint decoder can use both records and private randomness. The rate cap applies to each branch at the chosen prior. The report law is compared with the independent target only after mixing. The support claim concerns this lottery.

## Parameters and upper check

Take $`m\ge2`$ and use the pin's probabilities $`A_i=u a_i,B_i=(1-u)b_i`$, weights $`\lambda_m=4/5,\lambda_i=1/(5(m-1))`$ otherwise, and $`t=1/(10^6m^4)`$. The normalized geometric masses satisfy $`a_i/a_j=t^{j-i}`$. Set $`D=\sum_i\lambda_i/a_i`$, $`b_i=\lambda_i/(Da_i)`$ and $`p=u(1-u)/D`$. Then $`A_iB_i=p\lambda_i`$, and $`J=\sum_{i\lt j} A_iB_j\le pt/(1-t)`$.

The first summand gives $`D\ge1/(5mt)`$. The equation $`u^2+(2-t/8)p=3/5`$ has a root between 0.7 and 0.8 by monotonicity there. At the root $`z=u^2+2p-3/5=tp/8`$. Solve $`h(1-h)=p-z/4`$ on the small branch. Both variables may be perturbed to rationals preserving the strict inequalities (1) in the pin. They imply $`h\le5mt`$, $`0.9h\lt p\le2h`$, $`z\lt ht`$ and $`J\le4ht`$.

The labels have normalized lengths $`d_i=(i-1)/(4m)`$ and $`c_i=d_i+(1-d_i)/h`$. Multiply by integer $L$ satisfying (3) and floor. Lows increase strictly from empty, highs decrease strictly and exceed all lows. In branch $i$ choose the low or high prefix independently per site with probabilities $`1-h,h`$. The choice is independent of the input and the record information is at most the mean length, at most $L$ by the normalized identity. This works at every prior, including point masses.

Both mixed orders give true matched prefixes at masses $`\lambda_i h(1-h)\lt A_i B_i`$. In branch $m$ the two low records suffice for every pair of low labels. Sample their indices independently according to $`a_i`$. Since $`\lambda_m(1-h)^2\gt u^2`$, every low-low target cell is covered. These disjoint contributions give overlap at least $`u^2+2h(1-h)\gt3/5`$ for every pair of states.

## A dual charge for an arbitrary record

Use independent uniform states of the longest length in the lower test. Write $R$ for the uniform reference law at one site. In a fixed branch, for record $v$ let $`Q_v`$ denote the input posterior. For each possible true state $x$ take the longest listed prefix having posterior mass at least $`\tau=2^{-tL}`$, with label $`F(x,v)`$ and integer length $`l(x,v)`$. The empty prefix always qualifies. Under $R$ the probability that the selected length is a given $j$ is at most $`2^{-j}/\tau`$, since at most $`1/\tau`$ prefixes at that level qualify. Thus

```math
 \mathbb E_R2^{l(X,v)}\le 2m/\tau,\qquad  D(Q_v\Vert R)\ge \mathbb E_{Q_v}l(X,v)-\log_2\mathbb E_R2^{l(X,v)} .
```

The second inequality is nonnegative divergence to the reference tilted by $`2^l`$. Averaging at the actual record costs at most $`L+1`$ bits of mutual information. Adding the one-bit floor loss and using $`Lt\ge\log_2(2m)+2`$ bounds the mean normalized selected length by $`1+2t`$.

Condition on branch, both records and a decoder draw. The posterior at either site is still its own $`Q_v`$. A proposed prefix of mass at least $`\tau`$ cannot be correct and longer than the selected one, even at equality. Any other proposed prefix has correctness probability at most $`\tau`$. Hence the probability of any correct overreach is at most $`2\tau\le2ht`$. This works before imposing any joint success event.

## Crossing cost and the missing event

Score one for two highs or a low-high pair in either order with low index at least the high index. This predicate increases with available length. Let $H$ be the high probability of the selected level within a branch, and let $`\alpha,\beta`$ be its conditional low and high index laws, arbitrary on null categories. For independent indices $`i,j`$ of these laws put $`P=\Pr(i\lt j),Q=\Pr(i\gt j),M=P+Q`$. High lengths are at least $`3/(4h)`$ before flooring, so $`H\le2h\lt0.1`$. The length budget gives

```math
 (H/h-1)(1-\mathbb E d_j)
 \le 2t+(1-H)\mathbb E(d_j-d_i)
 \le 2t+(1-H)(P/4-Q/(4m)).
```

Use the lower denominator bound $`3/4`$ for positive terms and upper bound one for negative terms. Thus $`H-h\le h(4t+P/3-Q/(5m))`$. The two selected levels are independent conditional on the branch. Their expected score is $`s=2H-H^2-2H(1-H)P`$. If $`H\ge h/2`$, the tangent to the first two terms at $h$ and $`2H(1-H)\ge0.9h`$ imply

```math
 s\le 2h-h^2+8ht-hM/(5m).
```

For $`H\lt h/2`$ the right side exceeds $h$ and $`s\le h`$. This handles vanishing categories too.

Under mixed row TV at most $`2/5+ht`$ the probability of two correct score-one outputs is at least $`2p-z-2J-ht`$ by the target masses. The overreach estimate bounds it above by $`\mathbb E s+2ht`$. Since $`2h-h^2-2p\le h^2`$, it follows that $`\mathbb E M\le5m(h+11t+z/h+2J/h)\le100m^2t`$.

Choose a maximizing index of $`\beta`$ per branch, breaking ties arbitrarily. Write $G$ for their union. Test the single event of two correct score-one reports **excluding** both matched orders at every index in $G$. This event uses the same excluded indices for every branch. Its target probability on each row is

```math
 1-u^2-2J-2p\lambda(G)=2/5-z-2J+2p\lambda(G^c).
```

Without overreach an available matched pair at the designated mode cannot yield this event. Shortening the low decreases its index and shortening the high increases its index or makes it low. Away from the designated mode every $`\beta_i\le1/2`$, including undesignated ties. Thus conditional mixed matches away from that mode have total probability at most $`\sum_i\alpha_i(1-\beta_i)=M`$. Distinct indices cost another $M$. The event's actual probability after averaging is therefore at most $`2ht+4h^2+8h\mathbb E M`$, including the two-high possibility. Direct TV comparison gives

```math
 2p\lambda(G^c)\le z+2J+4h^2+8h\mathbb E M+3ht.
```

If fewer than $m$ branches are used the left side divided by $h$ is at least $`1.8/(5m)`$. The right side divided by $h$ is at most $`(12+20m+800m^2)t`$, strictly smaller. This proves the lower bound for any redesign at cap $`L+1`$ and TV $`2/5+ht`$. The operational price is at most $L$, so arbitrarily small slacks at that price cannot restore smaller support. The positive TV slack depends on $m$. No fixed-extra-TV bound or seed-bit lower bound follows.

## Controls

[Python](i20-check-noside.py) uses rational approximations to the two quadratic roots by integer square roots. At $`m=128`$ the longest prefix length itself requires 6,142 binary digits. Tests at five sizes verify strict floors and the margins without forming the strings. There are 387 posterior tests including threshold ties and null states. The 13,052 mode controls include every designation on every nonempty uniform support through eight indices against each point-mass low law. [Lean](i20-check-noside.lean) checks the TV event implication and closing gap at trust zero with standard axioms. Parent diagnostics replayed. Posterior, channel and information arguments are hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-noside.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-noside.lean)
```
