# A positive circuit from a masked lift

**Confirmed.** From one direct signed entry for the specified subset, one positive copy covers at least $`\delta/16`$ and rejects all false old words through weight $`a+g`$. The interval conclusion and both gate budgets follow. I checked the marked high group in the pinned proof. A separate calculation using the reserve gives at least $`\delta/2`$ under the same direct premise.

## Scope and prior exposure

This checks [projection.md (3)–(8)](https://github.com/amcnamara/research-complexity/blob/7bc0a89a223ed35823f8328540683ca382bbe0e3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws/projection.md) of `sim-table-laws` at `7bc0a89a223ed35823f8328540683ca382bbe0e3`, starting with the direct entry and including the interval argument. I verified all 14 pinned files by SHA-256 from `git show`. The guards and sampling convention are [the guarded copy (24)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure) and [the Boolean experiment (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test). Those two definitions are at `bbc1b946bba2266159a494c572346b8e4778f8cf`.

The layout is given. I do not assess its construction, the preliminary reduction from a larger order, the existence of the entry, the optional decoder, the converse or later revisions. The proof here needs no small ordinary circuit assumption once the entry is given.

I had substantial prior exposure through `sim-check-product`, including earlier work on layouts, pivots, bands, masks, threshold comparisons and local search results. I could have seen related statements or ingredients. I did not recall checking this exact implication. Before disclosure I froze tests of selection bias among hidden pivots, loss across groups, false completions, and the quantifiers and cost of the residual cover. Before opening the argument I recorded the reserve alternative. The [earlier correction to the reserve estimate](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md#correction-to-the-earlier-reserve-estimate) already uses this wiring with a bound on negative leaves. Here the comparison uses the masked Boolean output itself.

## Assumptions used

For labelled HALF-CLIQUE of order $v$ the threshold is $`\lceil v/2\rceil`$. For the question's fixed integer $`p\gt2`$ use the dimensions

```math
\begin{aligned}
r&=\binom v2,\quad V=v^p,\quad N=\binom V2,\quad w=\lfloor N/2\rfloor,\quad
g=\lceil\sqrt{\log_2 N}\rceil,\\[0pt]
d&=\left\lfloor\frac{\lfloor V/2\rfloor}{2(r+1)\lceil\log_2 V\rceil}\right\rfloor,\qquad q=w+g .
\end{aligned}
```

On the layout the physical predicate is old HALF-CLIQUE on the indicators that each of the $r$ groups of $`2d`$ bits has more than $d$ highs. The $r$ dummies and $`2d`$ reserve bits are ignored by that predicate. The remaining positions have $`w-rd-r`$ fixed ones.

Fix a nonempty family $U$ of true old words of weight $a$. Fix its entry $B$ of size at most $S$ **before** the draws. Its AND/OR part is increasing in the literal rails treated as separate inputs. We only use rejection on genuine false layout words of weight exactly $q$. For each $`x\in U`$ draw $`d+x_i`$ highs uniformly and independently in each group, keep the first $`r-a`$ dummies high and the reserve low. The resulting $X$ has weight $w$. Keep every positive rail, and independently set each negative rail to zero with probability $`\beta`$, independently also of $X$. Write $`p_x`$ for the probability that $B$ accepts. The assumptions are

```math
\frac{1}{|U|}\sum_{x\in U}p_x\ge\delta,\qquad
0\lt\delta\le1,\qquad
\beta(d-1)\ge2\big(g+\ln(2r/\delta)\big).
```

In particular $`g\le d-1`$ since $`\beta\le1`$ and $`g\ge1`$ for the orders in question. The proof uses no estimate comparing the reserve size to $a$ or $r$.

## Check of the pinned marked group

Choose a uniform old index $c$. Use the empty deletion set and require $`y_c=1`$ and $`|y|\ge a`$ on the old input $y$. At $c$ fix $`d+1`$ uniform highs and mark $g$ uniform zeros with rails $`(0,0)`$. In every other group fix $d$ highs and an additional pivot, uniformly among ordered choices of a high set and a disjoint position. The pivot gets $`(y_i,0)`$ when all live negatives are suppressed. Use genuine constants elsewhere. Every such seed describes a single positive circuit.

Fix $x$ and any $c$ with $`x_c=1`$. To check the lift law at an ordinary group, count the seeds according to the two possible old bits.

```math
2d\binom{2d-1}{d}=d\binom{2d}{d}=(d+1)\binom{2d}{d+1}.
```

For a given set of highs every eligible pivot is realized once. Conditional on the lift it is uniform among zeros in a low group and among highs in a high group. The marks at $c$ remain uniform among the zeros there. The conditioning factors across groups. A live high already has genuine negative zero.

For each group independently, order its $n$ zeros uniformly and take an independent $`H\sim\mathrm{Bin}(n,\beta)`$. The first $H$ zeros give a particular hit set of size $h$ with probability $`\Pr[H=h]/\binom nh=\beta^h(1-\beta)^{n-h}`$. Complete the other coordinates by independent masks. Use the first zero for a low pivot, the first $g$ zeros for marks at $c$, and choose every other high pivot independently from its highs. These marginal laws hold even on a deficit. If every group has at least $g$ hits, the copy hides only negatives already absent in the masked input. Restoring other negatives can only help $B$.

For each group $`n\ge d-1`$. Applying Markov’s inequality to $`e^{-H}`$ gives

```math
\Pr[H\lt g]\le e^g(1-\beta+\beta/e)^n
\le \exp(g-\beta n/2)\le \delta/(2r).
```

The middle inequality uses $`1-1/e\ge1/2`$. Charge even those deficits on which $B$ accepts. Set $`\eta=r\exp(g-\beta(d-1)/2)`$ and let $`F_x^B(E)`$ denote the guarded acceptance probability when the live negatives in the old index set $E$ are suppressed and the others are genuine. We obtain (4),

```math
F_x^B(E)\ge F_x^B([r])\ge \frac{a}{r}(p_x-\eta).
```

Restoring the live negatives outside $E$ proves the first inequality. For the second, the guard admits $a$ choices of $c$ and the lift law is correct for each. Every true word contains at least $`\binom{\lceil v/2\rceil}{2}`$ edges. Hence $`a/r\ge(v-2)/(4(v-1))\ge1/8`$ for $`v\ge3`$. Averaging over $U$ gives (7) because $`(a/r)(\delta-\eta)\ge\delta/16`$. The optional fraction estimate there also follows since a variable $`Z\in[0,1]`$ has mean at most $`t+\Pr[Z\ge t]`$ for $`t=\delta/32`$. The seed law is the same for every word. Averaging the fraction covered over seeds gives a fixed seed meeting the required fraction.

## Independent comparison by averaging within slices

Use the pivot prescription in **every** group. Choose $g$ uniform reserve marks with rails $`(0,0)`$, independently of the groups. Use only the weight guard. For each fixed $x$, the active positions are the $d$ zeros in each low group and the $`2d`$ reserve zeros. There are $`r-a+1\le r`$ active blocks since a true word has at least one edge. Erasures elsewhere may be undone before the comparison. This can only increase acceptance.

Fix a lift and all other blocks. Let $`f(H)\in[0,1]`$ be acceptance with the negatives on $H$ hidden in the block being compared. It decreases under inclusion. Let $`s_k`$ be its average over uniform $k$-sets. A uniform larger set contains a uniform smaller one by random relabelling of any nested pair. Thus $`s_h\le s_k`$ for $`h\ge k`$. For an independent rate-$`\beta`$ mask $T$ of this block, conditional on its size it is uniform. We have

```math
\mathbb E f(T)\le s_k+\Pr[|T|\lt k]
\le s_k+2^k(1-\beta/2)^n
\le s_k+\exp(k-\beta n/2).
```

The second bound uses the expectation of $`2^{k-|T|}`$. Use $`k=1`$ on low groups and $`k=g`$ on the reserve. Each error is at most $`\delta/(2r)`$. Replacing the independent masks one block at a time costs at most $`\delta/2`$. The inequality holds for every setting of the other blocks. This avoids a product of likelihood ratios.

For clarity, the comparison with a common physical seed can also be made before conditioning on the lift. Fix a template of $d$ highs and a pivot in each group, and $g$ reserve marks. Permute each group and the reserve independently and uniformly. For fixed $x$, its high template includes the pivot precisely in the high groups. Each change of the chosen hidden positions within the active blocks extends to a permutation fixing all template highs and preserving each physical group. Composing the outer seed on the right with that permutation bijects the whole seed space. The mean over seeds is unchanged. Consequently the mean with random fixed-size masks equals the mean with the template pivots and marks. The bijection may vary with $x$, while the **same seed space** serves the entire family. The average covered fraction is at least $`\delta-\delta/2`$, so one seed covers at least $`\delta/2`$.

This also explains the frozen selection test. With three zeros, suppose acceptance requires the first negative to survive. Conditional on acceptance and a nonempty hit set, a pivot chosen from those hits has probability zero of being the first position. Its unconditional target probability is $`1/3`$. Both arguments compare distributions before observing success.

## Exact rejection and gate count

For either construction, take a false $y$ of weight at most $`a+g`$. If a guard fails the answer is zero. Otherwise the positives represent exactly $y$ on the threshold bits, including the guessed high group when used. The number of physical ones is

```math
(w-rd-r)+(rd+|y|)+(r-a)=w-a+|y|.
```

Raise any $`a+g-|y|`$ of the $g$ marks. This number lies between zero and $g$, inclusive. The reserve does not change the decoded word. In the pinned construction an already high group stays high. Either way the completion is false at exactly $q$. At a raised position the supplied pair $`(0,0)`$ lies below $`(1,0)`$, and at an unraised mark it lies below $`(0,1)`$. A live pair $`(y_i,0)`$ lies below the corresponding genuine pair, and all other pairs are unchanged. Rejection by $B$ on the completion forces rejection on the supplied rails. No rejection at a smaller physical weight has been assumed.

After substitution each input of the AND/OR part of $B$ is a constant or a positive old wire. Discard all sign gates, keep the original sharing and pay at most $S$ gates for this part. Compute the weight guard from $`T_{i,j}=[\sum_{\ell=1}^i y_\ell\ge j]`$ by

```math
T_{i,j}=T_{i-1,j}\lor(y_i\land T_{i-1,j-1}),\qquad 1\le j\le i\le r .
```

The zero threshold and impossible entries are constants. The binary gates cost at most $`r(r+1)`$. The high guard is one wire. At most two ANDs combine the output and guards. This gives $`S+r(r+1)+2`$, within (8) with the direct entry. The wiring is fixed nonuniformly. There is no seed selector, and no NOT remains.

## One output on the interval

For each weight $a$ in the interval start with all true words there. If the residual set is nonempty, invoke the hypothesis for exactly that set, fix a copy, and remove everything it covers. Use common $S$ and $`\delta`$ bounds. If the witnesses have different parameters, take the common upper size bound and common lower mean guarantee **after** applying the rate condition to each witness with its own mean parameter. A smaller common mean need not satisfy the stronger rate condition.

With $`L=\lceil16(r+1)/\delta\rceil`$, after at most $L$ copies the number left is bounded by

```math
2^r(1-\delta/16)^L\le2^r e^{-L\delta/16}
\le2^r e^{-(r+1)}\lt1.
```

It is an integer, hence zero. An empty start needs no copy. A false word in the interval has weight at most $`a+g`$ for **each** start $a$, since the interval has at most $`g+1`$ consecutive weights. A true word is covered at its own start. Take a binary OR of the copies, or constant zero for an empty list. For $`M\le(r+1)L`$ copies, at most $`M(S+r(r+1)+3)`$ gates suffice, including all duplication. In particular this gives the requested

```math
O\!\left((r+1)\left\lceil16(r+1)/\delta\right\rceil(S+N^2+r^2+1)\right).
```

Since $`N=O_p(r^p)`$, the common polynomial assumptions suffice for one polynomial bound. No promise is made outside the interval.

## Verification and replay

| Evidence | What it verifies |
| --- | --- |
| [Slice.lean](Slice.lean) | `symmetrize` and `oneBlock` prove the relabelling identity and comparison by the half-power moment. The only parent lemma used in this proof is `TableLaws.transport` in [Prefix.lean](https://github.com/amcnamara/research-complexity/blob/7bc0a89a223ed35823f8328540683ca382bbe0e3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws/Prefix.lean). |
| [Blocks.lean](Blocks.lean) | `budget` handles a list of blocks, an arbitrary bounded antitone payoff of the union, and the exact logarithmic rate condition. |
| [Seed.lean](Seed.lean) and [Move.lean](Move.lean) | `commonSeed` extends the inner permutations on disjoint zero blocks, reindexes the common seed space and selects one seed covering at least half the mean guarantee. |
| [Cover.lean](Cover.lean) | `cover` derives a finite cover by admissible acceptance sets from the residual hypothesis and the numerical budget. |
| [adverse.py](adverse.py) | Independent checks of sharp loss, pivot bias, joint seed frequencies, completion and threshold costs, and the boundary on the erasure rate. |

The formal parameter called a color in `Move.lean` records a group, the reserve or a singleton fixed coordinate. Its preserving permutations are exactly the independent within-group permutations, with fixed coordinates unchanged. In `commonSeed`, take the payoff to be $B$ on a high set and hidden set. Its mean assumption follows by restoring outside negatives and permuting the independent active masks. The hit identity follows because at a high pivot the genuine negative is already zero. These identifications with the signed circuit, its exact rejection and gate counts, the marked-group argument and the final OR across weights are hand proofs. Lean verifies the indicated finite steps under their stated inputs.

The parent [projection.py](https://github.com/amcnamara/research-complexity/blob/7bc0a89a223ed35823f8328540683ca382bbe0e3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws/projection.py) reproduced 10,662 passing guard cases and the two-proof example. The seven replayed Lean modules include both relevant parent modules. With Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and fatal warnings, the audited declarations report only `propext`, `Classical.choice` and `Quot.sound`.

The independent probe maximizes the masked mean minus the fixed-size mean over all 7,581 decreasing Boolean payoffs on three low zeros and two marked-group zeros at six rates. The indicator of any deficit attains the maximum in each case. This verifies sharpness for the abstract payoff comparison only. The probe checks 55,296 pairs of seeds and input words, and 325,044 completions on small templates with a separate test below the guard. The small templates test wiring identities only.

For the boundary test set $`\delta=2r e^{-m}`$ and use equality in the rate condition. The three feasible cases $`(v,p,m)=(45,4,13),(63,4,14),(48,5,14)`$ give rates $`20/23,21/41,22/1007`$. The test also uses rate one. It bounds the exact binomial losses by $`r/3^m\lt\delta/2`$. The control $`(32,4,12)`$ requires the impossible rate $`38/25`$.

Run from the repository root with the built Mathlib project at the pin above. The [runner](replay.sh) checks the imported source hashes and uses a temporary directory.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-lift
sh "$dir/replay.sh" ../math
python3 -B "$dir/adverse.py"
```

## Comparisons and decision

* [Rossman, Servedio and Tan, v1, Proposition 8.1](https://arxiv.org/pdf/1504.03398v1#page=25) uses a random projection preserving a disagreement probability. Here we need an inequality for hidden negative rails at a conditional lift and exact soundness of every seed.
* [Ikenmeyer et al., v2, Theorem 1.3](https://arxiv.org/pdf/1711.01904v2#page=3) equates monotone and hazard-free size for monotone functions. [Jukna, v1, Theorem 1](https://arxiv.org/pdf/2012.10976v1#page=6) uses absence of zero hazards to justify replacing negative inputs by one for an upward closure. Here a specified set of negatives goes to zero, with one-sided error on true lifts and exact rejection on a prescribed upper weight. Neither result supplies the masked entry.

I checked the cited preprint statements, program and historical searches for erasures, negative rails, projections and hazards, and references and citations under preprint and journal identifiers, including the conference identifier for Ikenmeyer et al. The local sources include S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 with changes through 2026-12-25 and Crossref to arXiv through July 2026. Some vectors and the local history index were stale. Several older records had no indexed outgoing references. The comparison is incomplete. I make no priority claim.

**Decision for `reuse`.** Accept the direct-entry implication for one subset and the conditional interval construction. The remaining question is whether each residual subset admits a sound entry with the required masked mean at common polynomial cost.
