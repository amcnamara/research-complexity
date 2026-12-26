# Many losing replacements agree under low-degree tests of clause failures

**HOST · family · unrestricted mixed clauses.** We give a necessary condition even when every clause may combine arbitrary predicates from **all** regions. Write $`L,\ell,m,k,c,\lambda,a`$ as in [the strip and promises](reserve.md#target-and-model). Take $`A\ge1`$ fixed. Suppose an OR with at most $`n^A`$ terms and at most $`n^A`$ clauses per term satisfies the promises at a weight $`m/32\le p\le m/16`$. Use the specified partitions, separately per term. No degree, rank, or support bound inside one region is imposed on an atom.

Let $`v_F(Y)`$ be the Boolean vector of false clauses of term $F$ on $Y$, with a **one** exactly for each violation. Define

```math
 D=\left\lfloor\frac{c\lambda}{128AL}\right\rfloor,\qquad
 N=\lfloor 2^{c\lambda/16}\rfloor,\qquad
 d=\lfloor c/2\rfloor .
```

**Claim.** There is one required winner $X$ and a set $`K\subseteq X`$ of more than $`k/16`$ pivotal positions. For **every** accepting term $F$ and every union $U$ of its regions with

```math
 d\le t=|K\cap U|\le c,
```

there is a fixed collection of replacements within $U$. Except for the unchanged word all are required losers, each missing at most $t$ positions of the same witness in $X$. For **every field** and **every polynomial** $Q$ of total degree at most $D$ in the violation bits, with $`Q(0)\ne0`$, at least $N$ distinct losers among these replacements have

```math
 Q(v_F(Y))\ne0 .
 \qquad (1)
```

The field and polynomial may be chosen after seeing $`X,F,U`$ and all replacements. There are $`\Omega(k/c)`$ disjoint such cuts in each accepting term, by grouping consecutive regions in any order. This result does not say that any one loser works for all polynomials.

### Consequences for the counts

* The number of false clauses takes at least $`D+1=\Omega(k/L)`$ distinct positive integer values on those losers. Even after discarding fewer than $N$ of them this holds. Otherwise over the rationals use the product of the factors $`\sum_i v_i-j`$ over the remaining counts $j$. Thus a polynomial cover in which every required loser violates only $`o(k/L)`$ clauses of each term fails, no matter how wide the mixed clauses or how large their joint rank.
* Color the clauses arbitrarily with at most $D$ colors. At least $N$ of these losers violate an even number from **each** color. More generally assign arbitrary tags in a finite field of order $q$, with $r$ coordinates per tag, and $`r(q-1)\le D`$. At least $N$ losers have sum of tags of violated clauses equal to zero in every coordinate. For (1) use the product over coordinates of one minus the $`(q-1)`$-st power of the tagged sum.
* For each integer $`s\ge1`$ with $`2^s-1\le D`$ at least $N$ losers have total failure count divisible by $`2^s`$. In characteristic two take the product over $`0\le j\lt s`$ of one plus the elementary symmetric polynomial of degree $`2^j`$ in the flags. At weight $z$ that elementary symmetric polynomial is the bit of $z$ at place $`2^j`$, by comparing coefficients in $`(1+x)^z=\prod_{j:\,\mathrm{bit}_j(z)=1}(1+x^{2^j})`$ modulo two.

## One list for all fields

Let $M$ be any zero-one matrix, with $`b\ge1`$ rows and arbitrarily many columns. At most

```math
 N b(1+b\log_2(b+1))
 \qquad (2)
```

column positions can lie in the support of **some** row combination with at most $N$ nonzero entries, allowing a different field for each position.

Indeed take any ordering of the columns. Every first nonzero position of a combination must be a greedy pivot column over its field. Take all the rational pivot columns and choose a nonzero square minor on them, of order at most $b$. Its absolute determinant is at most $`b!`$ by expansion. Outside the primes dividing this determinant, these pivot columns remain independent. Every prefix rank is at most the rational prefix rank because larger minors vanish over the integers. Hence all prefix ranks and all greedy pivots agree with the rational ones. This includes characteristic zero, and field extensions do not change the ranks. There are at most $`b\log_2(b+1)`$ exceptional prime characteristics, contributing at most $b$ pivots each. The case of rank zero is immediate.

For every column counted in (2), choose one witnessing combination and its field. In a uniform random order that column is first in its chosen support with probability at least $`1/N`$. Sum over the columns and apply the bound on possible pivots in each order. This proves (2).

## Encode a small support into the reserve

Use [the prediction draw](probes.md#a-prediction-bound-for-every-small-menu) with $B$ of size $`p-k`$, ordered $C$ of size $k$, and a Bernoulli reserve $R$ on their complement with probability $`m^{-1/8}`$. Write $`P=B\cup C\cup R`$. The unconditioned image $S$ is independent. Fix $`B,C`$ and a guess at $`|K|`$, so the first $`k-|K|`$ padding positions $`C'`$ are known. For the moment let $K$ be **any** subset of $`S\setminus P`$ of the guessed size and write

```math
 X=B\cup C'\cup K,\qquad T=K\cap U,\qquad J=R\cup T.
```

At a **fixed** enlargement $J$, list all $t$-subsets $Z$ of $`J\cap U`$. On that side use the word $`((B\cup C')\cap U)\cup Z`$. For clause $i$ let $`f_i(Z)`$ indicate that all inside atoms are false there. For any given exterior the violation flag on the assembled input equals $`f_i(Z)`$ times one exterior bit, namely that all outside atoms of this clause are false. This factorization uses only the one-region condition on each individual atom.

Build a matrix with these $Z$ as columns. The rows are all products of at most $D$ of the functions $`f_i`$, including the constant one. Their number is at most

```math
 b\le(1+n^A)^D\le 2^{c\lambda/64}.
```

For **any** exterior and any field, every allowed polynomial in the full flags evaluates to a row combination. Repeated powers of one bit can be collapsed. By (2) at most $`2^{(3/32+o(1))c\lambda}`$ columns may be nonzero in a combination with support size at most $N$. This list depends on the enlargement and the known data but makes no use of the unknown exterior. It already includes the union over fields.

The probability that the true $T$ is such a listed column for any $K$ is at most

```math
 2^{(3/32+o(1))c\lambda}
 m^{t/8}(k/m)^t
 \le 2^{-(3/32-o(1))c\lambda}.
 \qquad (3)
```

Indeed at any fixed $J$ each listed $T$ determines $`R=J\setminus T`$, whose mass given $`B,C`$ is at most $`m^{t/8}`$ times that of $J$. We need $`T\subseteq S`$, so use [interpolation](reserve.md#draw-a-pool-independently-of-the-polynomial) up to $`t\le c`$, then sum the masses of $J$. The exponent uses $`t\ge\lfloor c/2\rfloor`$ and $`k=\Theta(\sqrt m)`$. The guesses, sizes, terms and unions of regions together cost only $`2^{o(c)}`$.

Now [arrange the actual pivotal winner](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions). This event has probability $`2^{-o(L)}`$ or more. The chance of some region among all terms containing $d$ or more image points is $`2^{-\Omega(c\log_2\lambda)}`$ by [the region estimate](reserve.md#draw-a-pool-independently-of-the-polynomial). Thus we can require all properties simultaneously. The grouping argument in [the first cut bound](reserve.md#what-a-mixed-clause-has-to-do) supplies the stated number of cuts. We need only its pivot condition here.

For each cut take the replacements $`(X\setminus T)\cup Z`$. Every $`Z\ne T`$ loses a pivot and lies inside the minimality pool enlarged by $K$, at unchanged weight. At most $`t\le c\le a`$ witness elements are missing. The accepted term gives $`v_F(X)=0`$, so the true column is nonzero in the row combination for $Q$. By (3) on the chosen draw its support exceeds $N$, proving (1).

## What the count alone can buy

For comparison on a different relation, test equality of two $k$-bit strings inside a word of the same ambient length $m$. Place the bits in two allowed regions since $`k=o(b_{\max})`$ for $`b_{\max}=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$. Use complements on separate positions and fixed padding if constant weight $p$ is desired. Each string bit and its complement use two positions with one present, so this takes $4k$ positions and $`p-2k`$ padding ones, possible on the strip. Equality concerns the string bits alone.

Partition the strings into aligned blocks of length $`\lfloor L\rfloor`$ with possibly a shorter final block. For each ordered unequal pair on a block include one clause of signed literals forbidding exactly that local assignment. Equality passes the term and the number of false clauses on an unequal pair is exactly its number of differing blocks. There are $`\lceil k/\lfloor L\rfloor\rceil`$ possible positive counts. Even charging all signed literals and their indices uses only $`O(k\,2^{2L}\log m)`$ bits plus the polynomial partition description. Every individual atom is local. Thus the order $`k/L`$ can already occur at polynomial price for an equality test with $`2^k`$ diagonal points. The count condition does not itself preclude unrestricted mixing for the seed.

[Moazami and Soltankhah, v1, Theorem 3 and §4](https://arxiv.org/pdf/1301.4790v1#page=7) relate covering multiplicities for a complete bipartite graph minus a perfect matching to cross intersection sizes. For an identity submatrix, every rejecting rectangle gives one such biclique. Here the list bound handles sparse exceptions, arbitrary polynomial tests chosen after the exterior is fixed and all characteristics at once. No global identity hypothesis on the seed is used.

[Flags.lean](Flags.lean) proves the two-factor split for mixed clauses and the final double count from the per-order and per-column bounds. It uses at most `propext`, `Classical.choice` and `Quot.sound`. The pivot argument, symmetry, probability and polynomial constructions remain hand proofs. Run `python3 -B flags.py` here. [The script](flags.py) checks 20,160 ordered examples with 192 changes of pivots accounted for by the chosen determinant, the first-position count on a five-column example, and 4,096 pairs in the equality control. No independent review or priority claim.
