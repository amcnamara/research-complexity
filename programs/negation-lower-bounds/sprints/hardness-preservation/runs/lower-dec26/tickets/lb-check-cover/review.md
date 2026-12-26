# A signed CNF cannot hide every exchange on the promised layer

**Confirmed for the assigned interval.** I checked [equation (1) of the cover argument](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md) and the [switching estimate](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md) for `lb-host-cover` at `027946218bea41ea295ef06e6b09fa66cc97e091`. For each fixed $`0\lt\epsilon\lt1`$, eventually at every length and every integer $`m/32\le p\le m/16`$, the total number of literal occurrences must be strictly greater than

```math
2^{(1-\epsilon)c\log_2\log_2 m}.
```

Here $`L=\log_2 n`$, $`\ell=\log_2 L`$, and $m$ is the least prime at least $`L^2\ell^3`$. Write $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$ and $`H=c\nu`$. Use integers $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$ with $`c\lambda\le (1/2-\gamma)k`$ eventually for fixed $`0\lt\gamma\lt1/2`$. A witness is an image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. Let $h$ test containment of any witness.

The deterministic OR of signed CNFs can differ at each weight and length. It sees only membership bits, charges all repetitions and must accept every true $p$-set with some deletion making it false. It must reject every false $p$-set missing at most one point of a witness. Nothing is required at any other input. Random choices below serve only to find a contradiction for a fixed formula.

## Trying to break the promise

The first test was to plant an image, complete to the required weight, then delete and replace one point. **The direct replacement rule fails.** For $`m=257,k=7,c=3,p=9`$, take the image $`S=\{0,1,4,9\}`$ of $`(x-4)^2`$ and

```math
X=S\cup\{110,129,15,22,64\}.
```

Deleting $4$ leaves a false set, but inserting $43$ then gives a true set via $`\{0,1,43,129\}`$. The [finite control](controls.py) exhausts all possible first three evaluations within the chosen twenty points. They determine every relevant quadratic or lower degree polynomial. Five valid polynomials yield just three images there. This is a test of the exchange argument at finite size.

### Keeping enough choices while excluding all other witnesses

Choose a uniformly random coefficient vector and take its image $S$ **before** testing validity. For each fixed $J$ of size at most $c$, assigning its distinct values to distinct evaluation points costs at most $`k^{|J|}`$ choices. Interpolation gives each assignment probability $`m^{-|J|}`$. This counts repetitions safely even when distinct polynomials have the same image. The expected number of colliding pairs is $`\binom{k}{2}/m=O(1)`$, bounding the expected loss of distinct values. Thus invalidity costs $`O(1/k)`$.

Independently draw a uniform $`2k`$-set $R$. Leave $`\Lambda=S\cup R`$ free. Assign each member of $J$ to one of the two sets and sum, using the falling factorial ratio for the part assigned to $R$. This proves the unconditioned estimate

```math
\Pr[J\subseteq\Lambda]\le (k/m+2k/m)^{|J|}=q^{|J|},
\qquad q=3k/m,\qquad |J|\le c.
```

Draw a uniform set $B$ of $`f=p-k`$ exterior ones off $`\Lambda`$ and let $`P=B\cup R`$. To check the pool estimate independently, generate $B$ as the first $f$ exterior points of a fresh uniform permutation. Its first $`f+3k`$ positions contain $B$ and form a uniform set independent of $R$. Assigning a fixed $T$ between this prefix and $R$ gives, even given $S$,

```math
\Pr[T\subseteq P\mid S]\le ((p+4k)/m)^{|T|}\le 2^{-3|T|}
```

eventually, uniformly through the upper endpoint. With $`j=\lfloor k/16\rfloor`$, any witness having at most $j$ missing points permits discarding exactly $j$ points to fit the rest inside $P$. The probability that any such witness exists is at most

```math
m^c\binom{k}{j}2^{-3(k/2-j)}
\le 2^{k/2+6k/16-3(7k/16)}=2^{-7k/16}.
```

Here $`\binom{k}{j}\le(\mathrm e k/j)^j\le(16\mathrm e)^{k/16}`$ for large $k$, by monotonicity of the middle bound up to $k$. The pin's direct estimate (3) also follows by first fixing $`S,R`$ for the part assigned to $B$, which has inclusion cost at most $`f/(m-3k)`$ per position.

Suppose $S$ is valid and every witness is missing more than $j$ points from $P$. Minimize $`|W\setminus P|`$ over witnesses inside $`P\cup S`$. Define $`K=W\setminus P`$. Every witness $T$ inside $`P\cup K`$ has $`T\setminus P\subseteq K`$, hence equality by minimality. This realizes the inclusion minimum needed in the pin. Choose $k$ points $U$ with $`W\setminus B\subseteq U\subseteq R\cup K`$ using $`|W|\le k`$ and $`|R|=2k`$. Then $`X=B\cup U`$ is true of weight $p$, $`|K|\gt k/16`$ and $`|R\setminus X|\ge k`$. For **every** $`v\in K`$ the deletion is false. For **every** $`w\in R\setminus X`$ the exchange

```math
Y_{v,w}=(X\setminus\{v\})\cup\{w\}
```

is still false, since it lies in $`P\cup K`$ and lacks $v$. It misses exactly $v$ from $W$, has weight $p$ and agrees with $X$ everywhere outside $`\Lambda`$.

Some CNF must accept $X$. In any decision tree for that restricted CNF the path on this input must query all of $K$ or all of $`R\setminus X`$. Otherwise a missed pair reaches the same leaf on a required loser. This handles a different negative literal blaming each possible insertion, even with a different rejecting clause for every pair. Only the common path at $X$ matters. Its length exceeds $`k/16`$. The choices of witness, padding and accepting CNF may all follow the draw.

## Checking the depth bound

Remove duplicate literals and tautological clauses. A CNF with an empty clause can be deleted. A constant true disjunct would accept the losers just proved to exist. An empty OR would miss the winner. Thus the counts of clauses and CNFs after cleanup are each bounded by the original price $D$. Assume $`D\le 2^{(1-\epsilon)H}`$. Take

```math
s=\lceil c/\sqrt\lambda\rceil,\qquad t=c-s.
```

### Decoding and the sign costs at the pin

First use a full independent Bernoulli word $x$ of bias $`\rho`$, independent of the free set. Only its exterior is fixed. With $`a=\lceil32H/\rho\rceil`$ and $`b=\lceil32H/(1-\rho)\rceil`$, the pin truncates according to the original positive and negative widths. Mark all positions in retained clauses and the first $a$ positives or $b$ negatives of the offending sign in discarded ones. These marks precede the sample. For each clause the probability of at least $s$ free marks is at most $`\binom{a+b}{s}q^s`$. For any mask with fewer than $s$ free marks the discarded clause fails to have a fixed true literal with probability at most $`(1-\rho)^{a-s}`$ or $`\rho^{b-s}`$, as appropriate. This does allow the widths left after substitution to depend on the draw.

Use the first clause with no known true literal. Accept if none exists, reject if this clause is fully assigned, and otherwise query **all** its unknown positions in order before reconsidering the clauses. Stop the encoding after the first whole block bringing the query count to at least $t$. With fewer than $s$ free positions per retained clause the distinct query count satisfies $`t\le r\le t+s-1\le c`$. The original width can exceed $c$.

Force each queried bit in $x$ to falsify its literal in its own block, giving $y$. At replay, each clause preceding the intended one has a true literal fixed by the exterior or by a previous answer. All known literals of the intended clause are false. Its other positions have been forced false there and cannot appear as future queries. Thus the intended clause is exactly the first false clause on the current full word. Read the supplied positions in that clause, restore the path answers, and repeat. This proves recovery of the queried set $J$ without seeing the free set and without paying to name clauses.

The pin records the sign and ordinal within its sign, a block end bit, the answer and the old bit. Fixed advice and $y$ recover $x$ too. The probability of all pairs with this code is at most $`\Pr[x]q^r`$, summed over all masks containing the recovered $J$. Relative to $`\Pr[y]`$ a positive query costs at most $`1/(1-\rho)`$ and a negative one at most $`1/\rho`$. Thus summing over advice yields the per-query factor

```math
Q=8q\left(\frac{a}{1-\rho}+\frac{b}{\rho}\right).
```

The three recorded bits give the factor eight, and the ordinal ranges count the two signs separately. Sum over $y$ with its product mass, lengths and CNFs. The estimate uses a joint event of successful width control and a deep path. No inclusion bound conditioned on successful truncation, validity, $K$ or the cardinality of the free set is needed.

For each possible $`d=|\Lambda|`$, the pin runs a separate **unconditional** experiment at bias $`\rho_d=f/(m-d)`$. For each mask of that size $f$ is a mode of the exterior count with mass at least $`1/(m+1)`$. Conditional on the count the exterior is uniform. Consequently the joint failure at this size costs at most $`m+1`$ times the unconditional bound using that bias. Summing over sizes costs at most another $`m+1`$. This justifies switching (4) including the dependence of the truncation thresholds on the target size.

### Independent check with one bias and fewer recorded bits

On this interval use the same $`\rho=f/m\in[1/64,1/16]`$ for all masks eventually. Write $`N=m-d`$ and $`u=f/N`$. Compare the binomial mass at $f$ with the mode under bias $u$. Applying $`\ln z\le z-1`$ to the log likelihood ratio gives

```math
\binom{N}{f}\rho^f(1-\rho)^{N-f}
\ge\frac{1}{N+1}\exp\left(-\frac{N(u-\rho)^2}{\rho(1-\rho)}\right)
\ge\frac{\Omega(1)}{m+1}.
```

Indeed $`u-\rho=\rho d/N`$ and $`d^2/N=O(k^2/m)=O(1)`$. Condition separately for **each** mask, then average against its original mass. This costs $`O(m)`$ for the whole experiment and preserves every required exterior law.

Take one total width cap $`w=\lceil4096H\rceil`$. Mark the first $w$ positions of wider clauses and all positions of the others. Each exterior mark satisfies its literal with probability at least $`1/64`$. The per-clause loss is bounded by

```math
\binom{w}{s}q^s+\exp(-(w-s)/64).
```

Encode only the ordinal in the whole clause, answer and block end. The same decoder recovers $J$. The old bits on $J$ may vary across preimages. For the product law $`\mu`$, the entire mass of one record is bounded by

```math
q^r\Pr_{x\sim\mu}[x_i=y_i\text{ for all }i\notin J]
\le \mu(y)(64q)^r.
```

This holds because all sources agree off $J$ and their masks contain $J$. Those two necessary events are independent for each fixed record. At most $`(4w)^r`$ records of advice for each $y$ give a factor $`256wq`$ per query.

### Uniform losses and the strict inequality

Both calculations have marked widths $`O(H)`$ and query factors $`F=O(Hq)=O(\nu/\lambda)`$ since $`k^2=\Theta(m)`$. The discarded-clause errors in the pin are at most $`\exp(-16H)`$ each, and the single-cap error is at most $`\exp(-32H)`$ eventually. As $`\log_2 s=(1/2-o(1))\lambda`$, the free-mark term is at most $`(O(\nu/\lambda)/s)^s=2^{-\Omega(c\sqrt\lambda)}`$ for fixed parameter constants. The path loss per CNF is bounded by

```math
\sum_{r=t}^{t+s-1} F^r
\le 2F^t
\le 2^{1-(c-s)(\nu-\log_2\nu-O(1))}
=2^{-(1-o(1))H}.
```

Here $`s=o(c)`$, $`\log_2\nu=o(\nu)`$ and $`\lambda=o(H)`$. Multiplying these errors by $D$ and even $`(m+1)^2`$ still gives $`o(1)`$ for every **fixed** positive $`\epsilon`$. The estimates are uniform at both endpoints. Hence there is a valid draw with the pool property on which every restricted CNF has depth below $`t=o(k)`$. This contradicts the accepting path bound, including at equality in the assumed budget. The argument uses no shrinking choice of $`\epsilon`$.

## Coverage and replay

* [Swaps.lean](Swaps.lean) proves `core` and `swaps` for any finite witness family under the plant, width, pool, disjointness and reservoir hypotheses. This includes finding the minimizing witness, padding, exact cardinalities and falsity under every competing witness. The pin's [Exchange.lean](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/Exchange.lean) covers minimal deletion and path arguments. Its [Replay.lean](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/Replay.lean) covers clause choice and decoding under the stated trace conditions. The probability estimates, construction of those traces, asymptotics and theorem assembly were checked by hand. All ten printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`, with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the new file.
* [controls.py](controls.py) checks 8,000 evaluation triples, all 935 padded choices across both minimizing witnesses and all 16,830 exchanges. It also compares every recorded query sequence with decoding on 128 ordered signed CNFs on six bits. The correlated mask law has inclusion bound $`q=1/2`$ through order four and fails at order five. Even the one-bit bound fails after conditioning on the full mask. With $`t=2,s=3`$ across the 128 formulas there are 22,272 distinct formula-record pairs, 2,560 overshoots and 15,104 records with both multiple masks and multiple backgrounds. All record masses satisfy the preimage bound by integer arithmetic at biases $`1/16,1/32,1/64`$.
* I also replayed the pinned [exchange checks](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/exchange.py) and [signed decoder checks](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/replay.py). The latter checked 232,800 replays and 187,648 weighted codes. These finite exercises test failure modes only.

From the checkout root with the local mathlib build available, run

```sh
set -eo pipefail
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-cover/controls.py
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-cover/Swaps.lean)
src=027946218bea41ea295ef06e6b09fa66cc97e091:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover
for f in exchange.py replay.py; do git show "$src/$f" | python3 -B -; done
for f in Exchange.lean Replay.lean; do
  git show "$src/$f" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
done
```

## Prior exposure and attribution

**Exposure.** I returned from earlier partition and K3 reviews including width, arity, signed restrictions, matching, pinning, Hall density, expansion and distance. I knew the seed and scale, essential bits, planted restrictions, slice counting and signed costs. This reused session may carry related exposure. I froze the adverse test and exposure before opening this assignment's proof, program records or broader searches. The pin covers seven files. Its separate `choices.md` and later parent additions have no verdict here.

**Prior work.** [Kardeş, v1, section 3, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) specifies the polynomial-image seed. [Cavalar, Kumar and Rossman, v2, Lemma 2.5](https://arxiv.org/pdf/2012.03883v2#page=7) gives the inclusion estimate derived above. [Their Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12) concerns monotone circuits for the full function. [Lyu, section 5, Lemma 5](https://arxiv.org/pdf/2301.10102#page=13) uses a bounded live set up to the depth threshold plus the DNF width and a background fooling CNFs conditional on that set. Direct substitution here would ask for more inclusion moments than supplied and a different background guarantee. The live count per clause and biased replay address those issues directly. No external circuit lower bound is assumed.

The local [earlier exchange](https://github.com/amcnamara/research-complexity/blob/7209ab43ff79c7d27b4b482eb0ad2ce4bfc67c3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/exchange.md) uses necessary positions with a larger insertion set. The [sparse-weight reduction](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) asks for signed approximations with a broader rejection promise. Here a single insertion suffices, with both inputs on the same layer. This blocks that signed CNF option on the stated interval. No transfer to richer tests, free choices of conjunctions, other weights, randomized correctness or arbitrary shared circuits is certified.

**Priority open.** After the freeze I checked local program and historical records and public searches on polynomial images, signed CNFs and switching, with sampled references and citations under preprint and publication identifiers for [Lyu](https://doi.org/10.4230/LIPIcs.CCC.2022.34) and [Cavalar, Kumar and Rossman](https://doi.org/10.1007/s00453-022-01000-3). The local CS snapshot is dated 10 November 2026, with citing coverage from 2020 and abstracts from 2018, Crossref from July 2026 and arXiv through 25 December. Coverage is incomplete, including lexical results and no resolved local citation record for the Kardeş preprint. The verdict concerns validity alone.
