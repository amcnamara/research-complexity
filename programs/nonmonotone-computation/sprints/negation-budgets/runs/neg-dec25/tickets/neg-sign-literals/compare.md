# Two tests on the supplied law give different answers

The [SYNTH comparison](../neg-synth-advantage/middle.md) at `36e454eadc45980861efc7439745d05f1ac1a491` uses the actual mean guard $U$ and the score $`Q=U+P`$ where $P$ is acceptance probability. A positive draw has guard zero. Its (8) tests the gap from no words of weight at most $j$ to yes words of weight at least $j$, for $`3n/8\le j\le5n/8`$. Here are both directions of separation between this comparison and cheap preservation of **the supplied acceptance profile**. Both targets are increasing and essential in every input. This is a distinction between particular witnesses. The universal tests in that calculation allow a change of law.

## Exact profile recovery when both gaps vanish

Make two changes in [the address example (5)](votes.md#a-sharp-example-with-different-guards). Use $`H=[|w|\ge\lceil3m/4\rceil]`$ on all $m$ data bits. Replace $D$ throughout the target and branches by $`D'=D\lor[\text{all data and all extra bits are one}]`$. Leave $`G_i=H\lor y_i`$ and keep all voting weights. Each nonselector bit now matters when all other nonselector bits are one and all selectors are zero. With the extra event disabled, turning on the missing member of a double in the presence of another empty pair shows essentiality of each selector for $`\ell\ge2`$.

Whenever $`D'=0`$ the addresses are still mutually exclusive. Whenever $`D'=1`$ all switches output one. Thus the same cuts work. The small falling edges in the $`y_i`$ directions at zero data and exactly address $i$ are unchanged. The exact minimum mean complement count stays $`k/(2k+3)`$, and the worst signed advantage stays $`1/(2k+3)`$.

Take the no word $z$ with only the $k$ extra bits on. Take a yes word $x$ with one exact address, all extra bits off and $`\lceil3m/4\rceil-1`$ data ones. Since $`k=o(m)`$, these two words straddle **every** tested $j$ for large $m$. Writing $`N=2k+3`$ for the vote count gives

```math
U(z)=k/N,\quad P(z)=k/N,\qquad U(x)=0,\quad P(x)=(k+3)/N.
```

All guards fire at $z$ on the switches, even though their branches agree there. At $x$ precisely the addressed switch accepts and no guard fires. Thus $`Q(z)\gt Q(x)`$ for $`k\gt3`$, and the adverse guard difference exceeds the signed advantage. Both sums in SYNTH (8) vanish on this law. Restricting attention to the live disagreements makes a difference.

## A strong comparison can coexist with linear profile cost

For any literal-only law with acceptance probability $P'$ and arbitrary gate sizes,

```math
\mathbb E |T|\ \ge\sum_i\max_{x:\,x_i=0} \left(P'(x)-P'(x+e_i)\right)_+ .
\qquad (20)
```

Here $T$ is the set of complemented positions actually used and $`x+e_i`$ turns on bit $i$. Each summand is bounded by the probability of including that position, since all other draws are increasing in it. Approximating $P$ to additive error $e$ on every word therefore still costs the sum of the corresponding positive drops of $P$ reduced individually by $`2e`$ and clipped at zero.

Take even $`n\ge8`$, $`G=[|x|\ge n/2]`$ and

```math
F(x)=(x_1\land x_2)\lor\bigwedge_{i=3}^n x_i .
```

Use the draw $`\neg G`$ with probability $`p=(1-\delta)/2`$ and positive $F$ otherwise, with $`\delta=c\log_2(n)/n`$. The worst signed advantage is exactly $`\delta`$. The mean guard $`pG`$ increases with weight, so every comparison has zero adverse guard difference and score gap at least $`\delta`$. Both sums in (8) are at least a fixed positive multiple of $`\log n`$.

For every position choose a word of weight $`n/2-1`$ missing that bit and keeping at least one of the first two bits zero even after insertion. Such words exist, and both endpoints are false because at most $`n/2\lt n-2`$ bits are on. The profile falls by $p$ at each chosen edge. Hence (20) forces mean cost at least $`n(p-2e)_+`$. It is linear even for any fixed $`e\lt1/4`$. Equality at zero error follows by dual counting on all complemented inputs in the first draw. For the target margin alone, just use the positive $F$.

Thus arbitrary rewiring of an aggregate law **subject to profile preservation** faces an unconditional obstruction stronger than any fixed-template failure. The profile constraint is additional. This argument gives no obstruction once only the target success requirement is imposed.
