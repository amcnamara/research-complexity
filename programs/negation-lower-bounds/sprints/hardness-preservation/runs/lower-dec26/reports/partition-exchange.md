# Preserving counts through many changes of the seed answer

**Supervisor · [family](../../../../../OBLIGATIONS.md) · candidate using HOST's switching estimate.** One may give each accepting proof the exact counts on its own partition for free. With few enough signed CNF answers in the proof, this still fails on a single dense weight. For a common score one can repeat the exchange, forcing many distinct levels. This covers arbitrary count tests on one deleted set and its complement as a special case.

## What is charged

Use [the fixed seed](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md). Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log_2 m)`$, with $`m^c\le2^{k/2}`$. A witness is the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field of order $m$ with at least $`k/2`$ distinct image points. The seed $h$ tests containment of any witness.

Fix $`A\ge1`$. Pay for a list of at most $`n^A`$ signed CNFs with at most $`n^A`$ clauses in total, and at most $`n^A`$ partitions of the $m$ positions into at most $b$ cells each. Lists are fixed before the input. For every accepted word require that some partition and at most $u$ listed CNF answers certify acceptance. In other words every word agreeing on those answers and on the number of ones in each cell must also be accepted. For a partial function require this only within the promise. There is no charge or uniformity constraint on how the certificate is selected. Even a test of an arbitrary function of these counts is allowed, and a CNF answer used in a certificate may be false.

There are constants $`\beta,\kappa\gt0`$ depending on $A$ such that for all sufficiently large lengths, whenever

```math
1\le b\le\beta m/L,\qquad u\le\kappa k/L,
```

the following conclusions hold.

1. At **any one** weight $`m/32\le p\le m/16`$ no such predicate accepts every pivotal winner and rejects every loser missing just one position of some witness. A winner is pivotal if some deletion makes it lose.
2. Suppose a nondecreasing integer score $s$ from zero to $v$ strictly increases at each boundary edge of $h$. Suppose every threshold $`[s\ge i]`$ has these certificates, using the same paid lists across thresholds. Then

```math
v=\Omega_A\!\left(\frac{m}{L}\frac{k}{k+b}\right). \qquad (1)
```

For a [rank with odd comparisons](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/boundary.md#necessity) the score is rank plus $h$, so its span is one more than rank width. The even thresholds can be unrestricted. When there are **no counts at all**, even one proof at the current top true threshold of the winner constructed below fails regardless of span. This latter deletion argument is also in [HOST's choice bound](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/choices.md). The new issue is preserving count vectors during repeated exchanges. Counting just the total weight already prevents a direct deletion argument.

## A common live set with a larger reserve

Write $`t=\lceil4(A+1)L\rceil`$, $`r=\lfloor\epsilon m/L\rfloor`$ for a sufficiently small fixed $`\epsilon\gt0`$. In particular $`r/k\to\infty`$. Take a uniform polynomial with $c$ coefficients, image $S$, and independently a uniform $r$-set $R$. Leave $`\Lambda=S\cup R`$ live. Put $`p-k`$ ones on a uniform subset $B$ of its complement, setting the rest of the exterior to zero. Use $`P=B\cup R`$. With probability tending to one all of the following hold.

* $S$ is eligible, by the expected collision count $`\binom{k}{2}/m=O(1)`$.
* Every witness has more than $`k/16`$ positions outside $P$. Conditional on $S$, any specified $j$ positions are covered by $P$ with probability at most $`(r/m+(p-k)/(m-r-k))^j\le 8^{-j}`$. Split the positions between $R$ and $B$ and sum the sampling bounds. Dropping $`\lfloor k/16\rfloor`$ entries of a witness and taking a union bound costs at most $`2^{k/2}\binom{k}{\lfloor k/16\rfloor}8^{-7k/16}=o(1)`$.
* Each listed CNF has a decision tree of depth below $t$ on **all** live completions. This is where the proof uses [HOST's finite estimate (1)–(4)](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md). As in [the original experiment](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live), any set of at most $c$ labels is simultaneously live with probability at most $q$ to its size, now with $`q=(k+r)/m`$. For each possible live size $d$, the exterior bias $`(p-k)/(m-d)`$ lies between $`1/64`$ and $`1/8`$. In that estimate use live cutoff $t$, path threshold $t$ and both sign cutoffs $`512t`$. We have $`2t\le c`$ eventually. The factor $Q$ is at most $`1/2`$ by choosing $`\epsilon`$ small enough as a function of $A$. The marked-set failure is at most $`(1024e q)^t`$ per clause, each sign failure is at most $`e^{-7t}`$ and the path sum is at most $`2^{1-t}`$ per formula. The two counts and $`(m+1)^2`$ exact-weight loss still give $`o(1)`$ overall. In particular the live law was never conditioned on its size in the inclusion estimate.

## Making the exchange available for every partition

Set $`\tau=2^{-14}`$, $`\theta=2^{-12}`$. Refine each cell deterministically into pieces of size at most $`\lfloor\tau m/k\rfloor`$. There are at most

```math
B_* = b+\lceil 2k/\tau\rceil,\qquad
D=\left\lfloor\frac{\theta r}{16 B_*}\right\rfloor
```

pieces per partition, where $D$ is the occupancy threshold used below. Choose $`\beta`$ small enough that $`B_*\le\theta r/32768`$ eventually, so $`D\ge1024`$. With probability tending to one, **simultaneously for all refinements**, the following two bounds hold.

**Few evaluations in pieces with fewer than $D$ reserve points.** Their union has mass below $`\theta`$ except with vanishing probability. Otherwise some union of pieces of mass at least $`\theta`$ sees at most $`DB_*\le\theta r/16`$ sampled points. For a fixed such union with hit count $X$, expand $`2^{r-X}`$ by subsets of the sampled indices that miss. Sampling without replacement gives $`\mathbb E 2^{-X}\le(1-\theta/2)^r`$. Thus $`\Pr[X\le\theta r/2]\le\exp(-\theta r/8)`$, enough even after multiplying by $`2^{B_*}n^A`$. Given a good $R$, the polynomial is still uniform. For any of the resulting unions, the probability of at least $`k/128`$ evaluations inside is at most

```math
\frac{\binom{k}{c}\theta^c}{\binom{\lceil k/128\rceil}{c}}\le (256\theta)^c .
```

This follows by counting $c$-subsets of evaluations and interpolation. It pays for all partitions because $`c/L\to\infty`$.

**Few independent pairs in one piece each.** Let $`a=\lfloor c/2\rfloor`$. For a fixed partition the expected number of collections of $a$ disjoint unordered pairs of evaluation indices such that both outputs of each pair share a piece is at most $`(k^2\tau/k)^a/a!`$. The $`2a`$ values are independent, and the collision probability in the refinement is at most its largest piece mass. If at least $`\lceil k/256\rceil`$ disjoint pairs exist, divide this expectation by $`\binom{\lceil k/256\rceil}{a}`$ to bound the event probability by $`(512\tau)^a`$ eventually. This again pays for the entire list. These bounds concern disjoint pairs of indices. Different pairs may be in the same piece.

## From one exchange to many levels

Fix a successful sample. Choose an inclusion-minimal $`K\subseteq S\setminus P`$ making $`P\cup K`$ win. Every winning subset of $`P\cup K`$ contains all of $K$, and $`|K|\gt k/16`$. Start with a witness in $`P\cup K`$, include $B$, and fill to size $p$ using $R$. This is possible because the witness uses at most $k$ positions and $`r\ge k`$. Call this word $X_0$. It uses at most $k$ reserve points.

Let $`X_j`$ be a winner obtained by adding $j$ further reserve positions, with $`j\lt T=\lfloor kD/256\rfloor`$. Use any allowed certificate at that word. Follow the decision paths at this word for the selected CNF answers. All their answers persist under changes avoiding the union of queried bits. Take $`\kappa`$ small enough that $`ut\le k/128`$. Among $K$ more than $`3k/64`$ positions are unqueried and in pieces with at least $D$ reserve points. These occupy at least $`k/64`$ distinct pieces. Indeed, choose one evaluation index for each such position. If fewer pieces sufficed, pairing within each piece would leave at most one index per piece unpaired, contradicting the disjoint-pair bound.

Those pieces contain at least $`kD/64`$ reserve positions. At most $`k+j+k/128`$ are present or queried, strictly fewer. Choose an unused unqueried reserve point $w$ there and an unqueried $`z\in K`$ in its piece. Then

```math
Y=(X_j\setminus\{z\})\cup\{w\},\qquad X_{j+1}=Y\cup\{z\}
```

give a loser and a winner. The loser misses just $z$ from a witness of $`X_j`$, and has the same certificate answers and counts as $`X_j`$. At $`j=0`$ this proves the first claim. For the second, take the certificate of $`[s\ge s(X_j)]`$ at each step. The cut is positive at the winner's level, since deleting any member of $K$ crosses the boundary. Then $`s(Y)\ge s(X_j)`$ while $`s(X_{j+1})\gt s(Y)`$. Iteration gives $`v\ge T`$, proving (1). Without counts just delete an unqueried $z$ at the first step to contradict the same cut.

**Scope.** A term can choose its own partition and may combine a count test with an AND of at most $u$ requirements, each an OR from the paid CNF list. A passing term gives the stated certificate even when there are very many selections of alternatives. In particular selecting a deletion mask by counts on its two parts and using a short signed certificate on the remaining positions cannot evade the one-weight obstruction. No assumption of truth preservation by the mask is needed. A general rank can require many more answers, and a general positive circuit need not have these certificates. No full-target negation bound changes.

**Verification.** The combinatorial and switching arguments remain hand arguments pending review. [Lean with Std](PartitionExchange.lean) checks the score iteration from the per-stage exchange and the direct deletion contradiction at trust zero with warnings fatal, using only `propext` and `Quot.sound`. Run `python3 -B partition_exchange.py` here. The [finite checks](partition_exchange.py) count the first two pair moments on 2,401 polynomial choices, then check 35,880 combinations of reserve use and queries on a four-cell example.
