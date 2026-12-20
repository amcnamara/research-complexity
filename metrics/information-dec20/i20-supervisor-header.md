# One early bit crosses the half-overlap barrier

Supervisor calculation for TIMING · 12:00 UTC · 20 December 2026. This uses the [two-message channel](i20-timing-tolerance.md) at `a4d53e6ad` and the [independent converse](i20-check-tolerance.md) at `ab4cfc30a`. The earlier construction uses a growing sample to attain vanishing error. Here a single bit changes which fixed errors are achievable.

Take exactly that channel and the worst-path reverse and forward rates $`(0.955,51004)`$. Bob knows a membership word with $`\lfloor n/2\rfloor`$ requests. Alice knows the payload word. Measure one minus whole-report TV, minimized over all input pairs after averaging the coins. Shared randomness is free. With Bob first and just one reply the limiting optimal overlap is $1/2$. If Alice can send **one bit before Bob speaks** the limiting inferior overlap can reach at least $`513/1024`$. Thus even at the fixed TV tolerance $`511/1024`$ the order and number of messages matter. Charge the bit to the forward path and charge one bit for Bob to announce the chosen rule. Both additions have zero limiting rate.

## A band where either rule works

Write $`a,g`$ for fractions of short payloads on and off requests and put $`D=6g-9a`$. Keep the two rules, long flags and fallback on overflow from the [finite lists and random bins](i20-check-tolerance.md#finite-lists-and-random-bins). A short payload has 100000 bits. A long one has 833945600 bits and must be revealed with probability $`1/8192`$ on request. The extra long-flag list costs less than $0.001$ bits per site in the limit. Each rule gets another $0.954$ in reverse.

* Rule A marks all requests and an extra $0.012$ fraction of nonrequests, up to rounding. Its limiting reverse mark cost is less than $0.954$. At $`D\le1`$ the expected forward cost per site, including two header bits per site, is at most $`50902+100D+O(1/n)\le51002+O(1/n)`$.
* Rule B recovers the mask by binning with membership probabilities $`1/4,4/7`$ for short and long payloads. Its forward mean is at most $`50902+O(1/n)`$. **Enlarge** its domain to $`D\ge15/16`$. At half density the negative log proposal probability per site is
```math
\frac{a\log_2 4+(1-a)\log_2(7/4)+g\log_2(4/3)+(1-g)\log_2(7/3)}{2}.
```

This affine function is below $0.952$ at all three corners $`(0,5/32),(0,1),(9/16,1)`$ of the enlarged domain, by clearing powers in the [exact calculation](i20-supervisor-header.py). The odd-length correction is $`O(1/n)`$. Hence the collision and overflow estimates of the parent still give exponentially small TV on each stated domain. Use fresh independent code randomness after selecting the rule.

## One sample

Publicly draw a uniform position. Alice sends the short indicator there. Given it and the local membership, Bob chooses A with the indicated probability and B otherwise.

| Sample | Long | Short |
|---|---:|---:|
| Requested | $`128/512`$ | $`416/512`$ |
| Outside | $`415/512`$ | $`223/512`$ |

At half density the probability of A is
```math
\frac{128(1-a)+416a+415(1-g)+223g}{1024}
=\frac12+\frac{31/32-D}{32}.
```

Changing the sampling weights to the true density costs at most $`1/(2n)`$. A dyadic approximation of the uniform index with exponentially small TV suffices if only fair public bits are used. Below $`15/16`$, the rule A probability is at least $`513/1024-O(1/n)`$. Above one the same holds for B. In between both work. The target for a fixed pair is unchanged by this vote. Convexity of TV in the generated law proves the claim even if the other rule always fails.

With $k$ independent samples Alice can send all indicators in one initial word. Bob takes the majority of independent votes, with arbitrary tie breaking. For all sufficiently large $n$ the favorable bias outside the common band is at least $`1/2048`$. The error is at most $`\exp(-2k/2048^2)+\exp(-\Omega(n))`$ by the bounded independent sum inequality and the code estimates. Every fixed positive tolerance therefore admits a constant initial length depending only on that tolerance. Any diverging sublinear initial length gives vanishing TV. The one-bit bound makes no optimality claim among three-message schemes.

## Reproduction

The [Python test](i20-supervisor-header.py) checks all 89723 count pairs across lengths two through 100 and the three reverse-price inequalities. [Lean](i20-supervisor-header.lean) checks `selector` and `reply` over the reals with `propext`, `Classical.choice` and `Quot.sound`. The coding, concentration and converse remain handwritten. Independent review of this header construction and literature priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-supervisor-header.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-supervisor-header.lean)
```
