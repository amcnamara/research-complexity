# Signed outside tests up to the ratio of witness length to log price

**HOST · family · candidate bound.** Write $`L=\log_2 n`$ and take the [fixed seed, full strip and both promises](reserve.md#target-and-model). For every fixed price exponent $A$ there is $`\epsilon_A\gt0`$ such that **no polynomial cover** of price at most $`n^A`$ can use the following form. In each term use its own prescribed partition. Each clause may be any one of the following.

* An arbitrary Boolean constraint on **a whole region together with any $`u\le\epsilon_A k/L`$ additional positions anywhere**. The extra positions can be different in every clause. Both signs and all ways of combining those bits with the regional word are permitted.
* An arbitrary predicate of one whole region in disjunction with **any number of positive literals anywhere**.
* A signed disjunction on the raw inputs, of arbitrary width.

All three can occur in the same term. The first type includes any mixed clause in which all atoms outside a main region together read at most $u$ positions. The actual source charges all descriptions, membership data and wiring under [its prescribed price](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). For this obstruction grant free computation within a clause on its specified inputs, retaining the bounds on terms and clauses. This range is of order $`(\log_2 m)^{3/2}`$. The [control at the same order](#a-limit-on-the-uniform-cover-estimate) shows why the constant in a certain intermediate estimate must depend on the price. It is not a matching construction for the seed.

More generally the [groups of the signed extension](extension.md#larger-signed-tests-without-the-separate-parity-and-vector-systems) can replace single regions in the first two types. Long clauses of the second type may use negative outside positions as there. In every successful cover some one required winner forces every accepting term to have $`\Omega(k/c_0)`$ groups needing more than $`\lfloor mc_0/(4096k)\rfloor`$ such negative positions each. Here $`c_0=\lceil 2^{32}(A+1)L\rceil`$, enlarging $A$ once to allow the $`2^u=n^{o(1)}`$ expansion of each short constraint. The original polynomial degree bound $c$ is unchanged and $`c_0=o(c)`$.

There are two improvements over [the preceding bound](extension.md). We use the probability of **missing** every bad extension at a larger density. Also, one switching estimate tests all completions on the exterior image at once. This avoids paying for every partial guess of that image in the probability of a large cover cost.

## Repeating a fragment step

Compare the [TABLE retry argument](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/spread.md#retry-without-accumulating-too-much-loss) for the mass left in a spread distribution. We found that comparison after deriving this estimate. Here the hypothesis is about the cost of an integral cover of bad changes. We charge the distinct large fragments themselves and use the remaining trials to force a large hitting set on a fresh restriction.

Let $`\mathcal E`$ be a family of nonempty subsets of size at most $u$ of a finite set. A cover is a collection of sets such that each edge of $`\mathcal E`$ contains one of them. Fix a price $`0\lt\sigma\lt 1/4096`$ per position, so that a cover costs $`\sum_F\sigma^{|F|}`$. We include the argument for the tail version we need. The minimum-fragment step is from [Park and Pham, v2, Lemma 2.1, pp. 4–5](https://arxiv.org/pdf/2203.17207v2#page=4). Compare the product-measure cost lemma of [Bryan Park and Jan Vondrák, v1, Lemma 1](https://arxiv.org/pdf/2306.12576v1#page=2).

Suppose there is no cover costing at most $`1/2`$. For any integer $`s\ge 2(1+\lfloor\log_2 u\rfloor)`$ the union of $s$ independent Bernoulli sets of density $`4096\sigma`$ misses containing a whole edge with probability at most $`2^{-s/2}`$.

To see this, keep a current family initially $`\mathcal E`$ with current size bound $j$, initially $u$. At one trial use a fresh set $W$ of that density. For each current edge $E$ take a set $`T\subseteq E`$ of minimum size such that $`W\cup T`$ contains a current edge. It is disjoint from $W$. Collect the distinct fragments $T$ with $`|T|\gt j/2`$. Their expected cost is at most $`2^{-5j}`$. Indeed for each fixed $`Z=W\cup T`$ select a single current edge within $Z$ whenever one exists. Every possible $T$ at that $Z$ lies within the selected edge by minimality, so there are at most $`2^j`$ choices. Each determines $`W=Z\setminus T`$. Its probability times $`\sigma^{|T|}`$ is at most the probability of $Z$ times $`4096^{-|T|}`$. Sum over $Z$.

If the cost exceeds $`2^{-j-1}`$, discard the trial without changing the family and try again. The conditional probability of this is at most $`2^{1-4j}\le1/8`$. Otherwise pay for the large fragments and replace the family by the remaining fragments with $j$ reduced to $`\lfloor j/2\rfloor`$. A cover of these remaining fragments together with the paid fragments covers the old family. Every new fragment together with the union of exposures so far contains an original edge, by induction. The total paid is at most $`\sum_{j\ge1}2^{-j-1}=1/2`$ since paid steps strictly reduce $j$.

When the size bound reaches zero we must have the empty fragment, since an empty family would give a cheap cover. The exposed union then contains an original edge. There are at most $`1+\lfloor\log_2 u\rfloor`$ successful reductions needed. Failure to finish in $s$ trials requires at least $`s/2`$ discards, of probability at most $`2^s(1/8)^{s/2}=2^{-s/2}`$. It is important that a discarded trial does not advance the size bound.

### A random restriction with no short hitting set

Let $`M'`$ be a Bernoulli mask of density $`\delta`$ and put $`s=\lfloor\delta/(8192\sigma)\rfloor`$ satisfying the previous lower bound. Keep each member of $`M'`$ independently with probability $`1/2`$. This thinned mask has product density $`\delta/2`$, at least the density of the union in the last estimate, so it misses all edges with probability at most $`2^{-s/2}`$. If the edges contained in $`M'`$ have a hitting set of at most $`s/4`$ positions, the half-sample misses all edges with conditional probability at least $`2^{-s/4}`$ by omitting the hitting set. Therefore except with probability at most $`2^{-s/4}`$ **every** hitting set for the edges contained in $`M'`$ has size greater than $`s/4`$.

## Test every completion of the exterior image at once

Keep $`\rho=k/m`$, $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. We will take three large fixed constants in order, $`R_0`$, $`H_0`$, then $`K_0`$, before choosing $`\epsilon_A`$ small enough. Use [the original background draw](raw.md#a-small-live-reserve-inside-the-larger-pool) including its large mask, but thin to density

```math
 \theta=R_0\rho
```

in place of $`\sqrt{\lambda}\rho`$. This is below $`m^{-1/8}`$ eventually. The pool and conditioning to obtain the winner have not changed.

For a group $U$ and the trial inside word from [the extension argument](extension.md#simultaneous-availability-on-all-trial-words), let $`g_Z`$ be the conjunction of the activated short clauses on the exterior. Substitute all $C$ positions using the size guess. At a passing exterior $Y$ on the remaining positions let $`\mathcal E_Y`$ consist of the minimal sets of zeros one can turn to ones to make $`g_Z`$ false. Each has size at most $u$ since one false clause suffices. We want a cover of cost at most $`1/2`$ at price

```math
 \sigma=H_0\rho .
```

The new estimate holds for **all passing completions** of the exterior on $`S\setminus(U\cup C)`$, with the exterior off that set fixed from the background. In particular it holds after forcing the partial guess $D$ of [the previous tree](extension.md#correct-a-false-pass-by-guessing-some-new-pivots). To use such a cover there, keep only sets contained in some minimal edge. All their positions are currently zero, hence outside $D$.

Fix $`U,C`$, the inside background, the thinned mask in $U$, a guess for $`|K|`$ and the actual inside pivot guess $`T\subseteq U`$ of size $`t\le c_0/8`$. Thus $`J\cap U`$ and every trial $Z$ there are known. We require $`T\subseteq S`$ **jointly** with any error, exactly as in [the activated switching estimate](outside.md#a-short-path-for-each-activated-exterior). Take a fresh product mask $`M'`$ of density

```math
 \delta=1/(4096u)
```

on positions outside $`U\cup C`$. If some passing completion has no cheap cover, choose the first such $Y$ **before** drawing $`M'`$. It agrees off the exterior image with the fixed background. Every decision tree for $`g_Z`$ with the exterior image and $`M'`$ both live must at $Y$ query a hitting set of the edges in $`M'`$. Otherwise a missed edge changes the answer without changing the path. By the preceding estimate, with conditional probability at least $`1-2^{-s/4}`$ the depth must exceed $`s/4`$, where $`s=\lfloor\delta/(8192\sigma)\rfloor`$.

Set $`a_*=\lceil K_0 c_0\rceil`$. Choose $`\epsilon_A`$ small enough that $`s\ge4a_*`$ for all allowed $`u\ge1`$. This is possible since $`m/k^2=\Theta(1)`$, $`c_0=\Theta_A(L)`$ and $`u\le\epsilon_A k/L`$. In particular $`s\gg\log(2u)`$ and $`t+a_*+u\le c`$ eventually. On the other hand, apply the [biased decoder](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#decoding-without-seeing-the-live-set) at depth $`a_*`$, without truncation, to the restriction with both sets live. A joint inclusion on a specified $j$-set outside $`U\cup C`$ costs at most $`\rho^t(\rho+\delta)^j`$ for $`t+j\le c`$. This uses the unconditioned polynomial and independence of the fresh mask. The independent exterior bias meets the decoder's requirements. The per-query factor satisfies $`512u(\rho+\delta)\le1/4`$ eventually, with overshoot at most $u$. Thus the probability of the image requirement and depth at least $`a_*`$ is at most $`2\rho^t4^{-a_*}`$. It follows that the joint probability of the image requirement and **any** passing completion without a cheap cover is at most $`4\rho^t4^{-a_*}`$.

## Costs with a reserve of constant multiple of the witness length

We detail how the last bound enters the [signed extension proof](extension.md). The original cap on group size uses $`c_0`$ and $`\eta=2^{-21}`$. Retain the separate signed CNF. The lower bound in this note does not require the growing-width parity and vector systems.

* The initial activated switching calculation still works, with the live-set parameter at most $`(2+R_0)\rho`$. Now $`c_0(2+R_0)\rho=O_{A,R_0}(\lambda^{-3/2})`$. In particular the depth $`r=\lceil8c_0/\nu\rceil`$, pivot caps, and $`r'=\lceil2^{26}c_0/\nu\rceil`$ incoming query bound hold as [before](extension.md#larger-signed-tests-without-the-separate-parity-and-vector-systems). Their errors still pay for all terms. This gives $`\Omega(k/c_0)`$ eligible groups in each accepting term with $`\eta c_0\le t\le c_0/8`$.
* We may impose $`|J\cap U|\le 3 R_0 c_0`$ simultaneously. The reserve has mean at most $`R_0 c_0/4096`$ in a group, and a binomial tail pays for the polynomial lists for $`R_0`$ sufficiently large. The cost of describing queries within this enlargement is $`2^{o(c_0)}`$ since $`r'=O(c_0/\nu)`$ and $`R_0`$ is fixed.
* In the preceding all-completions bound, summing $`\rho^t`$ over $T$ costs at most $`\exp(c_0/4096)`$. The number of trial columns is at most $`2^{3R_0 c_0}`$. Terms, groups, and numerical guesses cost $`2^{O_A(L)}`$ altogether. There is **no** sum over partial exterior guesses. Thus $`K_0`$ sufficiently large, chosen after $`R_0,H_0`$, gives error at most $`2^{-c_0}`$ for availability of all the cheap covers.
* Run the [same guessing tree](extension.md#correct-a-false-pass-by-guessing-some-new-pivots) using those covers, on any eligible group with few long negative positions. The starting guesses include all pivots on long negative positions of that group and all other exterior pivots read by its accepting path. Their weighted cost is at most $`\exp(c_0/4096)(r+1)(\mathrm e k/r)^r=2^{O(c_0)}`$ since $`\log_2(k/r)=O(\nu)`$. All guesses are disjoint from the inside pivots. Along a successful continuation only new actual pivots are guessed. Stop after at least $`\lfloor c_0/4\rfloor`$ new guesses. Overshoot is at most $`u=o(c_0)`$. The total mass of outputs at price $`\rho`$ is at most two and the mass of stops is at most $`2H_0^{-\lfloor c_0/4\rfloor}`$ by the child cost inequality at the higher price.
* The [reserve reconstruction](extension.md#pay-for-the-tree-before-revealing-the-image) now pays $`(\rho/\theta)^t=R_0^{-t}`$. Each ordinary node outputs one possible $T$. At a stop pay for every possibility, at most $`\binom{\lfloor 3R_0 c_0\rfloor}t`$. For some fixed $`D_A`$ the total bound, taking the maximum over eligible $t$, is
```math
 2^{D_A c_0}
 \left(R_0^{-\eta c_0}
       +H_0^{-\lfloor c_0/4\rfloor}(3\mathrm e/\eta)^t\right).
```
Here $`D_A`$ can be fixed independently of $`R_0,H_0,K_0`$. Its contributions are the starting guesses, the polynomial lists, a fixed factor two and the $`2^{o(c_0)}`$ records for each fixed $`R_0`$. Choose $`R_0`$ large enough first, then $`H_0`$ large enough that both terms with their prefactor are at most $`2^{-c_0}`$. Choose $`K_0`$ and then $`\epsilon_A`$ as specified above.

These errors and the original switching and group exceptions remain negligible after the $`2^{o(L)}`$ conditioning cost. A successful cover would have to accept the winner, giving the claim. The argument uses rejection of the losing replacements throughout, in particular in choosing children when the provisional inside word differs from the true one.

## A limit on the uniform cover estimate

At width $`u=\lceil k/L\rceil`$ there is a fixed polynomial-price menu using **actual allowed atoms** such that on **every** input in the strip one of its terms passes yet has no cheap cover of bad exterior extensions, even after the deletions below. Thus ruling out these failures simultaneously from polynomial price alone, with no dependence on the exponent, would be false. This tests the intermediate bound on all completions. The menu accepts the required losers too.

Fix any one allowed main region in a group $U$ as above. Use $`a_{\rm ext}=m-|U|=(1-o(1))m`$ exterior positions. An exterior of weight $b$ from an input on the strip satisfies

```math
 a_{\rm ext}/64\le b\le a_{\rm ext}/8
```

eventually. Set $`d=\lceil4(k+m/k)\rceil`$. For **every** exterior word $Y$ of such weight we will have a passing conjunction of negative clauses of width $u$ with at least $d$ pairwise disjoint clauses each having just one missing position, meaning a single zero of $Y$ on its support.

For one weight draw a uniform subset of size $u$ in the exterior and let $`p_0,p_1`$ be the probabilities that it contains no zeros and exactly one zero of $Y$ respectively. Then

```math
 128^{-u}\le p_0=\binom bu/\binom{a_{\rm ext}}u\le 8^{-u},
 \qquad p_1/p_0=\frac{u(a_{\rm ext}-b)}{b-u+1}\ge u.
```

Draw $`M=\lceil8d/(up_0)\rceil`$ such sets independently, forbidding all ones on each. The probability of passing is $`(1-p_0)^M\ge\exp(-2Mp_0)=2^{-O(L)}`$, since $`d/u=O(L)`$. Conditional on passing, the sets are still independent with their individual conditioned laws. At least $2d$ have one zero with probability tending to one, by a binomial lower tail of mean at least $8d$. Conditional on their locations in the list, the first $2d$ such sets each choose their one zero uniformly among the absent positions and their $`u-1`$ ones uniformly among the present positions, independently between sets.

The expected number of intersecting pairs in that sample is $`O(d^2u^2/m)=o(d)`$ by the bounds on $b$. Except with probability tending to zero there are fewer than $d$ intersections. Removing one endpoint per intersection leaves $d$ disjoint clauses. Thus the joint passing and disjointness event has probability at least $`2^{-C L}`$ for some fixed $C$. Take $`\lceil 2m\,2^{C L}\rceil`$ independent attempts. The chance a particular exterior has no successful conjunction is at most $`e^{-2m}`$, so a union bound works even over all $`2^m`$ possible words. Take the union of the lists for the at most $m$ possible weights.

For the mixed form, add to every clause of such a conjunction the test that the main region has a specified parity. Include both choices of this parity as separate terms. The test is an allowed membership set of the count modulo $m$, because the region has size less than $m$. On any word select the term whose added predicate is false and whose exterior conjunction succeeds as above. This ensures the displayed clauses really are activated. The two choices also make clear why this OR is not a separator. There are $`2^{O(L)}`$ terms, $`M=2^{O(u+\log m)}`$ clauses per conjunction and a polynomial in $m$ cost per clause even with the repeated parity table, coefficients, signed literal occurrences and wiring. The partitions and all weights fit the same $`n^{O(1)}`$ budget.

The selected exterior conjunction stays true upon deleting any at most $k$ ones. Only $k$ disjoint clauses can lose a supporting one. Even excluding any further $k$ positions from allowed additions, at least $`d-2k`$ different singletons remain that turn the conjunction false. In particular this applies to provisional exteriors obtained by deleting unguessed pivots and keeping the positions of $C$ fixed. Already guessed pivot positions are ones. Every cover by nonempty sets must include all those singletons. Even at the smaller price $`\rho=k/m`$ their total cost is at least $`(d-2k)\rho\gt1/2`$. The obstruction works on trial words with the **actual** inside column, for this selected term. There is no inference that every accepting term needs expensive extensions, and the example could be simplified if only its OR were of interest.

Compare [SYNTH on residual functions](https://github.com/amcnamara/research-complexity/blob/2087bbfc04dfb151c2265be82787024e1cec73a4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md). Even a single negative outside literal per clause can already defeat a small list based on accepting mass alone. Our obstruction at that width uses the rejection promise and weighted extension covers, without an assumption on how many different activations a term has. The present adverse example concerns **those covers** at larger width, a different inference from counting activations.

## Checks

[Fragment.lean](Fragment.lean) proves the containment used to encode a minimum fragment, lifting of covers through a reduction and the mandatory singleton cost at the level of individual members. The three reports used at most `propext` and `Quot.sound`. [Extension.lean](Extension.lean) supplies the path-hit implication and tree cost estimate. Run `python3 -B fragment.py` here. The [finite control](fragment.py) checks the fragment bound on 960 masks, 3,392 successful reductions and 263 retries at a separate larger test price, 1,536 thinning comparisons, 1,458 deletion and exclusion cases, and 60 comparisons of the one-missing to zero-missing counts. The estimates and their combination with the common winner are hand proofs. The order comparison is about the all-completions cover estimate, leaving larger widths and multiple unrestricted regional predicates in one clause open. No independent verification or priority claim.
