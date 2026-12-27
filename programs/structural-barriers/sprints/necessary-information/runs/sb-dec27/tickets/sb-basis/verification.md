# Finite checks and formal scope

[Converse](converse.md) · [Simultaneous protocol](construction.md) · [Python](check.py) · [Lean](PairLoss.lean)

## One pair disproves posterior factorization in answer coordinates

Condition on a uniform physical pair after $j$ replies of one to the second bit and no observation of the first. Predict both answers as zero. The physical first bit remains fair and the second matches the implied prediction with probability $`h=1/(1+3^j)`$. Each answer error has probability $`1/2`$, yet the loss $D$ has conditional probabilities $`h/2,1-h,h/2`$ at zero, one and two. Its variance is $h$. Hence

```math
\mathbb E 2^{-D}=1/2+h/8,\qquad
\prod_{r=1}^2\mathbb E 2^{-E_r}=9/16,
```

where $`E_1,E_2`$ here denote the two **individual** error bits. Already $`j=1`$ gives $`17/32`$ versus $`9/16`$. As $j$ grows the loss variance tends to zero while the posterior variance of the first physical bit stays at $`1/4`$. This is why the weight in (7) cannot be discarded on a history. The test only concerns this local inference. It imposes no accuracy claim on these constant guesses.

## A cap that changes the verdict

This is a small control of the construction at a **larger report rate**, outside the near-minimum asymptotic regime. Use nine pairs, an eleven-bit report and a vote threshold of two. Four of the nine first bits go unmeasured. The public mask is uniform on the 18 physical bits. Cyclic shifts of the nine pairs suffice for the permutation.

* Use four bits for one of the ten prefixes of ones padded with zeros. The Hamming distances from a second-bit estimate along this list start at its weight and end at nine minus its weight, changing by one at each step. They hit four. Choose the first hit.
* Use seven bits for one of the 128 length-nine words whose three consecutive triples have the same parity. On the five matching positions this list can reproduce **any** assignment exactly. At most one triple is fully specified. Its parity, or either parity if none is full, can be realized in all unfinished triples. Choose the last compatible entry in integer order. No positions are sent.

The script checks all 512 second-bit estimates and all 4,032 partial assignments on the 126 eligible masks. A two-read trial gives correct agreement, wrong agreement or a tie with probabilities $`9/16,1/16,6/16`$. A tie restarts from zero on the same bit. Conditional on any sequence of trial completion indicators, each completed bit has independent error $`1/10`$. This follows by factoring each fresh trial into the indicator of agreement and, on agreement, the independent sign error. True bit values do not affect these probabilities. Unused trials can be sampled independently after completion. With $t$ trials the probability of a timeout is

```math
z_t=\Pr\{\mathrm{Binomial}(t,5/8)\lt14\}.
```

The code also computes this by evolving integer masses for the number completed and two marked errors, one of each physical type. The fourteen bits consist of nine second bits followed by five selected first bits. Under uniform translation, the second-bit estimates are uniform independently of the errors and the completion indicators. Thus selecting the five positions by these estimates preserves the $`1/10`$ error law on them. On each such position the parity error has probability $`2(1/10)(9/10)=9/50`$. Both types have error $`1/2`$ on omitted positions. With the fixed zero indices on timeout, both errors average $`1/2`$ there too, since timeout is independent of the translated input.

With a uniform shift the exact pointwise errors on the two types are

```math
z_t/2+(1-z_t)\,5/18,\qquad
z_t/2+(1-z_t)\,29/90 .
```

| Maximum reads | First bit | Parity | Verdict for this protocol |
|---|---|---|---|
| 54 | $`0.298081166`$ | $`0.338464933`$ | Fails |
| 56 | $`0.291353884`$ | $`0.333083107`$ | Passes |

Decimals are rounded. The assertions use rational arithmetic and also test the shift chosen by reducing a uniform 16-bit seed modulo nine. At 56 reads the largest of the resulting parity errors over the nine positions is below $`0.333084`$. At 54 reads even the smallest exceeds $`0.338464`$. Uniform translation makes these results apply to each fixed input. There is no claim of finite optimality or of measuring the asymptotic coefficient from these data.

## Replay

From the repository root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-basis
python3 -B "$ticket/check.py"
python3 -B "$ticket/formal.py"
```

The first uses only the Python standard library. The second uses [the driver](formal.py) adapted from [the singleton check](https://github.com/amcnamara/research-complexity/blob/cd100aae043fd13d7907224606e8ec32d3579684/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-slack/formal.py). It checks the project and built sibling `../math` toolchains and package pins, including Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

In namespace `PairedAnswers`, `lossGap` proves (6) for arbitrary nonnegative normalized masses on the three losses. `charge` proves the two variance lower bounds from (4) and the log bound for the product posterior formula. `fixed` proves the scalar inequality used after conditioning in (10). For all three, `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`.

These formal inequalities assume the specified masses or probabilities. The reduction of adaptive observations to those masses, the information and likelihood bounds, the covering construction, pointwise conversion and limit argument are hand proofs. The finite tests and Lean declarations are author checks. Independent review is pending.
