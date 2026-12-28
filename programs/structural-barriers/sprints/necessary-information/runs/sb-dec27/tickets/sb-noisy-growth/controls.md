# Two failed pair tests and an overlap check

These controls concern intermediate steps in the [chain proof](proof.md). In both tasks the supplier can send the desired sign through the observer with one exact bit at each boundary. The failures below do not lower-bound redesigned communication.

## A true sign can be useless on the next question

Take one observer and two questions. Let $P,Q$ be full. The supplier holds a sign $s$ and the answer at either question is $s$. Consider a separate second procedure that sends $s$ and multiplies it at question $j$ by $`c_j`$, with

```math
(c_1,c_2)=(-1,1),\ (1,-1),\ (1,1),\ (1,1)
```

on four equiprobable tapes. Its pointwise error is $1/4$. Suppose the [earlier signed table](https://github.com/amcnamara/research-complexity/blob/0380bd2ecca484ca9454b06c61788e05461c4e34/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/proof.md#the-synchronized-table) has both raw answers correct. Taking $`s c_1`$ as the report and multiplying by $`c_2`$ gives error $1/2$. The two signed functions can be at distance $1/2$ even though **one** report, $s$, has correlation $1/2$ at each question.

In the intermediate table one can repeat each of these two true rows $m$ times. Requiring diameter strictly below $1/2$ outside fewer than $2t$ exceptions with $`t\le m/4`$ forces removal of at least $`m-2t`$ true rows on each successful tape. A pointwise removal probability below $`10^{-6}`$ on all rows and success probability near one cannot both hold by summing the probabilities. This tests the diameter demand itself. It does not assert that a minimum fractional cover must sample this particular table. The [sharp pair-retention threshold](https://github.com/amcnamara/research-complexity/blob/157d0af2abce7090788aa077169229be654c4f70/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/pair_threshold.md) also addresses a distance requirement on an intermediate table. That requirement is absent in [joint testing](reports.md).

## Pairwise feasible lists need not share a report

Use eight questions numbered from zero to seven. There is one observer with full $Q$. The supplier holds a two-element subset $`\{i,j\}`$ and sign $s$. The predicate $P$ requires that the question belong to the subset, and the answer is $s$. Take the eight natural tiles, one per question with all suppliers containing it. Every pair of tiles can be true together. The first cut sends $s$.

For the second decoder choose a nonzero three-bit vector $r$, giving each of the first six vectors in numerical order probability $9/64$ and the last $10/64$. Return the received sign times

```math
c_z(r)=(-1)^{r\cdot z}
```

with the dot product on the binary expansions modulo two. For any two distinct questions exactly three of the seven vectors give equal signs, since four of the eight vectors annihilate their difference, including zero. When the signs agree, send $`s c_i(r)`$. On disagreement send a fair sign. Every legal correlation is at least $27/64$, giving error at most $`37/128\lt3/10`$.

Now take one occurrence per tile with prediction $+1$ throughout. Every pair of these predictions has a real common supplier and admits a single report at the original accuracy. But for any possible vector $v$ in [the report cube](reports.md),

```math
\sum_{z=0}^7 C_{z,+1}(v)
=\mathbb E_r\,v_r\sum_{z=0}^7 c_z(r)=0 .
```

The last equality holds because each nonzero vector splits the eight questions evenly. Thus no one-bit use of **this decoder** has positive correlation on them all. They could be proposed as a residual union containing false rows. There is no claim that they are all true for a single input. Duplicating each tile leaves the same failure after any fewer exceptions than the multiplicity. Pairwise feasibility by itself cannot certify the default. The full set of eight is a valid obstruction at level $3/20$.

## Why the observer compares against its forecast

Suppose a total tile has profiles $00,10$. The first question separates them. The prediction $01$ matches the first test of the profile $00$ but is wrong on the second question. At a hypothetical column a simultaneous return to these two questions would exclude this example. The issue for using a fixed separating list in general is that the return only covers 100 tests at once, while the number needed to certify membership in the profile family can grow. The [actual-column test](forecast.md#a-short-test-at-the-actual-column) needs no such membership assertion. If prediction and truth differ, the list for the actual profile contains a discrepancy with that very prediction.

There is also a shorter check for **the assigned error alone**. At $3/10$ the 100 simultaneous returns force membership in the profile family on each true tile. Otherwise choose an inclusion-minimal set of questions on that tile on which the predicted vector is unrealizable. Its size $m$ exceeds 100 by the returns. For each of those questions some real profile agrees with the predictions on all the others and must differ at the omitted one. Flipping columns to set the predictions to zero gives an equality submatrix of size $m$. But [the one-bit star bound (3)](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/proof.md#the-cost-of-a-star-of-profiles) requires

```math
1/m\ge 1/2-(3-\sqrt2)(3/10)\gt1/42 .
```

Hence for this error one may instead fix one separating question per profile pair before the forecast, use those at most $`nB_0^2`$ tests and invoke profile membership for the signs at $H$. This gives the same order with a test list independent of $g$.

The same shortcut based only on local agreement cannot be uniform up to $E$. Take the 128 unit vectors as profiles. The all-zero prediction agrees with a real profile on any 100 selected coordinates. Questions 1 through 127 separate every pair yet miss a disagreement with the last unit vector. These profiles are eligible near the boundary by the [finite one-bit construction](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/rate.md#finite-improvement-on-the-star) applied to equality, using two public color bits on the first cut. This tests the implication from local sign realizability alone. It asserts no failure probability for the stopped transcript.

## Exact replay

Run `python3 -B replay.py` in this directory. The two examples above use all four and all 64 equally weighted atoms respectively, with both values of the extra fair coin in the second example. The eight-question check covers all 28 pairs and both signs. The zero sum certificate holds tape by tape and therefore also covers mixtures.

The list check ranges over all nonempty families of profiles on three questions, all old sign predictions and each actual profile in its family, for 8,192 cases. It checks the combinatorial inference after the true signs at the two forecasts agree and the selected tests have retained the truth.

The overlap check takes right sides $`\{0,1,2\},\{0,1,3\},\{0,2,3\}`$, with just the first row true. Vary the observer subset on four questions, all predictions on the active domains, all off-domain votes, the presence of other active rows and all possible exception sets before simultaneous deletion. There are 6,792 comparisons, including 496 at illegal questions. Among 90,624 reader cases there are 50,674 with a listed hit and 39,950 with the default. The check verifies the answer for **every** possible listed hit and verifies inclusion of the designated true row in the default constraints on every miss. It does not assume the vote is meaningful on an illegal question.

These are finite controls. They do not implement the full auxiliary transcript or prove its concentration estimates.
