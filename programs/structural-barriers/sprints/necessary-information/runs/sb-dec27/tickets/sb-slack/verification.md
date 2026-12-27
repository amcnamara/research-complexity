# Keeping reliability information

[Main argument](proof.md) · [Exact enumeration](check.py) · [Finite inequalities](Moment.lean)

The first obstacle to applying the one-observation binary symmetric formula is **constant conditional reliability**. It already fails with two reads on a fixed schedule. This control changes the read and report budgets to isolate that issue. It is outside the small slack regime of the main theorem.

## Two reads per coordinate

Take a uniform word. If the two replies differ, that bit remains fair. If they agree, their sign has posterior error $`1/10`$. The independent agreement indicators have mean $`\alpha=5/8`$. In contrast, keeping just the majority with independent private fair tie breaks and discarding all tie information produces a binary symmetric observation with crossover $`1/4`$. The latter claim refers to this particular preprocessing.

**Small exact test.** With two coordinates and one report bit, the minimum worst-pair error is $`21/64`$ using the full replies and $`3/8`$ after this preprocessing. Only the first meets the target. With the coding tapes fixed and channel randomness unconditioned, the decoder offers an ordered pair of binary reconstruction words. For a uniform input, minimize conditional expected Hamming loss over these two words on every observation, then minimize over all 16 ordered pairs. Randomization cannot lower this average. The script evaluates those minima by rational arithmetic.

In both cases centers `00` and `11` attain the minimum. When at least one coordinate has agreeing replies, repeating the sign of the first agreeing coordinate yields average posterior bias $`(4/5)/2`$ after averaging any other independent sign. When neither agrees the bias is zero. Thus the overall success bias is $`(1-(3/8)^2)(4/5)/2=11/32`$. With hard decisions, repeating the first has success bias $`1/4`$. Publicly translate the word by a uniform binary mask and permute it by a uniform permutation, acting on the replies, then invert on output. Any fixed input and requested position become a uniform word and an independent uniform position. The script checks the pointwise errors of the resulting protocols. Randomness used to break ties in preprocessing remains unavailable to the encoder.

## The distinction persists for large words

Here is a direct calculation for mean error at most $`1/3`$, which yields the identical asymptotic rate under pointwise error by the same relabelling. Let $G$ be the set of coordinates with matching replies and $U$ the sign word on $G$. Given $G$ its signs are independent and uniform. The actual order of disagreeing replies gives no further information about the input. Let $Y$ be the reconstructed word and put $`d=\mathbb E[d_H(U,Y_G)]/(\alpha m)`$. By conditioning on all observations,

```math
\frac1m\mathbb E d_H(X,Y)
=(1-\alpha)/2+\alpha(1/10+(4/5)d)=1/4+d/2.
```

Thus $`d\le1/6`$. Even granting $G$ to the decoder, the report must supply at least $`\alpha m(1-H_2(1/6))`$ bits. Indeed, conditional on $G$ and the independent coding coins the initial entropy of the signs averages $`\alpha m`$. Given the report in addition, the error vector relative to $`Y_G`$ determines those signs. Its conditional entropy averages at most $`\alpha m H_2(d)`$ by subadditivity and concavity, weighting each realization by the number of agreeing positions.

Conversely fix any larger rate. Choose positive constants $`\epsilon,\xi`$ sufficiently small that the rate exceeds $`(\alpha+\xi)(1-H_2(1/6-\epsilon))`$. With probability tending to one, $`|G|/m`$ is within $`\xi`$ of $`\alpha`$. One common list of full-length binary words covers **every** such partial sign pattern to relative error $`1/6-\epsilon`$ on $G$. For independent uniform centers use the volume argument of the [main proof](proof.md#simultaneous-protocol-with-a-hard-cap) on the indicated positions. The expected number of matches for each pattern grows exponentially, so the union bound on missed patterns tends to zero even over $`3^m`$ patterns. Send only an index and use an arbitrary legal index outside the typical event. This gives strict mean slack for large $m$ and needs the mask of agreeing positions only at the encoder.

The full-reply limiting rate is therefore $`(5/8)(1-H_2(1/6))`$. With the hard decisions the distortion is again $`1/4+d/2`$, now with $d$ the distortion of the full hard word. The same entropy and covering calculation with all positions present yields $`1-H_2(1/6)`$. In either case a public permutation can be approximated by bounded fair coins with total variation smaller than the strict distortion slack.

## Replay and limits

From the project root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-slack
python3 -B "$ticket/check.py"
python3 -B "$ticket/formal.py"
```

The Python check requires only the standard library. In addition to the two optimal errors it enumerates a separate adaptive diagnostic. Read the coordinate with smaller absolute vote gap, preferring the first on ties. Stop when both gaps reach two and repeat the first sign as both outputs. At eight reads if still unfinished use `00`. The 148 histories have mean cost $`749/128`$, timeout probability $`621/4096`$ and moment $`11301/16384`$. For every history the script checks the product posterior and the factored Hamming moment against direct averaging. It also checks the signed-odds charge (5) for each coordinate, in units of $`\ln 3`$. This is a test of the identities, with no optimality assertion for that adaptive rule.

[The driver](formal.py) uses the project's Lean 4.19.0, a built sibling `../math` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It checks package revisions as in [the previous driver](https://github.com/amcnamara/research-complexity/blob/66d8c5ba3576b0421f23155bc7e284fe23dda9b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noise/formal.py). Lean proves (3) via two applications of the log tangent inequality and proves the finite averaging step to (4). For `SingletonRate.chord` and `SingletonRate.varianceBudget`, `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`.

The latter theorem assumes a finite law of histories, conditional errors in the unit interval, a bound $B$ on the mean product and a bound $D$ on the mean sum of the errors. The hand proof supplies $`B=2^q(3/4)^m`$ and $`D=m/3`$, then simplifies $`\ln B+D\ln 2`$. The probabilistic reduction, read cost, achievability, limit and two-read rate calculation remain hand proofs. No independent check is claimed.
