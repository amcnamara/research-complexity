# One pair passes overlapping lists with every bucket marked

**Adverse result for the faces obligation.** The unchanged pair of [TRANSFER, §3](../../../../TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test) passes every overmarked pool test below. The bucket checks can accept a false word at both ends of the *same exchange* in $`2^{\Theta(n^2)}`$ different contexts. Even holding **all raw tag prices fixed**, one can demand $`2^{\Theta(n\log n)}`$ overlapping lists. A separate physical row per context fails on these tests. One further eligible price keeps every word score fixed. The pair gives the correct support value there but misses a translated winner.

This is an author result with [formal lemmas](Pools.lean) and a [finite replay](replay.py). The control itself is prior work. The encoding and graph are pinned to `programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md` at `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`, sections 1 and 3.

## The restricted family

Use the [brief's notation](../../../../SPRINT.md). For $`n\ge2`$ let $`k=2^{\lfloor\log_2 n\rfloor}`$, $`L=n^2+1`$, $`D=D_n=n(n+1)/2+(n+1)\sum_p p`$ with the first $L$ primes. Identify words with their unsigned integers, low bit first. The tagged vector is $`f(x)`$ and $`U_n`$ is their hull. Fix **one** published pair $`R,Q`$ before choosing any pool or price. Any fixed choices of ordering and fallback consistent with §3 work throughout.

Call these the **overmarked pool tests**. Only two kinds of pools $P$ are needed.

* Take any $`k+1`$ words, with $`\ell=n`$.
* Take all words of Hamming weight two on the low $`\ell`$ bits, with higher bits zero, for $`\ell\le n`$ satisfying $`(\ell-1)\binom{\ell}{2}\le n^2`$ and $`\binom{\ell}{2}\ge k`$.

In either case $`M=|P|`$ obeys $`M(\ell-1)\le n^2`$. The price center $`z_P`$ assigns $`1/8`$ to singles, zero to ordinary pairs and the following prices to each residue block. Put $`\lambda=1/(8L)`$.

| Coordinate | Condition | Price | Read by the published mask |
|---|---|---|---|
| Indicator | Bucket occupied by the pool | $`-1/16`$ | on |
| Indicator | Bucket empty | $`-1/8`$ | on |
| Bit in the block | Some occupant has this bit | $`-\lambda`$ | on |
| Bit in the block | Otherwise | $-1$ | off |

Use prices with $`\|w-z_P\|_\infty\le\gamma=1/(128D)`$ having exactly $k$ winners. All tag prices are nonzero. At the center an unused indicator differs by $`7/8`$ from its canonical price for any sublist. The gap from the canonical tests also follows just from the single prices. We will check scalar equality on the larger open boxes of radius $`2\gamma`$ directly, without assuming the target identity at any ineligible limit.

## Why false words do no harm here

**Coverage.** Two distinct integers below $`2^\ell`$ coincide modulo at most $`\ell-1`$ chosen primes. Otherwise their nonzero difference would have magnitude at least $`2^\ell`$. Thus a pool member has a private bucket against all other members, and every outsider below $`2^\ell`$ has an empty bucket against the pool. One private indicator per member restricts to an identity matrix on the pool, so every winning sublist is affinely independent. There is an empty bucket somewhere since $`p_L\gt M`$.

**Scores.** Let $`e(x)`$ count empty buckets hit by $x$ and $`b(x)`$ count its active bit tags carrying price $-1$. There are $L$ copies of each set bit, canceling the single price at the baseline $`-\lambda`$. Hence

```math
\langle z_P,f(x)\rangle=-L/16-e(x)/16-(1-\lambda)b(x).
```

Both counts vanish on $P$. An outsider either hits an empty bucket by the preceding argument or has a high bit, in which case all $L$ copies of that bit are unmarked. Its gap to every member is at least $`1/16`$. This persists strictly on the larger boxes since a score difference moves by less than $`2D\gamma=1/64`$.

**What the same control sees.** On the larger boxes $`T=\|w\|_\infty`$ differs from one by less than $`1/64`$. The reader $`\min(T,\max(0,2T+4z))`$ on a tag price $z$ returns $T$ when $`z\gt-1/8-1/64`$, and zero when $`z\lt-9/16+1/64`$. These bounds include the indicated bands. Every bucket now reports its bitwise union, including zero from empty buckets. **Every reported word passes validation** since all indicators read on. Private copies give each member. If $A$ is the set of surviving words, we have

```math
P\subseteq A\subseteq\{0,1\}^n,\qquad
h_R(w)-h_Q(w)=\max_{x\in A}\langle w,f(x)\rangle=h_{U_n}(w).
```

The first equality uses only the published evaluation on Boolean signals. For $`u\in\{0,T\}`$, its clipped coordinate $`\max(-u,\min(u,w_i))`$ is zero or $`w_i`$ respectively. The second equality uses the gap. No correctness of the bucket reports as a list is needed.

**Both face inclusions.** Write $`H=U_n+Q`$. The supports of $R$ and $H$ agree at $w$ in the smaller box and at a short positive step in every direction from $w$. If $`x\in R^w`$ were outside $H$, strictly separate it by $d$ with $`d\cdot x\gt h_H(d)`$. For a small $`t\gt0`$,

```math
h_R(w+td)\ \ge\ (w+td)\cdot x\ \gt\ h_H(w)+t h_H(d)\ \ge\ h_H(w+td),
```

a contradiction. Hence $`x\in H^w`$ by center equality. Interchanging the bodies gives the reverse inclusion. The face of a sum contains all sums of maximizers, and both terms of any maximizing decomposition must individually maximize. Thus $`R^w=U_n^w+Q^w`$, including all ties and all choices of $`q\in Q^w`$. This argument takes place after projection. It never identifies bases, preimages or optimizers at different prices.

## Which row count fails?

**All one-word exchanges.** In any $`(k+1)`$-pool reduce the price of a private indicator of the omitted word by $`\gamma`$. Exactly the other $k$ words tie. The same mask therefore tests both ends of *any* exchange. The center with $`k+1`$ winners is ineligible and imposes no demand.

Two more specific counts make the role of ambiguity precise.

1. Fix the exchange $`8\leftrightarrow16`$ for $`n\ge5`$. Take $`P=\{3,5,8,16\}\cup J`$, where $J$ consists of $`k-3`$ even words having bits four and five zero. Reduce the price of single four or single five by $`\gamma`$. The penalized word alone drops out of the pool tie. In both lists the two odd winners share the bucket $`(2,1)`$, whose union is $`3\mathbin{\mathrm{OR}}5=7`$. This outsider passes *every* indicator check and loses by score. The ordered change in price is identical across $`\binom{2^{n-3}}{k-3}=2^{\Theta(n^2)}`$ choices of common context. Raw tags coincide at both ends of each exchange.

2. To freeze the raw tags **across contexts too**, take $`\ell=\lfloor n^{2/3}\rfloor`$ for sufficiently large $n$ and the weight-two pool. Then $`(\ell-1)M\le n^2`$ and $`M=\Theta(n^{4/3})`$. Keep all $`\ell-1`$ odd members and any $`k-\ell+1`$ even members. Give just the ordinary pair coordinates corresponding to these $k$ words a bonus $`\gamma`$ each. On the pool, a word activates exactly its own pair. Outside losses already dominate the entire perturbation. Thus every such list wins exactly, all at identical tag prices. The common odd bucket reports the outsider $`2^\ell-1`$. Even fixing two even exchange endpoints, the remaining even context has

```math
\binom{\binom{\ell-1}{2}-2}{k-\ell}=2^{\Theta(n\log n)}
```

choices. Here the lower arguments in both binomial counts have order $n$. The estimates follow from $`(a/b)^b\le\binom{a}{b}\le a^b`$ for $`1\le b\le a`$.

**How far can one mask go?** Fix the complete pattern of on and off tag signals in these boxes. The reported set $A$ is then fixed and has at most $`F=\sum_p p`$ words, one per bucket before duplicates are removed. Here $`F\le D`$ is polynomial in $n$. Every winning list lies in $A$. Consequently at most $`\binom{F}{k}\le F^k=2^{O(n\log n)}`$ lists occur per pattern. The second count attains this order in the exponent with even the raw prices of the tags unchanged. Conversely the first count already needs $`2^{\Theta(n^2)}`$ different patterns, since even just the lists at one end are all different. The same physical rows can therefore support exponentially many distinct masks. This counting argument is confined to the published pair and these tests.

**Cost and quantifiers.** Count actual inequalities once in each lift, including the negative lift. If $`G_n`$ counts the published graph's nodes after splitting signed wires into two support components, the two flow descriptions together use at most $`4G_n`$ inequalities. Each description has at most two nonnegativities per maximum and otherwise free flow equations. On any price, telescoping bounds the projected objective by the corresponding support component, and equality is attained by routing only to maximizing inputs at each maximum. Sharing adds incoming amounts at the same node. This accounting allows hidden ties and puts no constraint on which optimizing preimage is used. The polynomial size comes from [the fixed graph in §3](../../../../TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test), with one entry per residue bucket, polynomial Boolean checks and coordinate evaluations per entry and constant overhead per signed gate. No copies indexed by $P$ or by the price are charged or required.

For $N$ tested contexts, any assignment charging at least one physical row to each must use some row at least $`N/(4G_n)`$ times. This rules out even polynomially bounded multiplicity inferred solely from these tests, whether one charges a list, an incidence with a fixed shared winner, or a fixed replacement in each context. It leaves possible a charge once per *type* of swap, a logarithmic count, or an argument using additional prices. The same conclusion applies to any proposed universal implication allowing arbitrary real lifts, free equations, affine projections and unbounded fibers, since the particular bounded lifts already belong to that class.

The prime bound $`p_L=O(L\log L)`$ used in [§1](../../../../TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists) gives $`D=O(n^5\log(n+1))`$. Both counts beat every polynomial in $n$ and in the coordinate count $D$. The specified centers, bonuses and shifts have $`O(\log D)`$ bits per rational coordinate, hence $`O(D\log D)`$ bits for the displayed dense prices. The surrounding real boxes have no bit bound. The row comparison uses only existence of the published restricted pair. It establishes no uniformity claim for unrestricted prices.

## An eligible price that loses a winner

At a tested price $w$ with winning set $S$, let $B$ be a residue bucket meeting some but not all of $S$, and suppose every winner in $B$ has low bit one. Write $d$ for the coordinate functional of its indicator, and $g$ for that of the following low-bit tag. Take

```math
w'=w-\tfrac12 d+\tfrac12 g.
```

The score change on any word is $`-\mathbf{1}_B(x)(1-x_1)/2`$. Every winner keeps its score, and no other score rises. Thus $`w'`$ is eligible with exactly the same winners. All tags remain nonzero. For $`B=(2,1)`$ this change annihilates **every** tagged word. It works at both ends of each of the two counted exchange families. For a test changing actual losing scores, take $`B=(3,1)`$, $`n\ge3`$, with winners $0,1$ and $`k-2`$ further words outside $B$. There are enough such words since at least half of the $`2^n`$ words are outside $B$. Use a $`(k+1)`$-pool with those winners as above. The outsider $4$ loses another half unit.

The indicator center for $B$ becomes $`-9/16`$. The corresponding low-bit price at the shifted center becomes $`1/2-\lambda`$ and stays on. An untouched empty bucket still gives the norm bound. The same strict bands now reject **every** word in $B$, even from a different private copy. All other pool members retain a private copy and pass validation. In particular there is a valid word, so the unspecified fallback is irrelevant. The price is outside every test box since one indicator is off.

Put $`H=\mathrm{conv}\{f(x):x\notin B\}`$. On a neighborhood of $`w'`$ the support difference equals $`h_H`$ by the same argument applied to $`P\setminus B`$. Indeed the shift is identically zero on words outside $B$ and those pool members still dominate all outsiders there. Consequently

```math
\begin{aligned}
h_R(w')-h_Q(w') &= h_{U_n}(w'),\\[0pt]
R^{w'} &= \mathrm{conv}\{f(x):x\in S\setminus B\}+Q^{w'}
\ \subsetneq\ U_n^{w'}+Q^{w'} .
\end{aligned}
```

For strictness choose any $`x\in S\cap B`$ and any maximizer $q$ of $d$ on the compact face $`Q^{w'}`$. On the left face $d$ reaches only $`d(q)`$, whereas $`f(x)+q`$ on the right reaches $`1+d(q)`$. Thus the decomposition inclusion survives and the required inclusion of **all translations** fails. This is a full-face failure with correct value, independently of vanishing tags.

**First missing implication.** Every pair meeting (1) must answer the changed prices too. The failure belongs to this supplied pair alone. A lower bound would have to control how often a physical row can be reused under further eligible tests after redesign, or give a different obstruction. The restricted result gives no upper bound for $`W(n)`$, no lower bound beating every polynomial there, and no decision on $`R=U_n+Q`$ or a complexity class.

## Comparison and verification

**Attribution.** Eppstein, Goodrich and Hirschberg's [Chinese Remainder Sieve, WADS 2005, §2 and Theorem 1](https://ics.uci.edu/~goodrich/pubs/C-107.pdf#page=3) uses prime-power residue tests with product at least $`N^d`$ for $d$ defectives among $N$ items. See also the [longer preprint](https://arxiv.org/abs/cs/0505048v1) and [journal record](https://doi.org/10.1137/050631847). At $`N=2^n`$ and $`d=k`$ their stated asymptotic gives $`O(n^4/\log n)`$ tests. The brief spends $`\sum_p p=O(n^4\log(n+1))`$ indicators plus $n$ payloads per indicator. Disjunctness concerns the true union of tests. Here the reader labels *all* indicator tests positive, and even a false union can survive. A test count does not measure physical inequalities after cancellation.

Maksimenko's [Boolean power result](https://www.mathnet.ru/eng/fpm1501) (2013, [translation 2014](https://doi.org/10.1007/s10958-014-2171-x)) guarantees neighborliness at least $`p+\lfloor p/2\rfloor`$ for degree $p$, and embeds degree $`2m`$ on $n$ labels as a Boolean quadric face for $`n\ge2m`$. To reach $k$ by that degree guarantee one takes $`m=\lceil k/3\rceil`$. Then even the $m$-subsets alone give $`\binom nm=2^{\Theta(n)}`$ monomial coordinates for large $n$. This comparison concerns the scale of that displayed family. Neither its fixed-neighborliness corollary nor the residue test count establishes a row bound for two lifts.

The [earlier prefix control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `aff852ab43671805d238ff7da1cef0db7e3c8d3a` already matches many whole prefix faces with one outer polytope. Here the tagged pair comes from the sprint itself. The additional tests concern accepted false unions, shared prices across lists and loss of a translated point after changing two nonzero prices. The hand proof uses elementary collision bounds, the standard prime growth bound for size, finite convexity and the published graph description. It uses no complexity-class compilation premise.

**Priority remains open.** The program and historical index searches included residue buckets, shared rows and Boolean neighborliness, with semantic search where available. The local historical shard flagged staleness. The academic search covered neighborly zero-one polytopes and Chinese remainder group testing, with both citation directions queried under the two group-testing DOIs, preprint and Boolean paper DOI. The partial S2AG CS snapshot of 2026-11-10 has citing years from 2020, Crossref links date from 2026-07 and arXiv updates run through 2026-12-29. The Boolean DOI lacked a resolved local S2 record. The primary comparisons above use the conference text and the Boolean paper's published statement. No equivalence of all editions, exhaustive priority search or independent review is claimed.

**Exact replay.** From the ticket folder run `python3 -B replay.py`. Entries count presentations, so the same list with a different surrounding pool can recur. For the first three lengths every one-word deletion from every $`(k+1)`$-pool was tested. For lengths five through seven the replay checks both ends of the fixed exchange in every permitted context. At $`n=9`$ the weight-two pool uses $`\ell=6`$ with all five odd pairs retained. A false union means an occupied bucket reports an outsider. The last two columns count applicable missing-winner tests under the indicated shift, with the nontrivial losing-score change required for modulus three.

| $n$ | $D$ | Pools | Lists tested | False union | Modulus two | Modulus three |
|---|---|---|---|---|---|---|
| 2 | 87 | 4 | 12 | 0 | 8 | 0 |
| 3 | 522 | 56 | 168 | 69 | 96 | 60 |
| 4 | 2210 | 4368 | 21840 | 17790 | 20160 | 8052 |
| 5 | 6981 | 4 | 8 | 8 | 8 | 0 |
| 6 | 18109 | 8 | 16 | 16 | 16 | 0 |
| 7 | 40964 | 16 | 32 | 32 | 32 | 0 |
| 9 | 155415 | 1 | 120 | 120 | 120 | 0 |

The 22,196 tests use integer multiples of $`1/(128DL)`$. The replay checks the signal bands at the specified prices, private copies, direct word scores, surviving ties and a one-unit directional discrepancy. It does not enumerate lift vertices.

**Formal scope.** [Pools.lean](Pools.lean) checks the finite collision union bound from the pairwise estimate, reader inequalities, coverage by marked private buckets under validation, the multiplicity count, support transfer from the candidate set, both whole-face inclusions from local agreement, and the missing translation given a dropped indicator. The prime divisibility and price computations, graph semantics and row size, choice of pools, asymptotics and application of those lemmas here remain hand arguments. Only `propext`, `Classical.choice` and `Quot.sound` occur in the seven printed axiom lists together. Replay from the repository root with Lean 4.19.0 and the sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
p=../programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-escape
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Pools.lean"
```
