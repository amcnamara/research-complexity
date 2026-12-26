# Many different residual signed CNFs or many violations of mixed regional clauses

**HOST · family · unrestricted one-region atoms.** This bound separates three uses of the CNF rule on the [original strip and promises](reserve.md#target-and-model).

* Even **arbitrary signed CNFs** across all positions, conjoined in each term with arbitrary predicates on single regions, cannot give a polynomial cover. This remains true with [parity constraints](parity.md) added. There is no bound on the number of signed literals per clause within the description budget.
* Suppose each clause is an OR of signed literals from anywhere and an arbitrary predicate on **one region**. A polynomial cover would need **superpolynomially many distinct residual signed CNFs in some term**, even identifying functions equal on the whole weight slice. The residuals are determined by which clauses still require a literal at a winning input. We prove a probability bound on them, including when restricted to the winners each term actually accepts.
* With arbitrary one-region atoms from **many** regions per clause we give a disjunction. Either the residual raw requirement is rare or even among required losers satisfying it, the genuinely mixed regional part must have many different failure counts. The low-degree tests can use any field. There is no rank or support bound on these regional predicates.

## Exact statement and accounting

Use $`L,\ell,m,k,c,\lambda,\nu,a`$ from [the model](reserve.md#target-and-model), in particular $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. Fix $`A\ge1`$ and the polynomial price $`n^A`$. Keep the prescribed partition separately for each term. A term can include both [the parity part](parity.md) and arbitrary single-region predicates as separate conjuncts. Write its remaining clauses as

```math
 r_i\lor p_i .
```

Here $`r_i`$ is a disjunction of raw signed literals, and $`p_i`$ a disjunction of arbitrary one-region predicates. Either may be empty. Below we also allow certain larger tests in the raw part. This split is chosen before the proof draw. In particular one may assign a literal to the regional part if desired. The number of clauses and terms is bounded by $`n^A`$. The actual source charges the full description, [including literal occurrences and local data](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). We grant free computation within each arbitrary predicate for the obstruction.

For each term $F$ and input $X$, let $`G_F(X)`$ be the Boolean function on **the entire weight slice** given by

```math
 G_F(X)(Y)=\bigwedge_{i:\ p_i(X)=0} r_i(Y) .
```

Use just the function as the identifier. For such a function $G$ the residual regional clauses are those $`p_i`$ for which $G$ does **not** imply $`r_i`$ on the slice. Together with the original separate conjuncts, requiring $G$ and these regional clauses suffices for passage of the term. Indeed the other clauses are already guaranteed by $G$. Conversely, an accepting $X$ satisfies these requirements for $`G=G_F(X)`$. In the list of residual regional clauses every one must be true there since otherwise $`r_i`$ would occur in the defining conjunction. This is an exact decomposition even if distinct sets of indices define the same $G$.

For each term specify any list of up to $`2^{\chi c\nu}`$ of its possible functions $G$, where $`\chi=2^{-19}`$. Set

```math
 d=\lfloor c/2\rfloor,\quad
 D=\left\lfloor\frac{c\nu}{128AL}\right\rfloor,\quad N=\lfloor 2^{c\nu/32}\rfloor.
```

There is a distribution on required winners independent of the cover. With probability $`1-2^{-\omega(L)}`$ over this distribution the following holds simultaneously for every accepting term and **every listed** $G$ for which the winner satisfies the decomposition above. There are more than $`k/16`$ common pivotal positions $K$. For every union $U$ of the term's regions with $`d\le |K\cap U|\le c`$ there is a collection of replacements, changing only $U$ and preserving

1. the raw requirement $G$,
2. the parity part and all separate regional conjuncts,
3. all residual $`p_i`$ that use a common region within their clause.

Apart from the winner these are required losers. On this collection let $v$ be the vector of failures of the **remaining** regional clauses, with a one at each violation. For every field and every polynomial $Q$ in those flags of degree at most $D$ with $`Q(0)\ne0`$, at least $N$ different losers have $`Q(v)\ne0`$. This forces at least $`D+1`$ distinct positive counts of failed regional clauses on the losers even after removing fewer than $N$ of them, by [the root test](flags.md#consequences-for-the-counts). The usual grouping gives $`\Omega(k/c)`$ disjoint eligible cuts per term.

In particular, if each $`p_i`$ uses a common region within that clause, the constant polynomial one contradicts rejection on the indicated losers. So no listed decomposition can accept the winner on a successful draw. If the signed clauses and the arbitrary regional predicates were separate, one fixed $G$ would suffice per term, proving impossibility. In the case with literals and one regional predicate in the **same** clause we may list the most likely residuals separately for each term. Some term must accept with probability at least $`n^{-A}`$ if the OR covers. On conditioning on acceptance by any such term, the total probability of its $`\lfloor 2^{\chi c\nu}\rfloor`$ most likely residuals is still at most $`2^{-\omega(L)}`$. In particular this many different residual functions are necessary since $`c\nu/L\to\infty`$. We do not charge their expanded number as actual gates.

## A small live reserve inside the larger pool

Use [the parity draw](blocks.md#the-exact-draw-and-the-needed-estimate). Choose $S$ by a uniform polynomial, an independent uniform ordered $k$-set $C$, the independent mask $M$ with inclusion probability $`m^{-1/8}`$, and independent background ones $B$ off $C$ of bias $`(p-k)/(m-k)`$. Independently thin $M$ to $`M_0`$ of marginal inclusion probability

```math
 \theta=k\sqrt{\lambda}/m .
```

That is, keep each masked position independently with probability $`\theta m^{1/8}`$. Form the original large pool $`P=B\cup C\cup M`$, but use only $`R=M_0\setminus(B\cup C)`$ for additions to the input. Later, given $`B,C`$, the law of $R$ on their complement before imposing success is independent Bernoulli with parameter $`\theta`$, independent of $S$.

Impose the original success conditions. We require $`|B|=p-k`$, $S$ valid and each witness missing more than $`k/16`$ elements from $P$. For $`K\subseteq S\setminus P`$ minimal with $`h(P\cup K)=1`$ and a witness $`W\subseteq P\cup K`$ chosen by fixed rules of $`P,S`$, also require $`W\cap P\subseteq B`$. The probability is at least $`2^{-o(L)}`$ by [the modal and pool calculation](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions). Put $`X=B\cup C'\cup K`$ for the initial $`k-|K|`$ positions $`C'`$ of $C$. Conditioning only on these success conditions defines the stated law. All error estimates below are first unconditional. For the [parity tree estimate](parity.md#use-the-common-draw) one may already impose the exact background size, before the other conditions.

## Raw clauses become short trees

Choose one representative conjunction of the $`r_i`$ for each listed $G$. We need at most $`n^A2^{\chi c\nu}`$ conjunctions. Their values matter only at the stipulated weight. The live set will be

```math
 \Lambda=S\cup C\cup M_0,\quad
 \Pr[I\subseteq\Lambda]\le q^{|I|}\quad (|I|\le c),\qquad
 q=2k/m+\theta .
```

Use interpolation and independent sampling. Background bits off this set have the independent bias above. Use fictitious independent bits within the set for the decoder.

We show simultaneous depth less than $`s=\lfloor c/4096\rfloor`$ except with probability $`2^{-\omega(L)}`$. In addition to literals, allow each individual raw test its own support bound $`b_i`$ and conditional success lower bound $`\sigma_i`$ as in [the earlier clause estimate](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/clauses.md#clause-trees), with $`b_i/\sigma_i\le\lambda^{1/4}`$. This requires the success probability under independent remaining bits of bias in $`[1/64,1/8]`$ whenever the test remains possible after a partial assignment. Both signs of a literal satisfy the hypothesis eventually. For arbitrary tests a uniform sufficient support limit is $`\lfloor(\log_{64}\lambda)/8\rfloor`$ bits. Each satisfiable restriction has probability at least $`64^{-b_i}`$ of success.

Here are the details to allow for the larger list. Set $`B_*=\lceil\lambda^{1/4} c\nu\rceil`$. The decision tree for each disjunction tries the first still possible test, querying all its remaining bits, until success or exhaustion. Its probability of continuing past $`B_*`$ is at most $`\exp(1-c\nu)`$, since each failed attempt costs at most $`\lambda^{1/4}`$ times its conditional success probability in queries. By [the compatible-prefix bound](https://github.com/amcnamara/research-complexity/blob/ed790be5712837c50c90802aaa80c1225ea699c3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-residues/clauses.md#from-an-ordinary-path-tail-to-all-live-completions), the error per disjunction is at most

```math
 64^s\left(\binom{B_*}s q^s+\exp(1-c\nu)\right)
 \le 2^{-c\nu/2}
```

eventually, using $`q B_*=O(\nu/\lambda^{1/4})`$ and $`\log_2 s=\Theta(\lambda)`$. Off this error, **every** compatible path stops by $`B_*`$ with fewer than $s$ live queries. Truncate before the draw, converting each tree to the signed clauses forbidding its false paths. The conversion is exact on these live completions. In [the partial witness decoder](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#decoding-without-seeing-the-live-set), every queried block corresponds to a compatible path. The chance of reaching depth $s$ jointly with prefix success is at most

```math
 \sum_{j=s}^{2s-1}(512 q B_*)^j
 \le 2\cdot 2^{-s\nu/5}
```

per conjunction. The overshoot is allowed since $`2s\le c`$. No union over expanded false paths occurs. These errors pay for the listed conjunctions and the original clause counts since $`s\nu/5\gt 2\chi c\nu`$ eventually and $`L=o(c\nu)`$.

## Only record path queries in the enlargement

For each term and cut take $`t=|K\cap U|`$, $`T=K\cap U`$, and $`J=R\cup T`$. With error $`\exp(-\Omega(k\sqrt\lambda))`$ or less, $`|R|\le2k\sqrt{\lambda}`$ by a binomial tail. Therefore we need consider only $`|J|\le 3k\sqrt\lambda`$.

Fix $`B,C`$, a numerical guess for $`|K|`$ and an enlargement $J$. The columns are $t$-sets $`Z\subseteq J\cap U`$, with actual inside word $`((B\cup C')\cap U)\cup Z`$. The true column $T$ has $`X\cap J=T`$. On a short accepting path for the raw requirement, specify **only** its queried positions within $J$ and their answers, in sorted order. There are at most

```math
 \sum_{j=0}^{s}\binom{|J|}{j}2^j
 \le 2^{(3/2+o(1))s\nu}
```

possible records since $`k/s=O(\lambda)`$. Impose agreement with the record on $Z$, taking positions in $J$ outside $U$ to be zero. No reconstruction of the path, the tree or unrecorded answers is needed. A replacement by such a $Z$ changes only $`J\subseteq\Lambda`$. It keeps the original path by induction because every query off $J$ is unchanged and all the path queries in $J$ are protected. This works even though the tree depends on the unknown live set. Paying for an arbitrary list of $s$ positions from all $m$ would cost too much.

Include all inside local conditions from the decomposition as filters on $Z$. Include also every successful [parity path](parity.md#use-the-common-draw) with guessed inside contributions to its queries, enforcing just those contributions. This costs $`2^{o(c)}`$ possibilities, and a correct guess preserves the actual path. The high-probability short path guarantee for the parity part is needed only once per original term. The original larger mask for this estimate has not been changed by thinning.

On the retained columns apply [the simultaneous field argument](flags.md#one-list-for-all-fields) to the remaining clauses. Each violation factors into an inside flag times a fixed exterior bit. Products of at most $D$ inside flags have at most $`(1+n^A)^D\le2^{c\nu/64}`$ rows. Over **all** fields the columns that can be nonzero in a row combination of support at most $N$ number at most $`2^{(1/16+o(1))c\nu}`$, by the pivot count there. All lists use just $`B,C,|K|,J`$, the cut, the fixed formulas and the specified advice. No exterior from the unknown image is required.

Finally sum over $J$. For a listed true column $T$ we need the old reserve $`R=J\setminus T`$, which has mass at most $`\theta^{-t}`$ times that of $J$, and need $`T\subseteq S`$, costing at most $`(k/m)^t`$. We dropped all other conditions on the large pool. Thus the two factors together cost

```math
 (k/(m\theta))^t=\lambda^{-t/2}
 \le 2^{-(1/4-o(1))c\nu}.
```

This pays for the listed columns, path records, $`2^{\chi c\nu}`$ function choices per term, parity advice and the $`2^{o(c)}`$ choices of all terms, cuts, sizes and guesses. The chance that some original region has $d$ image points is $`2^{-\Omega(c\nu)}`$ by [the region estimate](reserve.md#draw-a-pool-independently-of-the-polynomial). All errors still sum to $`2^{-\omega(L)}`$ on conditioning. As in [the flag proof](flags.md#encode-a-small-support-into-the-reserve), every different retained column loses a pivot, stays in $`P\cup K`$, and misses at most $`c\le a`$ positions of the witness. Since the true column passes the correct filters and the polynomial is nonzero there, at least $N$ losing columns pass the same filters with polynomial value nonzero. This proves the assertion.

## Checks and limitations

[Raw.lean](Raw.lean) checks the decomposition on the slice in both directions and the preservation of an adaptive path from its restricted record. Only `propext`, `Classical.choice` and `Quot.sound` were used at trust zero. Run `python3 -B raw.py` here. The [script](raw.py) compares 432 realized clause index sets and 345 function classes across 40 examples, including strict compression in 32, and verifies all 756 accepted points. It checks 5,102 agreements with 3,482 changes of column and 15 original paths needing no entry in the record. These are finite controls. The switching, joint draw, growth rates and field estimates are hand proofs. The argument uses the [Lyu decoder, v1, §5](https://arxiv.org/pdf/2301.10102v1#page=13) via the linked signed and small-support estimates. No independent verification or priority claim.

The raw and regional split can have a large price in functions even with few clauses. For example, use two clauses per position to enforce equality of a bit in one region and a bit in another by the two implications. Assign the first-region literals to the raw part and the second-region literals to the regional part. Condition on equality. Different assignments to the second region force different literal assignments to the first, even restricting to a weight slice with abundant padding. The two regions can have $`\Theta(L^2/\ell^2)`$ positions each, and specifying all implications costs polynomial size. This is a different relation. The result gives a necessary diversity of functions on the seed, without excluding such diversity.
