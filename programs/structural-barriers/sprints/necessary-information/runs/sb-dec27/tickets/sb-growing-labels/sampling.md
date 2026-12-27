# A quadratic bound up to logarithms

For the [exact model](patterns.md), every fixed $`0\lt\delta\lt1`$ and all positive integers $R,b$,

```math
W(R,b,\lfloor\delta R\rfloor)=O_\delta\big(b^2\log_2(2b)+\log_2(R+1)\big). \qquad (1)
```

In particular the upper bound is within a factor $`O_\delta(\log(2b))`$ of the quadratic scale throughout $`R\le 2^{b^2}`$. For arbitrarily large $R$ the [other bound](upper.md) still gives $`2^{O_\delta(b)}`$ independently of $R$. The proofs use different report formats.

The supplier distributions below control simultaneous misses of **sets** of questions. In a recorded set this bounds the length of the questions on which a frequent label can fail. On the residue, failure of the distribution condition lets us sample whole supplier classes at a price depending on length loss. The two sampling steps require different shattering bounds.

## A sampling fact

For a probability on a finite space, and a family of subsets of VC dimension at most $d$, a list of

```math
s=\left\lceil C(d+1)\epsilon^{-2}\ln(2/\epsilon)\right\rceil
```

independent draws approximates the probabilities of **all** those subsets to additive error $`\epsilon`$ with probability at least one half, for $`0\lt\epsilon\le 1/2`$ and a large absolute constant $C$. VC dimension here means the greatest number of points on which all subsets occur as traces.

Here are details to fix the dependence on $d$. On $n$ positions the trace count is at most $`\sum_{i=0}^d\binom ni`$ by the Sauer bound. Indeed, drop the last position. The traces realized both ways on that position have dimension at most $`d-1`$ on the remaining positions. Counting them once more in addition to all projected traces gives the induction by Pascal's identity, starting at one trace for dimension zero or zero positions. Repeating points cannot increase the bound.

If a sample fails, select a witnessing range. An independent second sample has frequency within $`\epsilon/2`$ of its true probability with conditional probability at least one half by variance at most $`1/(4s)`$ and $`s\epsilon^2\ge2`$. Thus the failure probability is at most twice the probability of some difference larger than $`\epsilon/2`$ between samples. Independently swapping corresponding observations preserves their joint law. Conditional on the pairs, the difference for a fixed trace on the pooled positions has the law of $`s^{-1}\sum_i a_i\sigma_i`$ for independent uniform signs and $`|a_i|\le1`$. Its two-sided tail is at most $`2\exp(-s\epsilon^2/8)`$ by the exponential moment bound $`\cosh u\le\exp(u^2/2)`$.

Put $`D=d+1`$. For $`2s\ge D`$, weighting the binomial sum by powers of $`D/(2s)`$ bounds the pooled count by $`(2\mathrm e s/D)^D`$. The resulting failure bound

```math
4(2\mathrm e s/D)^D\exp(-s\epsilon^2/8)
```

is at most one half for the stated $s$. Indeed $`\ln(2\mathrm e s/D)\le \ln(4\mathrm e C)+3\ln(2/\epsilon)`$ for $`C\ge1`$, and the negative exponent is at least $`CD\ln(2/\epsilon)/8`$ in magnitude.

## Distributions and removal

Write $`r(F,C)`$ for [triangular length](upper.md#1-length-and-cost-of-supplier-sets) on suppliers $F$ and questions $C$. Write $`A_z=\{x\in F:P(x,z)\}`$ and $`M_F(E)=F\setminus\bigcup_{z\in E}A_z`$. We will repeatedly use

```math
r(M_F(E),C)+r(F,E)\le r(F,C) \quad (E\subseteq C). \qquad (2)
```

Just append a list on $E$ to one on the suppliers missing $E$. The VC dimension on $F$ of either the supports from $C$ or all the sets $`M_F(E)`$ is at most $`r(F,C)`$. On shattered suppliers we can isolate each one by a support, in the second case by taking a question from an $E$ missed by all but that one. This yields a triangular list in any order.

Let $`K=2^b`$ and $`p=\lfloor\delta R\rfloor`$. Take $R$ large enough depending only on $`\delta`$ that $`p\ge\delta R/2`$ and the rounding inequality below holds. For all smaller $R$ use at most $R$ public hitting representatives and their labels, at cost $`bR=O_\delta(b)`$. Representatives exist by repeatedly finding a supplier admitting some previously unhit question.

Set $`T=p/(8b)`$, $`H=\lceil\log_2(8b)\rceil`$ and $`L_j=(p/64)2^{-j}`$ for $`0\le j\lt H`$. For lengths $`m\gt T`$ define a price $`\eta`$ as follows.

* For $`m\gt p/64`$ use $`\eta=p/(16R)\ge\delta/32`$.
* For $`T\lt m\le p/64`$ take the unique band $`L_j/2\lt m\le L_j`$ and use $`\eta=2+p/(8HL_j)`$. These bands extend down past $T$.

Start with $C$ all questions. While some nonempty $`F\subseteq X`$ has $`m=r(F,C)\gt T`$ and admits a probability $`\mu`$ on $F$ with

```math
\mu(M_F(E))\le 2^{-\eta r(F,E)}\qquad\text{for every }E\subseteq C, \qquad (3)
```

record $F$, this distribution and all its incident questions in $C$. Delete these questions from $C$. The recorded lengths $`m_i`$ sum to at most $R$, since their lists concatenate. Every later question misses every supplier in the earlier record. Hence there are at most $`8bR/p`$ records in total, including at most $`64R/p`$ large ones with $`m_i\gt p/64`$.

Publicly fix all choices. In any record, for any $y$ and $z$ with $`Q(y,z)`$, each representative $`w\in A_z`$ gives the right answer $`D_2(\beta(w,y),z)=D_1(y,z)`$. This remains valid when the actual supplier is outside $F$.

## The residue fits on the first link

Freeze the remaining $C$. For each $F$ with $`m=r(F,C)\gt T`$, use the finite matrix

```math
a(x,E)=2^{\eta r(F,E)}\,\mathbf 1[x\in M_F(E)]
\qquad (x\in F,\ E\subseteq C).
```

The minimum over row distributions of the maximum expected entry over columns is attained and greater than one, by failure of (3). By finite minimax there is a distribution on $E$ for which the expectation is greater than one for each $x$. Remove any mass on columns of rank zero and renormalize. These columns have constant payoff one, so the strict inequalities persist.

Starting at $F=X$, draw $E$ at the current node from this distribution and replace $F$ by $`M_F(E)`$. Charge $`\eta r(F,E)`$ using the parent set and length. Stop at length at most $T$, allowing an empty leaf. By (2) at most $R$ steps occur. The sum of charged ranks in any band is at most its starting length, even if the last step jumps across several bands. The constant part of the small-band price is paid on a total loss of at most $`p/64`$. Thus every path has total charge at most

```math
p/16+2p/64+\sum_{j=0}^{H-1}p/(8H)=7p/32\le p/4.
```

For fixed $x$, multiply its survival indicator by two to the accumulated charge. Its conditional expectation cannot decrease by the matrix guarantee. Pad with zero charges after stopping. The starting value is one, so $x$ belongs to the final leaf with probability at least $`2^{-p/4}`$.

On random leaf outcomes, take one range for each $x$, the leaves containing $x$. Their VC dimension is at most $R$. Indeed if $a$ leaves are shattered, for each $i$ there is a supplier missing from leaf $i$ alone among them. It was excluded by a question drawn on that path. All the other selected suppliers survived that path and miss this question. These suppliers and questions give a triangular list of length $a$.

Use the sampling fact with $`d=R`$, $`\epsilon=2^{-p/4-1}`$. Fix a list of $s$ leaves covering all suppliers. Its index length satisfies

```math
\lceil\log_2 s\rceil\le p/2+O(\log(R+1))\le 3p/4
```

for the promised sufficiently large $R$ depending only on $`\delta`$. The supplier names the first containing leaf. Within it apply the [one-label refinement](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md#sufficiency-with-one-common-decoder). If some $y$ has no label working on all its permitted incident questions of $C$, partition by $`\beta(x,y)`$. Each nonempty child misses an incident question on which its label fails. Length drops by (2). This gives at most $`K^{\lfloor T\rfloor}`$ final classes per leaf. Their indices add at most $`b\lfloor T\rfloor\le p/8`$ bits, within budget. The observer sends one working $b$-bit label for the residue. The reader uses $`D_2`$ directly.

## Large records need one public list index each

Here $`\eta\ge\delta/32`$. Put $`\rho=1-2^{-\delta/32}\gt0`$. By (3) every incident question has hit mass at least $`\rho`$. Apply the sampling fact on $F$ to the sets $`M_F(E)`$ with $`d=m`$ and $`\epsilon=\min(1/(2K),\rho/2)`$. Fix a public list of

```math
s=O_\delta((R+1)K^2\log(2K))
```

suppliers approximating all these masses. Treat the positions as distinct. Every incident question hits at least a $`\rho/2`$ fraction of them.

Consider **any** labeling of the positions from $`[K]`$. Take a most frequent label $l$ and let $E$ be all recorded questions missing every position with this label. Since at least a $`1/K`$ fraction of the list misses $E$, we have $`\mu(M_F(E))\ge1/(2K)`$. By (3),

```math
r(F,E)\le (b+1)/\eta.
```

The supports of $E$ on the positions have VC dimension at most this length. Repeated suppliers cannot increase it. A random tuple of $`t=O_\delta(b)`$ uniform positions hits every question in $E$ with probability at least one half, by the sampling fact with error $`\rho/4`$. Use the same $t$ for all labelings. A list of $`bs+1`$ independent tuples fails for at least one labeling with probability at most $`K^s2^{-(bs+1)}\lt1`$. Fix a successful list publicly.

Use the actual labels $`\beta(w,y)`$ at the positions. Send $l$, one successful tuple index and the $t$ labels of the tuple. The reader uses the label at the first tuple position admitting its question, if one exists. Otherwise $l$ occurs on a position admitting the question, since the tuple hits every exception. The reader can perform this test from the public lists and the index. The total cost per large record is

```math
b+\lceil\log_2(bs+1)\rceil+bt=O_\delta(b^2+\log(R+1)).
```

## Small records need only labels

Here $`\eta\ge2`$. For the actual $y$ keep every label with $`\mu`$-mass at least $`1/(4K)`$ under $`x\mapsto\beta(x,y)`$. Their combined mass is at least $`3/4`$. Normalize on these labels to a probability $`\nu`$. For every recorded question $z$ let $`H_z`$ be the retained labels occurring in $`A_z`$. Since all suppliers carrying retained labels absent at $z$ miss $z$,

```math
\nu(H_z)\ge 1-\tfrac43\,2^{-\eta}\ge 2/3.
```

The family $`H_z`$ on retained labels has triangular length at most $`1+(b+2)/\eta`$. In a nonempty list the first label is absent at all remaining questions. Its whole fiber misses those questions, so their rank on $F$ is at most $`(b+2)/\eta`$ by (3). The remaining list lifts to actual suppliers by choosing a witness for each diagonal. Absence of its label at later questions guarantees all the required misses.

Thus VC dimension has the same upper bound. By the sampling fact with error $`1/12`$ the observer can select $`O(1+b/\eta)`$ retained labels with repetitions such that a strict majority belong to $`H_z`$ simultaneously for every recorded $z$. Send those labels alone. The reader takes a majority of their $`D_2`$ answers. This is exact whenever required.

For a small record $i$ in band $j(i)$, $`1/\eta_i\le8H L_{j(i)}/p\lt16H m_i/p`$. Consequently

```math
\sum_{\text{small }i} b(1+b/\eta_i)
\le 8b^2R/p+16Hb^2R/p.
```

There are $`O_\delta(1)`$ large records. Including their fields and the final label gives (1). All sampling takes place in existence proofs for public tables or for label lists selectable by exhaustive search. Fix lengths and tie breaking publicly, padding unused fields. The reader chooses the field by its question alone. In particular there is one decoder across all supplier messages, and no randomness on any input.
