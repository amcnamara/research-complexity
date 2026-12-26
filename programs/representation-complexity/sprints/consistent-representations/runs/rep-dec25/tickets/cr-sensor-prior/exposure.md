# What shortening a frame buys

SYNTH · cr-sensor-prior · candidate for partition

Take [Gnanasambandam and Chan (1), (2), (5)](https://arxiv.org/pdf/2011.03614v2#page=3) with stationary flux as in [(20)](https://arxiv.org/pdf/2011.03614v2#page=9), unit calibrated conversion, no dark current, no read noise and independent shots. Use the [same interval and loss](range.md) on flux per **unit time** $`u\in[0,A]`$, absolute tolerance $`1/A`$ and success at least $`2/3`$ uniformly. Each integration of duration $`0\lt t\le1`$ yields just $`1\{\mathrm{Pois}(tu)\ge b\}`$ for one predetermined positive integer $b$. The upper bound uses a single prescribed integration duration. For the converse even duration choices based on earlier bits and randomized stopping are allowed. These comparisons do not use extra light.

## Two simultaneous prices

Write $N$ for the number of reads and $T$ for the sum of the integration durations. For any read surcharge $`\rho\ge0`$, possibly depending on $A$,

```math
 \inf_{b,\ \mathrm{policy}}\sup_u\mathbb E_u[T+\rho N]
 \asymp A^3+\rho A^4 . \qquad (4)
```

Minimax expected reads alone have order $`A^4`$, and minimax expected incident photons during integrations also have order $`A^4`$. All these upper bounds hold together.

* Use $`b=1`$, $`t=1/A`$, $`N=\lceil C A^4\rceil`$. The zero frequency estimates $`e^{-u/A}\in[e^{-1},1]`$ with variance at most $`1/(4N)`$. Clip to that interval, take negative log and multiply by $A$. The map is $`eA`$-Lipschitz, so Chebyshev suffices. There is no pilot or gain estimation. This is exactly a finite equal split under [Chan, Section IV and (9)–(14)](https://arxiv.org/pdf/2208.10350v1#page=7), with total exposure parameter $`\theta=uN/A`$ and per-frame mean $`\theta/N`$. The required total integration time grows with $A$. A fixed total time of one cannot implement it just by increasing frame rate.
* Test $`u=A`$ against $`v=A-3/A`$. In the direction from $u$ to $v$ the relative entropy of one bit given the past is at most that of a full count,
  $`t(u\log(u/v)-u+v)\le t(u-v)^2/v=O(t/A^3)`$.
  Apply the chain rule through a finite cap with an absorbing stopped symbol, including the independent seed. The expected sum is at most $`C\mathbb E_A T/A^3`$. Let the cap grow. Timeout probabilities vanish for almost surely finite policies under each input, so the capped outputs separate in total variation by at least $`1/3-o(1)`$. Pinsker gives $`\mathbb E_A T=\Omega(A^3)`$ even with count access. By conditioning before each shot and summing nonnegative terms the expected incident count is $`u\mathbb E_u T`$.
* For $`b\ge4`$ test zero against $`3/A`$. Before the first differing bit the two schedules coincide under shared coins. At each exposure the chance of a difference is at most $`(3/A)^4/4!`$ by the fourth factorial moment and $`t\le1`$. Summing over reads reached at zero gives $`\mathbb E_0 N=\Omega(A^4)`$.
* For $`b\le3`$ return to $`u=A,v=A-3/A`$. Put $`z=tv`$. If $`z\le1`$ the count bound above is $`O(A^{-4})`$ per read. For $`z\ge1`$ write $f,q,w$ as in [the stationary proof](range.md). We have $`f(z)\gtrsim1`$, $`q(z)\ge w(z)`$, and $`w(y)\le4w(z)`$ on $`[z,tu]`$ by the explicit mass formula. The relative entropy of the bits is at most their chi-squared divergence, hence at most
  $`(f(tu)-f(z))^2/(f(z)q(z))\lesssim (t/A)^2 w(z)\lesssim A^{-4}`$
  since $`\sup_{z\ge1,b\le3}z^2w(z)\lt\infty`$. The capped chain argument gives $`\mathbb E_A N=\Omega(A^4)`$.

The maximum of the separate lower bounds is at least half their sum. A duty cycle charging one full time unit per frame costs order $`A^4`$. Equation (4) separates active integration from that clock. If one could change the threshold as well, the two read lower bounds for different choices of $b$ would no longer combine this way.

## When a minimum integration time matters

Suppose $`\tau=\tau(A)\in[0,1]`$ is a duration floor. Write $`R_\tau`$ for minimax worst expected reads with this constraint, still optimizing over one threshold. Then $`R_\tau`$ is polynomially bounded **if and only if** $`A\tau=O(\log A)`$. More precisely, on any subsequence with $`s=A\tau`$ and $`s/\log A\to\infty`$,

```math
                    \log R_\tau=(1+o(1))s . \qquad (5)
```

For the upper bound take $`t=\max(\tau,1/A)`$ throughout with $`b=1`$. Use $`\lceil C(A/t)^2 e^{At}\rceil`$ reads. By the variance bound $`p/N`$ on empirical zero probability at $`p=e^{-tu}`$, relative error at most $`t/(2A)`$ holds with the required probability. Clip to $`[e^{-At},1]`$ before inverting. For the lower bound on the indicated subsequence split at $`b=s/\sqrt{\log s}`$.

* At or below that split, both fluxes $`A-1,A`$ have mean per read at least $`s(1-1/A)`$. The probability of zero output is at most $`\exp(-s+o(s))`$, uniformly by the Poisson lower tail.
* Above it, under flux $1$ the mean per read is at most one, so the chance to separate it from zero flux is at most $`\exp(-b\log b+b)\le\exp(-(1-o(1))s\sqrt{\log s})`$.

Couple by a common uniform at each reached round. The sum of conditional chances of a first disagreement is bounded by the displayed per-read bound times the expected number of reads on the first input. Testing needs a constant disagreement probability. This proves (5), which also rules out polynomial cost whenever the ratio to $`\log A`$ is unbounded along some sequence. A fixed positive floor retains an exponential penalty. Equations (4) and (5) are deductions under the specified idealization. Neither an SNR optimum nor a claim that all cameras offer the required gate lengths implies the resource statements.
