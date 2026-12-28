# A common prediction table suffices for the upper bound

**Confirmed for the assigned upper statement.** With finite alphabets, nonempty domain exactly $`P(x,z)\land Q(y,z)`$, two noisy first bits at pointwise error at most $1/3$ and one exact second bit, both chain messages can have fixed maximum length at most

```math
C\sqrt{w\log_2(w+2)}
```

for an absolute $C$, at pointwise error at most $1/3$. Here $w$ is the minimum total weight of complete rectangles inside $P$ giving each pair in $P$ weight at least one. Every input is fixed independently of the public coins. The maps use only the displayed arguments of $`D(B(A(x),y),z)`$ and those coins. Descriptions and local work are free.

**Scope.** I checked [the upper proof](https://github.com/amcnamara/research-complexity/blob/615dc3f65c31f136b546d0de2c35478eb8c6768d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md) in `sb-anchor-price` at `615dc3f65c31f136b546d0de2c35478eb8c6768d` for the [chain obligation](../../../../../../OBLIGATIONS.md). All seven files in the default pin matched their SHA-256 digests with `git show`. There was no parent result record in this pin. I give no verdict on `prices.md`, the matching family, later files or priority.

**Prior exposure.** I had 21 previous CHECK assignments in the run. I knew the older noisy upper bound with two lists of full names, the deterministic masks, fractional covers and the placement example including its report estimate. I had also seen earlier program records and the recovery summary. I froze that exposure and my adverse test before seeing this parent's sources. My [pre-disclosure test](stress.md) found that a common graph would suffice, but even arbitrarily close scores can desynchronize the deletion bits. A superset of anchors can erase the sole witness. I checked how the new proof handles both failures.

## Which margins are available?

Fix the list of $n$ rectangles and any law on covered legal triples with a sensitive question. Finiteness allows fixing a single second tape exact on all legal triples. A question is sensitive if the two possible outputs of that decoder differ. At such a question inversion gives a common target bit $`b(x,y)`$ in signs. Else the reader can ignore both messages. Use the original first tape **law** for the four one-hot coordinates $`F(x)`$, independently of the fixed second tape. Even if the codes originally shared a tape, fixing one map requires no conditioning of the other.

For each active tile $i$ at any $y'$, choose a public sensitive question in its right side allowed by $y'$. Write $`d_i(y')`$ for the four inverted predictions on this question. If $x$ is on the left side, the question is legal even if $`(x,y')`$ has law zero. Thus $`b(x,y')\langle F(x),d_i(y')\rangle\ge1/3`$ and $`\|d_i(y')\|=2`$. The margin holds simultaneously as an expectation statement. It requires no tape on which the first decoder works everywhere.

I checked the following uses of the [earlier proof](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) and [return lemma](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md).

* At the old stopping transcript $`C_0`$, put $`U=(X,C_0)`$, $`V=(Y,C_0)`$, $`T=P_0^*P_0`$ with $`P_0`$ conditional expectation from $U$ to $V$, $`H=T^K F`$ and $`g=P_0H`$ for $`K=10^{10}`$. The [stage estimate](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#a-bounded-number-of-stages) telescopes the squared norms with a drift at stage index $j$ bounded by twice the sum of earlier square roots of projection gains. Its bound on the number of stages depends only on $K$ and the fixed precision. Only forward sketches pay for tails of order $`n^{-2}`$. Thus the reverse length is absolute. Compute the projections on that original transcript and keep them fixed when appending the new names. Reconditioning on those names would require a separate argument.
* The $`n^2`$ supplier events include $`i=j`$. They ask for membership in both left sides. After pruning, original conditional mass at least $1/2$ remains in each retained row and at least $`4\theta_F`$ in each relevant column for that event, with $`\theta_F=10^{-10}/n^2`$. Avoiding two bad directions leaves respectively at least $1/4$ and $`2\theta_F`$. Repeating the two steps can therefore return to the same event. For $`d_i(y')/2,d_j(y')/2`$ the two scores use a **common** endpoint. The unscaled loss is at most $`4K\cdot10^{-14}=0.0004`$, leaving magnitude above $13/40$ and equal signs. The endpoint may depend on $y'$. The retained start set is common, losing less than $`10^{-9}`$ mass. Hence all true rows have margin $13/80$ after scaling, including singleton activations.
* The agreement just proved permits a common sign reversal. At the actual observer the old flag bounds consecutive norm changes after step one by $3/10$. Its mass is at least $1/6$ since the expected sum of squared changes is at most $3/40$. On the flag the four-label test for a first-step reversal has expected acceptance difference $`p-4r/3\le1/6`$ using the extended conditional mean. Here $p$ and $r$ test the selected step-zero sign on a fresh label from the supplier and from one resampling through the extended observer, respectively. For the extended positive contraction the scalar inequality $`s(1-4s/3)^2\le1/9`$ on $`[0,1]`$ gives mean squared norm at most $1/9$ after projection of the difference. Its four coordinates sum to $`-1/3`$, and Cauchy–Schwarz bounds the expected sum of absolute values by $2/3$. Thus the expected sum of positive parts is at most $1/6$. The projection gain from the designated block is at most $`10^{-100}`$. The probability of a score change over $`10^{-3}`$ from this extension is at most $`4\cdot10^{-94}`$ by the norm bound. Including sketch errors, conditional inaccuracy is below $`10^{-4}`$. Each accurate selection with margins at least $0.318$ contributes at least $`(1+0.318)/2-4(1-0.318)/6=613/3000`$. Even charging $`-4/3`$ on all inaccurate selections, a selection rate of $5/6$ would force

```math
(5/6-10^{-4})(613/3000)-(4/3)10^{-4}\gt1/6.
```

Thus proceeding has probability at least $1/36$. Accurate estimates detect any first reversal on a true active entry, and subsequent score changes are below $`0.6\lt2(13/40)`$. On accurate, retained, proceeding inputs the actual sign at $H$ is correct. Separately $`\mathbb E\|H-g\|^2\le1/(2K+1)`$, giving failure mass at most $`2\cdot10^{-6}`$ for tolerance $1/200$. These are unconditional error charges.

## Why one name per update suffices

For a true named row, replacing $H$ by the **single actual** $g$ changes every scaled entry by at most $1/200$. On that row the signs at every possible observer agree. From the same current vector, both parties therefore pick the same first mistake in that row, including any ties at zero. A repeated name still works. The mistake adds a unit vector with nonpositive inner product against the current vector and projection at least $13/80$ against $H$. As $`\|H\|\le1`$, after $k$ mistakes the norm lies between $`13k/80`$ and $`\sqrt{k}`$. The integer cap is 37 since $`37\cdot169\le6400\lt38\cdot169`$.

This is the [Block–Novikoff estimate in Freund and Schapire, Theorem 1](https://cseweb.ucsd.edu/~yfreund/papers/LargeMarginsUsingPerceptron.pdf#page=4). The transmission argument also needs the recipient to locate the training example **within** a row using its local estimate. No column name or direction travels. The resulting table is identical even on false rows, whose fitted entries may disagree with either raw estimate. Both parties must keep the fitted table.

At each column with more than $t$ remaining entries of each sign, unanimity guarantees a whole side missing all true rows. A public first such column and one supplier bit suffice. Each bit removes at least $`t+1`$ entries and no true row. A second verification uses [the independent graph test](stress.md). Join any two rows with opposite fitted signs at some common active column. The true set is independent, the graph is shared exactly and each column split is complete across its sides. Testing the ordered pairs of disjoint sets of size $`t+1`$ as in [Side.lean](Side.lean) gives the same cost and terminal guarantee even with different deletions.

## Reports on overlapping stars

An overlap representative can be chosen before the fresh first tapes are drawn. For any true covering row, each of its incident comparisons is legal by the product domain and has the common target. On their accuracy that row survives simultaneous filtering, and every survivor covering the same question agrees with it. No conclusion is required about pairs of false rows. A default sign and the smaller surviving class, of size at most $t$, suffice. The reader tests membership in the listed right sides using only $z$. It needs neither a common representative nor $y$.

I tested this step in [stars.py](stars.py). Take two suppliers of signs $x$, two observers of signs $y$, three shared questions and one private question per supplier. Allow all questions at each observer. The supplier predicate permits the shared questions and the matching private one. Its fractional weight is two by the two private witnesses and the two whole stars. Use exact bit $`xy`$ followed by a public question-dependent flip. The first label is $`(x,1)`$. At a private question use its sign in place of the label's first coordinate. Reverse the answer on one of three equally likely public atoms, so each legal question has error $1/3$ and the noises coincide.

Use fixed lists of up to 16 tiles, including repetitions and nested restrictions to prefixes of the shared questions. Each tile keeps its private representative. Locally set $`H=g=F(x)`$. The scaled true margin is $1/6$. The first negative true entry from zero adds the common signed noise vector on four labels divided by two. Hence the fitted signs at $y$ equal the tile sign times $y$. This tests the deterministic stage directly. It does not assume a particular law produces these forecasts.

All 2,660 covered readings worked under accurate votes. Without filtering there were 310 errors, including false exceptions covering a shared question. Reversing the whole vote block caused 1,464 errors. The exact binomial tail for 257 repetitions is below $`10^{-5}/16^2`$. In general, a fresh block of $`O(\log_2(n+1))`$ bits gives failure below $`10^{-5}`$ by majority concentration and a union bound over at most $`n^2`$ legal comparisons. The bound works with arbitrary correlations between pairs. My [nested control](stress.md#how-much-pointwise-slack-is-enough) would defeat choosing a representative based on that same block.

## Lengths and pointwise conversion

Put $`b=\lceil\log_2(n+1)\rceil`$. In each of the $`2^R`$ possible reverse branches, $R$ absolute, send the old fixed forward fields, stopping block, a retention flag, 37 padded names and $`\lfloor n/(t+1)\rfloor`$ padded bits. A zero name is reserved. The supplier simulates each branch from $x$ and the assumed reverse string. Use defaults at the first impossible prefix and thereafter, preserving earlier answers on every completion. This detail lets the observer read the next field at any completion of the replies already computed from $y$. No future reply or separate branch index is needed. The independent comparison labels travel once. The report uses $`1+tb`$ bits. Invalid reconstructions and guesses also fit by using a default with blank slots.

For the proof's $`L=\log_2(n+1)`$, $`t=\lceil\sqrt{n/L}\rceil`$, we have $`1\le L\le n`$, $`b\le2L`$, $`n/t\le\sqrt{nL}`$ and $`tb\le4\sqrt{nL}`$. This covers $`n=1`$. All laws have a common cap. The [integer variant](stress.md) uses $b$ in place of $L$.

A fair guess on abstention and a full loss charge on every bad event give advantage at least

```math
1/72-10^{-9}-2\cdot10^{-6}-2\cdot10^{-5}\gt1/100.
```

This subtraction needs no conditional independence from proceeding. Fix residual coins by averaging for each law. The [calculation using finite minimax, dyadic rounding and amplification](stress.md#how-much-pointwise-slack-is-enough) applies to these capped deterministic maps. Sampling $`n=\lceil8w\rceil`$ tiles with fresh randomness for the selected list gives pointwise error at most $`13/40\lt1/3`$ by that calculation. Empty restricted tasks use defaults. Since $`1\le w`$ and $`n\le9w`$, this proves both claimed bounds with no efficiency requirement.

## Verification and limits

From the checkout root run these commands.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-scale
sh "$ticket/verify.sh"
python3 -B "$ticket/stars.py"
python3 -B "$ticket/pinned.py"
```

[The pinned replay](pinned.py) verifies all seven hashes, invokes the five upper routines from `replay.py` and builds `Rows.lean`, `Cuts.lean` and `Reader.lean` from those bytes together with [Join.lean](Join.lean). I also ran the original `verify.sh` on the extracted pin. The upper routines covered 540,975 estimate checks, 59,119 unanimous partial tables with true sets and 1,101,170 reports, including 535,232 failures without comparisons. The numerical controls illustrate possible errors. They cannot prove a uniform bound.

`Anchor.encoded` and `Anchor.report` separately certify recovery of a common table and remaining set, and existence of a short report. `ScaleCheck.fixed` combines them with the exact slot counts. A single description works for every close estimate, actual column and vote table, assuming accuracy on comparisons incident to a true covering tile. The conclusion is the predicted sign at $H$. `ScaleCheck.reportSize` verifies the report length even on malformed inputs. The observer uses a fixed choice of a valid report from the reconstructed data. This may choose a small side before filtering, which remains small afterward. `Side.eliminate` checks the alternative ordered deletion rule with arbitrary trailing bits.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with `--trust=0` and warnings as errors. The printed dependencies are `propext`, `Classical.choice` and `Quot.sound`. The conversion of slots to binary fields, availability and accuracy of the forecasts, simulation of the auxiliary transcript, probability estimates, minimax and sampling are mathematical arguments outside these Lean results.

The gain over the [previous bound](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) comes from eliminating the factor for naming every large deletion while still permitting arbitrary overlaps. No missing implication remains in this upper statement. A comparison with related results and limits of the priority search is in [comparison.md](comparison.md). The argument uses the four-coordinate sign test and exact inversion. Neither a larger first alphabet nor a noisy second decoder follows from this check.
