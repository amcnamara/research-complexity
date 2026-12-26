# The width forced by small odd cuts

**Confirmed** for [the first inequality in (1)](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md) of `lb-host-scalar` at `a403ae5232a097f1a4327bcba91d4dcaafeba519`. This is a statement about the specified seed alone. For all sufficiently large primes $m$ and all integers $`4\le d\le c/2`$, if every odd cut has positive size at most $`2^d`$, then

```math
 u\ \ge\ \frac12\left\lfloor\frac{1}{2^{17}d\tau}\right\rfloor,\qquad \tau=k/m.
```

Here $h$ accepts a support in the prime field if and only if it contains the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ and that image has at least $`\lceil k/2\rceil`$ distinct values. Assume $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log_2 m)`$ and $`k/2-c\log_2m\ge\gamma k`$ for fixed $`\gamma\gt0`$. The same nondecreasing integer rank $r$ has minimum zero and maximum $u$ on the whole cube. For each $`0\le i\le u`$, the circuit for $`G_i=[2r+h\ge 2i+1]`$ may be independently redesigned. Count binary AND and OR gates once in a nonuniform DAG with free constants, wires and fan-out, arbitrary depth and no NOT. Computation is exact. All probability below belongs to the proof.

My [frozen test and prior exposure](../../results/lb-check-rise.json) include the earlier width and matching reviews and familiarity with the value-set seed, masks and rank comparisons. The first challenge was cancellation. Odd cuts recover $`r+h`$ by summing their answers. For example, $`r(X)=|X|-h(X)`$ is nondecreasing, and every cut becomes a weight threshold. But its width is $`m-1`$. The proof must use the **same** rank on all supports while allowing skipped levels. I checked this by counting paths that stay negative to the end. I also derived the needed special case of the weighted hitting estimate below.

## Image and mask estimates

Let $Y$ be the random image from uniformly chosen coefficients, including invalid images. For $`j\le c`$ prescribed distinct values, at most $`k^j`$ injections assign them to evaluation points. Interpolation gives probability $`m^{-j}`$ per injection. Thus the probability their set lies in $Y$ is at most $`\tau^j`$. Since $`k\le m`$ and $`c\ge2`$ eventually, the expected number of equal pairs is $`\binom{k}{2}/m`$. An invalid image requires more than $`k/2`$ pairs, so has probability at most $`(k-1)/m`$. These are the two facts used from [the pinned seed estimates](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/restriction.md#two-tests-for-a-leaf).

The mask parameters are those in the pin.

```math
 R=\lfloor 1/(8\tau)\rfloor,\quad p=2^{15}d\tau,\quad
 \eta=2^{-6d},\quad U=A\cup B.
```

Here $A$ and $B$ are independent product masks of density $p$. Uniformly over the stated range $`p=o(1)`$ since $`c\tau=O(1/\log m)`$, and eventually $`R\ge1/(16\tau)`$. A probability law on witnesses is called $R$-spread when the mass containing any fixed set $J$ is at most $`R^{-|J|}`$. For such a law of width at most $`2d`$, one mask contains a witness with probability greater than $`1-\eta`$. The cited [Sheshadri v2, Theorem 7, pages 11–12](https://arxiv.org/pdf/2608.07611v2#page=11) gives exactly the needed implication since

```math
 pR\ge 2048d\ge 256\log_2(4d/\eta).
```

Its hypotheses allow unequal weights and coincident sets. The strict probability conclusion is useful because the proposed compression uses a strict inequality.

### Direct check of this parameter range

Here is a slower width reduction than the dyadic fragment argument in that source. Use $`4d`$ independent masks of density $`q=p/(4d)`$. Their union has independent coordinates of density at most $p$. We have $`qR\ge512`$.

Maintain labeled witnesses with their original weights. Only delete labels or shrink their sets, preserving the upper bounds on **unnormalized** mass. At width cap $`w\ge1`$, keep every shorter witness. For each witness $W$ of size $w$ and fresh mask $X$, try deleting a single point so that $X$ together with the remainder contains some current witness. Use the family before any changes in this round. Call a label stuck if no deletion works.

A stuck $W$ is disjoint from $X$. Otherwise deleting an intersection point still covers $W$. Moreover every current witness contained in $`Z=X\cup W`$ must contain every point of $W$, since missing even one would permit that deletion. The cap $w$ forces equality. Thus $Z$ identifies $W$ and $`X=Z\setminus W`$, allowing multiple labels for the recovered set. For a fixed union $Z$ the stuck labels have total weight at most $`R^{-w}`$, and the ratio of the product probabilities of $X$ and $Z$ is $`((1-q)/q)^w`$. Summing over unions shows the expected stuck mass is at most $`(qR)^{-w}\le512^{-w}`$.

If the stuck mass exceeds $`4^{-w}`$, ignore this mask and leave the state unchanged. The conditional probability of doing so is at most $`128^{-w}\le1/128`$. Otherwise discard stuck labels, shrink each other full-size set as above, and decrease the cap by one. The total lost weight is at most $`\sum_{w\ge1}4^{-w}=1/3`$ since each cap is decreased only once. Covering a retained witness and adding back the successful mask covers an earlier witness. At cap zero there is positive weight on the empty set, so the union of the masks covers an original witness.

Give a live cap $w$ potential $`64^w`$ and a finished state potential zero. The conditional expected next potential is at most $`(1/64+1/128)64^w\le64^w/32`$. Consequently the probability of still being live at the end is at most

```math
 64^{2d}32^{-4d}=2^{-8d}\lt\eta.
```

This independently supplies the only external probabilistic bound needed by the pinned argument. It does not require a bound on the number of labels.

## The one-sided circuit test

Take any allowed positive DAG $H$ of size at most $`2^d`$ that accepts every valid image. I checked [the two local errors](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md#a-one-sided-estimate-at-small-density) separately. Keep inputs and constants exact. Represent each approximator by a monotone DNF of width at most $d$, using no terms for zero and the empty term for one. Applying either binary gate to its two approximators produces a DNF $f$ of width at most $`2d`$, by taking unions of term lists or pairwise unions of terms. Replace it by the DNF $D$ of all sets $S$ satisfying

```math
 |S|\le d,\qquad \Pr[f(S\cup B)=1]\gt 1-\eta.
```

These are deterministic objects for analysis. They use no additional circuit hypothesis.

**Gain on masks.** Given $U$, each coordinate in $U$ belongs to $A$ independently with probability $`1/(2-p)`$. On $`D(U)=1,f(U)=0`$, choose a matched term using $U$ alone. It survives in $A$ with probability at least $`2^{-d}`$. In the reverse conditioning, given $A$ with $`D(A)=1`$, select a term using only $A$. Its defining inequality and monotonicity bound the chance of $`f(U)=0`$ by $`\eta`$. Therefore

```math
 2^{-d}\Pr[D(U)=1,f(U)=0]
 \le\Pr[D(A)=1,f(U)=0]\le\eta.
```

The two selected terms can differ. Using the first selection as if it were independent of $B$ would invalidate the estimate.

**Loss on images.** Suppose $`E=\{f(Y)=1,D(Y)=0\}`$ has probability at least $`8^{-d}`$. On $E$ select a matched term $`T\subseteq Y`$ of $f$. Maximize $`R^{|S|}M(S)`$ over all subsets, where $`M(S)=\Pr[E,S\subseteq T]`$. The empty set gives at least $`8^{-d}`$. A maximizer has positive mass, so $`|S|\le2d\le c`$. The image estimate bounds the objective by $`(R\tau)^{|S|}\le8^{-|S|}`$, giving $`|S|\le d`$ even at equality. Condition on $E$ and $`S\subseteq T`$. For $J$ disjoint from $S$ the probability that $`T\setminus S`$ contains $J$ is $`M(S\cup J)/M(S)\le R^{-|J|}`$. For intersecting $J$ it is zero. A fresh mask therefore hits a remainder with probability greater than $`1-\eta`$. This makes $S$ a term of $D$, contradicting the positive mass where $`S\subseteq Y`$ but $`D(Y)=0`$.

**Charging the DAG.** At the earliest gate underestimating its true bit on an image, neither child underestimates. Thus $f$ is true and the replacement loses. For the earliest overestimate on a mask, neither child overestimates, so $f$ is false and the replacement gains. This charges at most $`2^d`$ events of each type, including with shared children. A bare output wire has no such events.

The output approximation hits $Y$ with probability at least $`1-(k-1)/m-2^{-2d}\ge1/2`$ eventually. Conditional on that hit, take a matched output term. For every nonempty $J$ of size at most $d$ its containment probability is at most $`2\tau^{|J|}\le R^{-|J|}`$, and larger sets are impossible. Apply the hitting bound to this law using $A$ alone. Adding the gain estimate gives

```math
 \Pr[H(U)=0]\le\eta+2^{2d}\eta=\eta+2^{-4d}=:\epsilon.
```

## A single negative path

Use $`a=\lfloor1/(4p)\rfloor`$ independent rounds, each adding a fresh copy of $U$ to the current support, starting empty. At background $X$ use $`H(Z)=G_{r(X)}(X\cup Z)`$. Substituting ones is free. Every valid image gives $`h(X\cup Z)=1`$ and $`r(X\cup Z)\ge r(X)`$. Thus the conditional rejection probability given the past is at most $`\epsilon`$. The comparison itself can depend on the entire past through $X$.

Let $F$ count rejections in all rounds. Then $`\mathbb E F\le a\epsilon`$ without any independence of the cut outcomes. The final support has independent coordinates of density $`1-(1-p)^{2a}\le 2ap\le1/2`$. A union bound over the coefficient choices gives

```math
 \Pr[h(X_a)=1]\le m^c 2^{-k/2}\le2^{-\gamma k}.
```

If $`a=0`$ the claim is immediate. Otherwise the probability of either a positive endpoint or $`F\ge a/2`$ is at most $`2^{-\gamma k}+2\epsilon\lt1`$ eventually, uniformly even at $`d=4`$. On a path avoiding both events every support is negative by monotonicity. Each accepted comparison forces the next integer rank to exceed its previous value. Rejections never lower the rank. At rank $u$ every negative extension forces a rejection. Empty rank levels require no visit. Hence $`u\ge a-F\ge a/2`$ on this path, and $`4p=2^{17}d\tau`$ gives the stated floor exactly.

This checks [the iteration](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md#iteration-on-the-original-coordinates) without conditioning the fresh masks on a negative endpoint. It avoids multiplying the per-round error by the number of rounds in a bound on the probability of any failure.

## Evidence and limits

* [Shrink.lean](Shrink.lean) checks recovery of the two sets (`identify`), the weighted charge for one union (`oneUnion`) and the conditional trial count (`fourRounds`). In `oneUnion` write the trial density as $`A/B`$, with the two product weights on a common integer scale. In `Trials` repeat each mask outcome by its integer weight, so a live node has the same total number of children at every history. A stopped subtree at width zero contributes no misses. The potential argument allows different subtrees after every outcome. The identification of these counts with the product law, the mass invariant and the remaining proof are by hand.
* Run `python3 -B paths.py` here. [The independent tests](paths.py) enumerate 1,023 weighted families on four points, with 430 of 1,074 stuck unions having multiple labels. They evaluate field images at primes three and seven, including invalid images and collisions. All 719 normalized monotone ranks of maximum at most three on three inputs were tested for two and three rounds, plus 15 controls on seven inputs for two rounds. The 659,904 weighted paths include jumps, early saturation and cancellation. The two-round moment bound certifies a useful negative path for 106 and eight ranks respectively. These tiny cases test the implications only. At prime three a support missing one bit rejects the current cut with probability $`16/25`$ for the masks used. An initial test expecting a useful uniform small-error bound there failed. The retained check uses the exact first moment and records that the three-round bound is vacuous.
* I replayed [rise.py](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.py) with `git show REV:PATH | python3 -B -` at the pin. It reported 2,538 compressions, 4,505 maximizing choices and 22,743 rounds. From the repository's `lean` directory use `LEAN_PATH='' lean --trust=0 -DwarningAsError=true PATH` with Lean 4.19.0, or pipe `git show REV:PATH` to that command with `--stdin` in place of the path for [Rise.lean](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/Rise.lean). The three declarations in each file printed only `propext` and `Quot.sound`, plus `Classical.choice` for `identify` and `selectCore`. The pinned file checks core selection, the split arithmetic and summation given the step bounds. Neither file formalizes the entire theorem.

**Comparison.** [Cavalar, Kumar and Rossman v2, Lemmas 2.3–2.5 and 2.10](https://arxiv.org/pdf/2012.03883v2#page=6) give the image tests and a closure estimate. I checked [Sheshadri v2](https://arxiv.org/abs/2608.07611v2), revised December 16, 2026, against the [ledger](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/metrics/2026-12-25-circuits/documents.tsv) hash `62cea946dbb731e32a72452f09ceb608855982ab0581ddb22f4a631ddbb7c8f8`. Its Lemmas 6 and 16 and Theorems 7 and 17 give fragment, compression, hitting and disjoint-copy comparisons. The pinned claim needs a vanishing density on the **same** coordinates and the cut at the current rank. The prior [sampling comparison](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md) uses a fixed density. The [alternating law formulation](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) includes even cuts. Those are unnecessary here because monotonicity of $r$ is given.

I checked the programs and public indexes, primary PDFs, title searches and both directions of the academic citation graph under the arXiv and DOI records. S2AG CS v2 is dated 2026-11-10, with citing CS works since 2020, Crossref links through July and arXiv metadata through 2026-12-25. The S2AG entry for Sheshadri's identifier displayed a different title, so I relied on the v2 PDF for its statement. Citation coverage and priority remain unresolved.

**Boundary.** No additional hypothesis on even cuts, auxiliary signals, or shared implementations was used. The first missing implication for an application is that it supplies this common rank and all these exact odd cuts at the claimed cost. This check gives no verdict on other results in the parent directory or subsequent publications.
