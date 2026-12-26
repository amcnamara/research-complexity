# The smaller scope sets the exact leading list cost

SYNTH · candidate for [family](../../../../../../OBLIGATIONS.md). Use [the winner law, notation and definition of coverage](address.md#the-part-of-the-planting-law-used-here), including the full-slice implication in (1). We allow a wider raw clause in this comparison. The result applies to the **positive outside literal** syntax in [HOST's direct rejection argument](https://github.com/amcnamara/research-complexity/blob/a9058b2757970643ba2f9001f8ea8fafd047019a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/outside.md). These two conclusions are compatible. A term can require a large list even when it accepts almost every winner together with **every** one-exchange neighbor of that winner.

## Scope theorem

Fix the original partition and two permitted sets of positions $D$ and $V$. All raw disjunctions read positions in $D$, and each regional predicate reads positions in the intersection of $V$ with one region. These are upper bounds on supports. Put
```math
d=\min\{|D|,|V|\},\qquad
h=H_2(\sigma)=-\sigma\log_2\sigma-(1-\sigma)\log_2(1-\sigma).
```
Take $`d/L\to\infty`$, including the scale $`d=\Theta(c\nu)`$. For fixed $`A\ge1`$, price at most $`n^A`$ and $`\mu(F)\ge n^{-A}`$, the worst minimum list size at half the accepting mass satisfies
```math
\max_F\log_2 M(F)=(h+o(1))d . \qquad (9)
```
The upper bound permits signed raw literals and arbitrary local predicates. The lower bound needs only **positive** raw literals, or only negative ones, in disjunctions of width at most $`w=\lceil\lambda^2\rceil`$. One scalar modular sum and a membership set suffice at each regional occurrence. There is a single term of price $`n^{o(1)}`$. For any fixed $`C_0\ge1`$ we can require
```math
\Pr_{X\sim\mu}[F(Y)=1\text{ for every }Y\text{ within Hamming distance two of }X]
\ge 1-m^{-C_0}. \qquad (10)
```
For disjoint $`D,V`$, even arbitrary rectangles need the same leading exponent when we merely require that each rectangle intersect the weight slice inside the term. Use any fixed division of the remaining positions between the sides. The example works for all those divisions. The case of interest has no overlap or duplicated information. We treat overlap separately at the end for the prescribed residual rule.

In particular take $V$ to be one largest region and $D$ all other positions, or reverse the two. The exponent is $`(h+o(1))|V|`$ in the first orientation, the same after reversal. It is $`\Theta(L^2/\ell^2)`$, despite the larger side having $`\Theta(\ell^5)`$ times as many positions. More generally at any fixed relative distance below the threshold $`d=2^{-19}c\nu/h`$ the proposed list suffices. Above it, at fixed relative distance, density alone fails. For $`d=O(L)`$ enumerating all $`2^d`$ assignments already suffices. We do not settle the transition within lower order terms.

## Local estimates under the successful draw

We give the uniformity needed to choose a different small side in each word of a rectangle. Let $J$ be any predetermined set of size at most $`2d`$, and work before conditioning. Write $`U=C\cup S`$ for the possible changes to the product background $Z$ as in [equations (3) and (4)](address.md#the-part-of-the-planting-law-used-here). Except with probability $`2^{-\omega(L)}`$,
```math
|U\cap J|\le d/\lambda . \qquad (11)
```
This is automatic for $`d\ge 2k\lambda`$. Otherwise use $`t=\min(c,\lceil d/\lambda\rceil)`$ in (3), obtaining a bound $`(4\mathrm e dk/(mt))^t`$ by a union bound. Since $`d\le2k\lambda`$ and $`c=\Theta(k/\lambda)`$, the base is at most $`O(\lambda^2 k/m)`$ and $`t\lambda=\omega(L)`$.

For fixed $`C,S`$ meeting (11), any event on $J$ realized on success requires $`Z_{J\setminus U}`$ to have a completion to that event. The conditional product probability of one such completion on $`J\cap U`$ is at least $`64^{-d/\lambda}`$. Also the likelihood ratio of the bias $`\beta`$ law to the bias $`\sigma`$ law on $J$ is at most $`(m/(m-k))^{2d}=2^{O(dk/m)}`$. Thus for **any** set $E$ of assignments on $J$,
```math
\Pr_{\mu}[X_J\in E,\ (11)]\le
2^{O(d/\lambda)+o(L)}\Pr_{\sigma}[Z_J\in E]. \qquad (12)
```
Here the right side uses independent bits of bias $`\sigma`$, and the left side retains the latent plant when referring to (11). We used $`\Pr(\mathcal S)\ge 2^{-o(L)}`$ only after bounding necessary events. The exception to (11) still costs $`2^{-\omega(L)}`$ after conditioning. It will be charged **once**, independently of the list.

Let $`\eta=\max\{(L/d)^{1/4},\lambda^{-1/4}\}`$. For any fixed family of at most $`2^{O(d/w)}`$ subsets of $J$ of sizes $`d'=(1-o(1))d`$, simultaneously all have relative weight in $`[\sigma-\eta,\sigma+\eta]`$ except with probability $`2^{-\omega(L)}`$ under $`\mu`$. Indeed the product tail is at most $`2\exp(-2\eta^2 d')`$ per set, and $`\eta^2 d\gg L+d/\lambda`$ with ratio tending to infinity. Each particular typical assignment of length $`d'`$ has product mass $`2^{-(h+O(\eta))d'}`$ by multiplication. The constants are uniform over the strip.

**Upper bound.** Take $J$ to be the smaller side. List just the typical assignments, numbering at most $`2^{(h+O(\eta))d}`$. For an assignment to $V$ take the conjunction of the raw clauses with false regional test. For an assignment to $D$ take the conjunction of **all true** raw clauses. Either covers every accepting input having that assignment, since any unguaranteed raw clause must have a true regional test there. These are legal subcollections, as checked by `regionalIdentifier` and `rawIdentifier` in [Residual.lean](Residual.lean). The discarded mass is $`o(n^{-A})`$. When the two sides are disjoint, each resulting covered set is a rectangle intersected with the slice. This also gives the upper bound for that version.

## Dense example for disjoint scopes

Let $g$ be the number of original regions. Take $T$ disjoint pairs of words, with a raw word and a regional word of length $w$ in each pair. Require each regional word to lie in a single fragment $H$, the intersection of an original region with $V$. Use only fragments of size at least $`w+3`$. By packing separately in each fragment we can take
```math
d'=Tw=d-O((g+1)w)=d-o(d),
```
since $`g=O(\ell^5)`$. Use these as the **main** pairs for counting. To exercise the larger scope too, form all full words in $D$ and all full words in the eligible fragments. Match the first $T$ of each type as above and pair any remaining words on the larger side with a reused first word on the other side. There are at most $m$ pairs in all. Predetermine the regional words. The order of the raw positions will be chosen shortly. Call a raw word admissible if its relative weight differs from $`\sigma`$ by at most $`4\eta`$.

**Fixing the raw words.** There is an order of all positions in $D$ in which, except on $`o(m^{-C_0})`$ of the winning law, every raw word has relative weight within $`3\eta`$ of $`\sigma`$. Indeed their total relative weight is within $`\eta`$ with the exception proved above, now using (11) and (12) with size parameter $`|D|\ge d`$ and $`J=D`$. The tolerance at that parameter can only decrease. For any such assignment, a random permutation makes each word a sample without replacement. Its distribution is that of a block of independent bits at the actual overall density, conditioned on the correct total count across $`|D|`$ positions. The count is modal and has probability at least $`1/(|D|+1)`$. The union of failure probabilities is thus bounded by $`2m(|D|+1)\exp(-2\eta^2w)=m^{-\omega(1)}`$. Average and fix the order. A change of two input bits still leaves all words admissible on this good set.

**Sparse forbidden pairs.** Let $`Q=2^w`$ and put
```math
B_*=\sum_{i=0}^{\lfloor 8\eta w\rfloor}\binom wi,\qquad
\delta=m^{-C_0-6}/B_*,\qquad
R=\lceil m^{C_0+8} B_*\rceil.
```
Both $`\log_2 B_*`$ and $`\log_2 R`$ are $`o(w)`$ by the binomial bound and $`\lambda=o(w)`$. An admissible raw word has at most $`B_*`$ admissible supersets in the bitwise order, and at most that many admissible subsets. This is the reason a one-sided raw clause will suffice.

For each $`t\in\{0,1,2\}`$ choose a random table $`E_t`$ on admissible rows $u$ and **all** $Q$ columns $v$, marking each entry independently with probability $`\delta`$. With probability tending to one every rectangle with at least $R$ rows and at least $R$ columns contains a mark in each table. The failure probability is at most
```math
3 Q^{2R}(1-\delta)^{R^2}\le 3\exp(2wR\ln 2-\delta R^2)=o(1).
```
Only the existence of these three tables is needed. The same tables can serve all the word pairs.

Write $a$ for the raw word and $z$ for the regional word on positions $W$ of fragment $H$. For this pair use the additional regional value
```math
t_H=\sum_{j\in H\setminus W}x_j\bmod 3 .
```
For each mark $`(u,v)\in E_t`$ include the clause
```math
\left(\bigvee_{j:\ u_j=0}a_j\right)
\ \lor\ [\,z\ne v\text{ or }t_H\ne t\,]. \qquad (13)
```
The raw part fails precisely on $`a\subseteq u`$. To use only negative literals, take $`\bigvee_{j:\ u_j=1}\neg a_j`$ instead. Then it fails precisely on $`a\supseteq u`$, with all bounds unchanged. The regional part has every coordinate of $H$ essential. There are at least three extra bits, enough to attain any residue even after singling out one of them. The predicate can be evaluated by membership after the single scalar sum
```math
(b+1)\mathop{\mathrm{dist}}\nolimits(z,v)+\sum_{j\in H\setminus W}x_j
```
where the distance is Hamming distance. It is affine in the input bits for fixed $v$. Absorb the constant into the membership set modulo $m$. The unreduced value lies between zero and $`(b+1)w+b\lt m`$ eventually, because $`m/b=\Theta(\ell^5)`$. Below $`b+1`$ the value records the extra sum when the word matches. The other values always pass. Even expanding the tables and charging every occurrence, all data, coefficients and wiring cost at most $`m^{O(1)}Q^2=n^{o(1)}`$ bits.

For any fixed input with all raw words admissible, some false clause requires a mark among at most $`mB_*`$ entries. This observation needs no independence between the two words, their contexts or different pairs. For a good winning input as above, the chance of any false clause within distance two is at most $`(m+1)^2mB_*\delta=o(m^{-C_0})`$. Average over the law and apply Markov's inequality to fix tables satisfying both (10) and the rectangle property. Each position in a full raw word occurs as a literal. For either prescribed bit at its index there are more than $R$ admissible rows eventually, by taking weight $`\lfloor \sigma w\rfloor`$ and using the binomial estimate. Some such row has a mark. Each participating fragment is read in full by its predicate occurrences. Thus all except $`O((g+1)w)=o(d)`$ positions on the two sides occur, even for very unequal sizes.

On the mass in (10) a losing exchange can delete one pivot in $K$ and add a point of $`P\setminus X`$. Such a point exists since $`|B\cup C|=p`$ and $`K\ne\varnothing`$ is outside $P$. The new input omits a pivot within $`P\cup K`$, and misses at most one witness position.

## Cost of covering the example

For any predicate $G$ let $I$ consist of all indices with $`G\Rightarrow r_i`$ on the slice. Every point covered by $G$ belongs to
```math
\left\{x_D:\bigwedge_{i\in I} r_i\right\}
\times
\left\{x_V:\bigwedge_{i\notin I}p_i\right\}. \qquad (14)
```
Unused bits are free. This is a rectangle contained in $F$ everywhere. Equivalently, [the cross implication](Residual.lean) holds for **every pair** of covered points. This covers arbitrary strengthenings and coincidences between requirements on the slice.

Take even a rectangle contained in $F$ just on the weight slice. Split its intersection with the slice according to the total weight on the raw side of the division and the $T$ main regional values $`t_H`$. Each of at most $`(m+1)3^T=2^{o(d)}`$ resulting pieces is a rectangle entirely contained in $F$. The total regional side weight is fixed by subtraction. Intersect the raw factor with the condition that all raw words are admissible, discarding input mass $`o(m^{-C_0})`$ once across all rectangles.

Project one such piece to the two words of any main pair. Every combination of a projected row and a projected column occurs, and the regional value is fixed. A mark there would give a false clause by (13), since the raw word $u$ fails its own raw disjunction. Thus one projection has size less than $R$. Choose that projection in each main pair. On the resulting $`d'`$ positions there are at most $`R^T=2^{o(d)}`$ assignments.

Apply (11) and the simultaneous typicality bound with $J$ the union of the main paired words and with **all** $`2^T`$ possible side selections. Discard the common exceptional event once. On the rest, by (12) the mass of any one piece is at most
```math
2^{O(d/\lambda)+o(L)} R^T 2^{-(h-O(\eta))d'}=2^{-(h-o(1))d}.
```
This bound is uniform, so choices of projections may depend on the rectangle and on the piece. Multiplying by the number of pieces still gives $`2^{-(h-o(1))d}`$. A list of $M$ rectangles therefore covers at most $`o(1)+M2^{-(h-o(1))d}`$. By (10) this proves the lower bound. The common exceptional set is why we state the leading constant for **half-mass coverage**. An individual rectangle might capture a large fraction of that exceptional set.

## Overlapping permitted scopes

For the fixed residual rule only, let $`I_0=D\cap V`$. At each shared position include $`x_i\lor[\neg x_i]`$, with the bracketed part regional. For the opposite sign reverse the two literals. These tautologies leave (10) unchanged but force any two points covered by one $G$ to have identical shared bits, by using the cross implication in both orders. The split matters here. A redesign could simply remove them.

Set $`d_0=d-|I_0|`$. If $`d_0\ge\sqrt{Ld}`$, use the disjoint construction with parameter $`d_0`$ on the two differences. The projections for a covered set avoid all marks at fixed regional values by (14) interpreted as the cross implication, even with overlap. If $`d_0\lt\sqrt{Ld}`$, omit those positions entirely. Either way include the shared positions in every side selection in the last probability estimate, now with parameter $d$ and $J$ also containing $`I_0`$. They supply one choice of assignment per covered set and the selected size is $`d-o(d)`$. This proves (9) for the stated rule, including the unrestricted maximum at $`d=m`$. The substantive disjoint lower bound needs no tautologies.

## The single positive literal comparison

There is also an exact counterpart of [the one-literal exponent](address.md) for **positive** literals alone with a single common region $H$ and all literal positions outside it. In (2) replace $`\alpha`$ by $`\alpha_+=-\log_2\sigma`$ throughout the statement and the definitions of $s$ and the upper threshold $t$. Replace the negative literal in (6) by the positive one. Random injection now succeeds with probability at least
```math
\prod_{j=0}^{s-1}\frac{p-|H|-j}{m-|H|-j}
\ge 2^{-s(\alpha_++O(|H|/m+s/m))}\ge n^{-A}.
```
The implied ones in group $i$ require product ones off $U$, so charge $`e_i`$ from all of $U$. Use $`\beta^{(t_i-e_i)_+}`$ as the factor in the group bound. Now $`\sum e_i\le2k`$ and $`1/(1-\beta)\le64`$ suffice. In (8) only $`k/s`$ changes to $`2k/s`$ within the first factor. In the matching upper bound the probability of the unaltered prescriptions is at most $`\beta^{t-g}`$ and $`-\log_2\beta=\alpha_++o(1)`$. An accepting winner with a pivot outside $H$ and outside the $s$ prescribed ones loses soundness by exchanging this pivot with any available pool point outside $H$. Such a pivot exists with the same high probability since $`s=o(k)`$ and the mask estimate in [the exchange calculation](address.md#what-fails) still applies. Thus even at width one, positivity changes the leading constant and leaves the density obstruction in force.

## Finite and formal coverage

[Matrix.lean](Matrix.lean) checks the fixed-weight crossing, the small projection conclusion given the hitting property, and the cardinality bound $`(R-1)^T`$ for the selected words given fixed contexts and the cross condition. With the pinned Lean and Mathlib at trust zero, `sliceCross` reports no axioms. `smallSide` and `selectedWords` use only `propext`, `Classical.choice` and `Quot.sound`.

[The finite test](matrix.py) uses a permutation of four columns for each of three contexts. It checks 384 scalar evaluations. For both signs it takes all 65,535 nonempty raw factors on four bits, extends each by every column permitted on the weight-four slice of eight bits and splits by weight and context. It checks 48,128 nonempty weight pieces for the positive version and 83,968 for the negative version, with identical pieces cached. There are 16 and 22 distinct pieces after the context split. These tests concern the deterministic reductions. The random table, description, probability, exponent and planting arguments are on paper.
