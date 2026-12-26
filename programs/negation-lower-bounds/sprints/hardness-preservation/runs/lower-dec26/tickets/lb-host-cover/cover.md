# A single exchange defeats a small OR of signed CNFs

**HOST · family · candidate lower bound.** Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\lambda=\log_2 m`$ and $`\nu=\log_2\lambda`$. Take the least prime $`m\ge L^2\ell^3`$ and the fixed [Kardeş seed, v1, §3, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) with the [CKR parameters, v2, proof of Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12). Thus

```math
 k=\Theta(\sqrt m)=\Theta(L\ell^{3/2}),\quad
 c=\Theta(k/\lambda)=\Theta(L\sqrt\ell),\quad
 c\lambda\le(1/2-\gamma)k
```

for a fixed $`0\lt\gamma\lt1/2`$. A witness is the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct values. Identify a word with its set of ones. Let $h$ test containment of a witness.

Fix any constant $`\eta\gt0`$. At **each** integer weight

```math
\eta m\le p\le 2^{-1+\gamma}m
```

require a signed OR of CNFs to accept every true $p$-set $X$ with $`h(X\setminus\{v\})=0`$ for some $`v\in X`$. Require rejection only of false $p$-sets missing **at most one** element of a witness. Impose no other conditions. Charge literal occurrences over the whole OR. Both signs are free to use at any position at this price. There are no other signals. For every fixed $`0\lt\epsilon\lt1`$, at all sufficiently large lengths the price must exceed

```math
2^{(1-\epsilon)c\nu}.
\qquad (1)
```

In particular the [anchor promise](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) in $`[m/32,m/16]`$ has **no** polynomial cover. Its negative promise includes every loser used here. No common implementation across weights is needed for the bound. We also give a range of decreasing densities below.

## Keeping two kinds of positions live

Sample a polynomial uniformly by its $c$ coefficients and let $S$ be its image, **before** checking validity. Independently choose a uniform $2k$-set $R$. Leave $`\Lambda=S\cup R`$ live. For any $J$ of size at most $c$,

```math
\Pr[J\subseteq S]\le(k/m)^{|J|},\qquad
\Pr[J\subseteq\Lambda]\le (3k/m)^{|J|}.
\qquad (2)
```

Indeed assigning the members of $J$ to distinct evaluation points gives at most $`k^{|J|}`$ choices and interpolation gives probability $`m^{-|J|}`$ per assignment. For the union, sum over which members are entrusted to $R$, using sampling without replacement and independence. This uses the inclusion property of [CKR, Lemma 2.5](https://arxiv.org/pdf/2012.03883v2#page=7). The expected number of equal pairs of evaluations is $`\binom k2/m=O(1)`$, so $S$ is valid with probability $`1-O(1/k)`$.

Fix a uniform set $B$ of $`p-k`$ ones outside $`\Lambda`$ and assign all other exterior positions zero. Put $`P=B\cup R`$, of size $`p+k`$. With probability $`1-o(1)`$ **every** witness has more than $`\alpha k`$ positions outside $P$, for some constant $`\alpha\gt0`$. To see this, even conditional on $S$, any fixed set $T$ satisfies

```math
\Pr[T\subseteq P\mid S]\le
\left(\frac{2k}{m}+\frac{p-k}{m-3k}\right)^{|T|}
\le (2^{-1+3\gamma/2})^{|T|}
\qquad (3)
```

eventually. Partition it between $R$ and $B$. Given $`S,R`$, the conditional inclusion probability for the part assigned to $B$ is zero if it touches $`\Lambda`$ and otherwise bounded by the corresponding power of $`(p-k)/(m-3k)`$. Average the other part over $R$ and sum. For an individual witness with at most $`j=\lfloor\alpha k\rfloor`$ positions outside $P$, discard exactly $j$ of its positions so that all the rest lie in $P$. A union bound over witnesses and discarded positions gives

```math
2^{(1/2-\gamma)k}\binom{k}{j}
(2^{-1+3\gamma/2})^{k/2-j}=2^{-\Omega(k)}
```

as an upper estimate, choosing $`\alpha`$ sufficiently small. At $`\alpha=0`$ the exponent per $k$ is $`-\gamma/4`$, and $`\log_2\binom{k}{j}/k`$ is at most $`\alpha\log_2(\mathrm e/\alpha)`$ for small positive $`\alpha`$.

## An accepting path must read many positions

Suppose $S$ is valid and the pool $P$ has the property just proved. Take $`K\subseteq S\setminus P`$ inclusion-minimal with $`h(P\cup K)=1`$. It exists since $`S\subseteq P\cup(S\setminus P)`$. Every true subset of $`P\cup K`$ contains all of $K$, and $`|K|\gt\alpha k`$. Choose any witness $`W\subseteq P\cup K`$. Since $`|W|\le k`$, choose a $k$-set $U$ with

```math
W\setminus B\subseteq U\subseteq R\cup K,\qquad X=B\cup U.
```

There is room since $`|R|=2k`$. Then $`K\subseteq U`$, $X$ is a true $p$-set and $`R\setminus X`$ has size at least $k$. For all $`v\in K`$ and $`w\in R\setminus X`$ the words

```math
X\setminus\{v\},\qquad Y_{v,w}=(X\setminus\{v\})\cup\{w\}
```

are false by minimality. Thus $X$ is required, and each $`Y_{v,w}`$ has weight $p$ and misses just $v$ from $W$. All these $p$-sets extend the **same** exterior assignment. The minimization is as in the [earlier exchange argument](https://github.com/amcnamara/research-complexity/blob/7209ab43ff79c7d27b4b482eb0ad2ce4bfc67c3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/exchange.md#a-set-of-necessary-positions). Here the reservoir itself stays live, independent of the polynomial and included in the switching estimate.

If a CNF accepts $X$, its path in any decision tree under this restriction must query all of $K$ or all of $`R\setminus X`$. Otherwise a missed position from each gives an identical path on $`Y_{v,w}`$, contradicting rejection by the OR. Hence some restricted CNF needs depth greater than $`\alpha k`$. This argument works after **all** the choices of $`S,R,B,K,W,U`$. In particular $K$ need have no independence or interpolation property.

## No paid CNF can retain that depth

Use the [biased switching estimate, (1)–(4)](switching.md) with $`q=3k/m`$ and $`f=p-k`$. Discard identically false terms coming from an empty clause. An empty conjunction alone fails on any of the required losers constructed above, which exist at all sufficiently large lengths. Thus the number of remaining CNFs and the total number of clauses are each at most the literal count. Assume both are at most $`2^{(1-\epsilon)c\nu}`$. Take

```math
H=c\nu,\qquad s=\lceil c/\sqrt\lambda\rceil,\qquad t=c-s,
\qquad a=\lceil 32H/\rho\rceil,\quad b=\lceil 32H/(1-\rho)\rceil ,
\qquad \rho=\frac{p-k}{m-d}
```

separately for every possible live size $`d\le3k`$. We have $`s=o(c)`$, $`t+s-1\le c`$ and $`s\le\min(a,b)/2`$ eventually. Both $`\rho`$ and $`1-\rho`$ are bounded below by constants, uniformly. We give the losses before multiplying by the counts of formulas and clauses and the polynomial in (4) of that estimate.

* The two failures for dropped clauses are each at most $`\exp(-16H)`$ since $`a-s\ge a/2`$ and $`b-s\ge b/2`$.
* The chance a marked set has too many live positions is at most $`(\mathrm e(a+b)q/s)^s`$. Here $`(a+b)q=O(H/k)=O(\nu/\lambda)`$ and $`\log_2 s=(1/2-o(1))\lambda`$. Thus the probability is $`2^{-\Omega(c\sqrt\lambda)}`$.
* The query factor satisfies $`Q=O(H/k)=O(\nu/\lambda)`$, using $`k^2=\Theta(m)`$. For large $m$, the sum of the path terms is at most
```math
 2Q^t\le 2^{1-(c-s)(\nu-\log_2\nu-O(1))}
          =2^{-(1-o(1))c\nu}.
```

Consequently the probability that some restricted CNF has minimum decision depth at least $t$ is $`o(1)`$ since $`\lambda=o(c\nu)`$, $`t=o(k)`$ and $`\epsilon`$ is fixed. The probability that the witness and pool conditions hold tends to one, so the two conclusions contradict each other. This proves (1). The proof bounds the number of clauses and of nonconstant CNFs even when a clause is reused, since the clause failures in switching need only be counted once per distinct clause. The literal occurrence convention already suffices.

## Decreasing densities

Write $`\delta=p/m`$ and keep $`\delta\le 2^{-1+\gamma}`$. The construction and exchange work without change for $`p\gg k`$, where here this means $`p/k\to\infty`$. The estimates give two useful extensions.

1. If $`\delta\ge\lambda^{-\beta}`$ for fixed $`0\lt\beta\lt1`$, the lower bound becomes $`2^{(1-\beta-\epsilon)c\nu}`$ for any fixed $`0\lt\epsilon\lt1-\beta`$. Indeed $`\rho=\Theta(\delta)`$ and the bound on each of $`(a+b)q,Q`$ becomes $`O(\nu/\lambda^{1-\beta})`$. The estimate for marked sets still holds and the path exponent gains the factor $`1-\beta-o(1)`$.
2. Whenever $`\delta k/L\to\infty`$, **every** ambient polynomial price fails. To test price $`n^A`$ for fixed $`A\gt0`$, keep $`s,t`$ and take $`H=\max\{(A+1)L,s\}=\Theta_A(L)`$. Then $`(a+b)q,Q=O(H/(\delta k))=o(1)`$, using the two separate sign prices in switching. The bounds for dropped clauses and marked sets beat the price, and $`t/L\to\infty`$ suffices for the path sum.

These conclusions apply along any sequence satisfying the respective conditions. They leave the low range $`p=O(mL/k)`$ and weights above $`2^{-1+\gamma}m`$ untreated by this estimate. Some very high layers have empty promises. For instance if $`m-p+1\lt m/k`$, a uniformly translated image of an injective linear polynomial avoids the missing positions with positive probability by the union bound. For large parameters this polynomial is allowed and every such $p$-set remains true after any single deletion.

## A distribution common to all the formulas

The deterministic conclusion already answers the cover question. In fact condition the construction only on validity and the pool property, make its witness and padding choices deterministically, then choose $`v,w`$ independently uniformly in $K$ and $`R\setminus X`$. This law uses no circuit data. For any OR $G$ within one of the budgets just excluded, even without correctness assumptions,

```math
\Pr[G(X)=1,\ G(Y_{v,w})=0]\le
o(1)+\frac{t}{\alpha k}+\frac{t}{k}=o(1).
```

The conditioning costs $`1+o(1)`$ in the switching failure. Outside that failure, if $X$ is accepted, select one accepting path before sampling $`v,w`$. Rejection at the exchange requires at least one of the sampled positions to be queried. This also excludes a distribution over such covers with pointwise success bounded above $`1/2`$ by a constant on both promises, by averaging over its independent draw. No loss estimate concerning randomized counts or general rank tests is needed.
