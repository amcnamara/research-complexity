# A common random exchange for signed tests with weighted sums

**Supervisor candidate for [family and obstruction](../../../../../OBLIGATIONS.md).** The [previous multi-position exchange](2026-12-26-152218-alignment.md) chooses a losing word after seeing the measurement. Here one distribution on pairs of words works for every permitted circuit. This gives a lower bound on false acceptance for random mixtures. It also forces high rank among the residue alternatives actually needed on some pivotal winner, even if the paid term has many other measurements.

## Model and guarantee

Use [the same K3 seed and strip](2026-12-26-152218-alignment.md#boundary-tests-with-a-shared-summary-inside-each-term). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$ and $`z=\log_2\ell`$. At each sufficiently large ambient length $`n`$ use the prescribed prime $`m=\Theta(L^2\ell^3)`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$ with $`m^c\le 2^{k/2}`$. A witness is the image of the first $`k`$ field points under a polynomial of degree below $`c`$ with at least $`\lceil k/2\rceil`$ distinct values. A set wins if it contains a witness. Fix any integer $`m/32\le p\le m/16`$.

Each deterministic test is an OR of at most $`2^{cz/8}`$ terms. Each term has its own summary $`\sigma`$ with at most $`H`$ values, where $`H\ge1`$ and $`\log_2 H=o(L)`$. Equality of summaries must persist under adjoining the same set disjoint from both arguments. Each value chooses any signed literal CNF on the original word with at most $`n^A`$ clauses for fixed $`A`$. Constants are allowed. All choices are fixed before the input. The expanded OR may be superpolynomial. It will describe accepting choices in polynomial-size circuits below. Set

```math
b=\left\lceil 8\log_2(2H)/z\right\rceil,\qquad
\lambda=2^{-3bz/8},\qquad \rho=4^{-b}\lambda/16=n^{-o(1)} .
```

There is one law of $`p`$-sets $`(X,Y)`$, depending only on the parameters, with $`X`$ a pivotal winner and $`Y`$ a loser missing at most $`b`$ elements of a witness. For every such test $`G`$,

```math
\Pr[G(Y)=1]\ \ge\ \rho\left(\Pr[G(X)=1]-2^{-\Omega(cz)}\right). \qquad (1)
```

The error is uniform for fixed cost bounds. Thus (1) also holds for any input-independent law of tests with the same bounds, by averaging. If every pivotal winner has acceptance at least $`n^{-B}`$ for fixed $`B\ge0`$, some promised loser has acceptance at least $`n^{-B-o(1)}`$. In particular an inverse polynomial false acceptance bound with exponent strictly greater than $`B`$ fails. This does not rule out constant error on both sides.

## The law before seeing a test

Use the experiment and good pool property of [the earlier argument](2026-12-26-152218-alignment.md#one-winner-defeats-every-term). Draw the uniform polynomial giving image $`S`$ and independently a uniform reserve $`R`$ of size $`r=\lceil k\sqrt\ell\rceil`$. Pick a uniform $`(p-k)`$-set $`B_0`$ outside $`S\cup R`$ for the exterior ones. Let $`P=B_0\cup R`$. Condition only on eligibility of $`S`$ and every witness missing more than $`k/16`$ positions from $`P`$. This costs a factor $`1+o(1)`$. Use fixed tie breaking to take a minimal $`K\subseteq S\setminus P`$ making $`P\cup K`$ win. Include a witness there and $`B_0`$, then fill to $`p`$ from $`R`$ to obtain $`X`$. Every winner inside $`P\cup K`$ contains all of $`K`$. We have $`|K|\gt k/16`$ and $`|R\cap X|\le k`$.

Put $`d=\lfloor r/k\rfloor`$. Draw $`j`$ from the binomial law with $`b`$ trials and probability $`1-1/d`$, conditioned on $`j\gt0`$. Remove a uniform $`j`$-subset of $`K`$ and add an independent uniform $`j`$-subset of $`R\setminus X`$, giving $`Y`$. Both sets are large enough since $`bz=o(L)`$ and $`b=o(c)`$. The claims on weight, truth and missing witness elements follow immediately. The conditioning uses no success event for a circuit or measurement.

## Many small blocks instead of one large replacement

The next estimate is in the original unconditioned experiment. For any $`J\subseteq S\setminus R`$ of size at least $`k/32`$ and $`W\subseteq R`$ of size at most $`2k`$ consider the exchange law just defined with the two sampling sets replaced by $`J`$ and $`R\setminus W`$. For replacements $`D,F`$ we seek equal summaries after replacing $`D`$ by $`F`$ in any fixed word containing $`J`$ and disjoint from $`R\setminus W`$.

Let $`q=\lfloor c/b\rfloor`$. Sample $`qb`$ distinct evaluation indices in order. Use their values as the first column of an array with $`qb`$ rows and $`d`$ columns. Fill the other columns using a uniform ordered sample without replacement from $`R`$. Split the rows into $`q`$ blocks of $`b`$ rows each. By interpolation the first column has independent uniform entries, since $`qb\le c`$. The other columns together are a uniform injection independent of it. Conditional only on distinctness of all entries and the unordered contents of each row, the starts in the blocks are independent and uniform on their respective $`d^b`$ possible selections of one position per row.

Fix a summary in advance. Call a start good if at least $`\lambda d^b`$ selections in its block have the same summary, counting the start. The chance of a bad start is at most $`H\lambda\le2^{-bz/4}`$ by counting selections in small fibers. Thus the probability that all entries are distinct and fewer than a quarter of the blocks are good is at most

```math
2^q (H\lambda)^{3q/4}\le 2^{-(3/16-o(1))cz}. \qquad (2)
```

Now fix the polynomial and reserve. For any $`J,W`$ as above, designate the first evaluation index for every member of $`J`$. Require all sampled indices to be designated and all other entries to avoid $`W`$. By [the reserve calculation](2026-12-26-152218-alignment.md#a-collision-among-replacements), the probability of this event is at least $`64^{-c}\exp(-8c)`$, and it ensures distinctness. If some pair $`J,W`$ makes the conditional chance of fewer than a quarter good exceed one half, fix one such pair before sampling the array. Comparing with (2), the chance of existence of such a pair is at most

```math
2\cdot64^c\exp(8c)\,2^{-(3/16-o(1))cz}.
```

A union bound over the $`2^{cz/8}`$ terms still costs just $`2^{-\Omega(cz)}`$. This is simultaneous over every permitted pair without enumerating them. It allows the pair to depend later on the accepting proof.

Outside that exception, under the designated-index and avoidance condition for any such pair, a uniform block has a good start with probability at least $`1/8`$. Choose a fresh independent uniform column in every row of this block. Since $`\log_2 d=z/2+o(1)`$, we have $`\lambda d^b\ge2`$ eventually. On a good start the chance of a **different** selection with equal summary is at least $`\lambda/2`$. This implies probability at least $`\lambda/16`$ overall.

To identify the law of the exchange, average over **all** these blocks, including the bad ones. Before classifying starts, the chosen block has a uniform ordered first column in $`J`$ and an independent uniform ordered injection in $`R\setminus W`$ for the remaining cells. This follows by taking the marginal of the two samples after the designated-index and avoidance condition. Conditional on exactly $`j`$ changes, the removed and added sets are independent uniform $`j`$-subsets of the indicated sets. The unchanged first-column positions belong to the word. Adjoining the rest of the word to both selections keeps their summaries equal. Conditioning the fresh choice on at least one change can only increase the lower bound on successful changes. Restricting the array distribution to good starts could have spoiled uniformity.

## Restore the original sampling sets

Apply [the switching estimate (4)](2026-12-26-152218-alignment.md#simultaneous-short-paths-with-this-larger-reserve) to every CNF at all values of all terms. The number of formulas and clauses are each at most $`2^{cz/8}Hn^A=2^{(1/8+o(1))cz}`$. The three errors before this factor are $`2^{-\Omega(c\sqrt\ell)}`$, $`2^{-\Omega(cz)}`$ with exponent at least $`cz`$, and $`2^{-(1/2-o(1))cz}`$ respectively. The cost of the exact exterior weight is polynomial in $`m`$. Hence all the resulting trees have depth at most $`c`$ except with probability $`2^{-\Omega(cz)}`$. As with (2), conditioning on eligibility and the pool property preserves this bound.

If $`G(X)=1`$, choose a passing term and follow its tree at the actual summary. Let $`T`$ be the queried positions. Use $`J=K\setminus T`$ and $`W=R\cap(X\cup T)`$. For every $`1\le j\le b`$ the probability under the original exchange that both samples avoid $`T`$ is at least $`4^{-b}`$, by multiplying the successive avoidance probabilities, each at least half since $`|T|\le c=o(k)`$. Given avoidance **at that fixed size**, the samples have exactly the restricted laws used above. Sum with the original weights of the sizes, lower bounding each avoidance probability separately. We obtain at least $`4^{-b}\lambda/16`$ probability of preserving the summary and the entire chosen path. This proves (1). The tree is a proof device with no uniform construction claim.

## Rank of the alternatives used on a particular input

Consider a polynomial-size OR of CNFs with both signed literals and arbitrary tests of vectors of linear sums modulo $`m`$ inside clauses, as in [HOST's model](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). Fix $`A\ge1`$ bounding the exponent of the numbers of terms, clauses and distinct coefficient rows. On an accepting input choose a passing term and one true alternative in every clause. Charge the rank of all rows in these chosen nonliteral alternatives together. Signed literals cost zero in this rank. Put

```math
h=\left\lfloor\frac{cz}{32(A+1)L}\right\rfloor
=\Theta_A(\sqrt\ell\log_2\ell).
```

The predicate that **some** such choice has rank at most $`h`$ is a test of the form above. For each original term enumerate each subset of at most $`h`$ of its rows as a potential basis. Retain all signed literals and all atoms whose rows lie in that span. Delete other alternatives, leaving an empty clause false. The sums on the basis determine every retained atom. Freezing them leaves one signed literal CNF. Every successful choice of rank at most $`h`$ has one of these bases, and every passing reduced term witnesses such a choice. The number of reduced terms is at most $`n^A(h+1)n^{Ah}\le2^{cz/8}`$ eventually. Each has at most $`H=m^h`$ states with $`\log_2 H=o(L)`$.

Consequently a correct deterministic cover has some pivotal winner where **every** accepting choice has rank greater than $`h`$. For a random cover with false acceptance at most $`n^{-\delta}`$ on all promised losers for fixed $`\delta\gt0`$, the probability on the common winner law of having any low-rank accepting choice is at most $`n^{-\delta+o(1)}`$, by (1) and containment. This bound applies even when the winning term and its alternatives depend on the entire word. It makes no claim about the existence of correct unrestricted covers.

**Comparison.** [HOST's literal-only exchange](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#a-distribution-common-to-all-the-formulas) rules out even constant two-sided error without sums. [HOST's mixed bound](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/mixed.md) and [our earlier result](2026-12-26-152218-alignment.md) give stronger rank scales for a fixed term's whole collection. A large whole-term rank alone need not force high rank in an accepting choice. One clause testing whether some disjoint pair is entirely present has as many independent pair sums as pairs, yet a passing input needs one. The proof above uses only the smaller rank actually retained. [HOST's later test on individual atoms](https://github.com/amcnamara/research-complexity/blob/41e385974629be1902cf25d0a129e9a8dad54941/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/clauses.md) also allows high joint rank, subject to a support and conditional probability bound on each atom. Neither bound is required here. This narrows the [sparse promise](https://github.com/amcnamara/research-complexity/blob/e8c419eeb943b61ddfd4011765430f28010aa9d0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) because $`b\le c`$ eventually. The implications for general signed circuits and the full K3 negation budget under ordinary polynomial size remain open.

## Verification

[RandomExchange.lean](RandomExchange.lean) checks the small-fiber count, removal of the original selection and averaging over the array and block. Lean 4.19.0 and Mathlib at the revision below, trust zero and warnings fatal, reported only propext, Classical.choice and Quot.sound. [random_exchange.py](random_exchange.py) checks 4,096 triples of observations, 11,520 ordered realizations of 80 exchanges, 1,312 avoidance bounds and 4,980 frozen comparisons, 48 using dependent rows beyond the chosen basis. It exhibits bias from keeping only good starts. Interpolation, switching, conditioning, asymptotics and the application to circuits remain hand arguments. Independent review and priority are open.

From this directory using the sibling project with revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` of its Mathlib dependency, run

```sh
python3 -B random_exchange.py
sourceFile="$PWD/RandomExchange.lean"
(cd ../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
