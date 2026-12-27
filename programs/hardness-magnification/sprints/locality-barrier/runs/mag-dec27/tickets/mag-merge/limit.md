# A linear-size circuit with the same large-cut requirements

MERGE · Candidate obstruction for [the joint tests](cuts.md). This section constructs a **different positive set** $`Y_*\subsetneq Y`$. Its role is to test whether necessary conditions already imply high gate cost. Here $Y$ is exact decision MCSP at $`s=n^2`$. Use the parameters and the charged basis of [the common-family proof](common.md), with $`\Delta=s\log_2\ell`$ and $`L=s\ell`$.

**Claim.** There is a choice of $F$ in [equation (1)](common.md) for which all the following hold together.

* $`F\subseteq Y_*\subsetneq Y`$, $`L-O(\Delta)\le\log_2 |F|\le\log_2 |Y_*|\le L+O(s)`$.
* The indicator of $`Y_*`$ uses $`O(N)`$ ordinary gates. For every two disjoint coordinate subcubes of size at least $L$, it gives the same answers as $Y$ to **all** completion tests in (1) on $F$. In particular, exact positive messages on both merge trees require the same common index. Every off-diagonal splice required to reject by that test rejects.
* For $X$ uniform on this very $F$ and **every** set $S$ of positions,
```math
H(X_S)\ge t(|S|/N)^{1/q}-O(\Delta),\qquad
q=\lfloor n/(2b)\rfloor,\quad b=\lceil 10\ell^2\rceil .\qquad (8)
```
In this note $q$ counts independent address blocks. The comparison circuit uses no oracle. For $`|S|/N\ge 2^{-n/\ell^3}`$ the right side is at least $`L-O(\Delta)`$, using $`1-e^{-z}\le z`$. Hence the transcript, mutual information and separator bounds on balanced cuts in [equations (6)–(7)](cuts.md) hold for this comparison too, even for circuits that redesign its implementation.

[Adding sparse words and unique completions](singleton.md) preserves these conclusions and makes every extendible pattern recoverable from any proper subcube summary.

**Limit.** Some set $S$ of $`\lceil L\rceil`$ positions has at most one bit of entropy under **any** law on $`Y_*`$. Thus the full arbitrary-set profile (4) of $Y$ survives this comparison as a possible distinction. An argument relying just on the stated large-cut requirements would also exclude the linear-size circuit below.

## Arrange many compressed address systems

Use $q$ linear maps $`E_j`$ from $n$ bits to $b$ bits. Require their stacked matrix to have full row rank and each to be injective on every coordinate subcube of dimension $`d=\lceil\log_2 t\rceil`$. For use in [the stronger comparison](singleton.md), require also that all rows have even weight and that the stacked row span contain no word of weight two. Choose independent uniform even rows. The probability of any failure is at most
```math
(1+n^2)2^{qb-n+1}+q n^{d+1}2^{-b}=o(1).
```
Every nonempty sum of rows is uniform among even words. Test these sums against zero and every weight-two word. For injectivity, test nonzero vectors of weight at most $d$. Each gives an unbiased dot product with a random even row because it is neither zero nor the all-ones vector.

On the $`U=2^b`$ possible addresses, fix a partition into groups of size $t$ and one possible shorter group. Use one pair of polynomial maps $`A,V`$ in (2). Require full row rank for the selected $t$ points of every compressed coordinate subcube from every $`E_j`$, and also for each address group in the partition. The [failure bound (3)](common.md#getting-full-rank-on-a-prescribed-set) applies to each set of distinct addresses. There are at most
```math
q\binom nd 2^b+\lceil U/t\rceil=2^{O(\ell^2)}
```
sets, so a common choice exists. Let $C$ be the linear space of address tables obtained from all payloads, and put
```math
C_j=\{x\mapsto f(E_j x):f\in C\},\qquad Y_*=\bigcup_{j=1}^q C_j.
```
The inner gate budget in (2) applies to each member because only one map is used per witness. All these tables are constant on each coset of the **common** kernel of the stacked matrix. This kernel has size at least $`2^{n/2}`$. It contains a nonzero point, so an input coordinate distinguishing that point from zero is an accepted projection missing from $`Y_*`$. Choosing $S$ inside the kernel proves the one-bit limit.

## Keep equal numbers from every block

Repeat the equality graph construction on vertices $`(j,Z)`$, where $Z$ is a payload of length $D$. Include all **actual** completions from $Y$ in the conflict test. The edge bound becomes
```math
B=9^n q^2 |Y|\,2^{2(D-t)}.
```
The factor $`q^2`$ accounts for the two block choices. Each projection within a fixed block still has fibers of size at most $`2^{D-t}`$.

First remove payloads whose address words have weight outside $`[U/4,3U/4]`$. In a uniform payload every full group of $t$ positions has independent fair labels. Its expected absolute deviation from half the group size is at most $`\sqrt t/2`$ by variance. Using full groups and one possible last shorter group, the expected absolute deviation in the whole word is at most $`U/(2\sqrt t)+t`$. By Markov, eventually at most one quarter of each block is removed. This also controls the weight on the full table because each address occurs equally often.

Delete vertices of degree greater than $`R=\lceil8B/2^D\rceil`$. At most $`2^{D-2}`$ more vertices in total are deleted, so each block retains at least $`2^{D-1}`$. Cycle through the $q$ blocks, taking a remaining vertex and discarding its closed neighborhood. Each step removes at most $`R+1`$ more vertices in total. One can take exactly
```math
m=\left\lfloor\frac{2^{D-1}}{q(R+1)}\right\rfloor
\quad\text{per block},\qquad
\log_2 m\ge L-O(\Delta),
```
since $`\log_2(R+1)=O(\Delta)`$ and $`D=L-O(\Delta)`$. The selected vertices give distinct tables, as equal tables conflict. This proves (1) with a single family $F$ balanced across the address systems.

## A uniform law on this family

For a subset of addresses $W$, one of the partition groups intersects it in at least $`|W|/\lceil U/t\rceil`$ elements. Those rows are independent. Hence the map from a payload to the labels on $W$ has rank at least
```math
\frac{|W|}{\lceil U/t\rceil}\ge t\,|W|/U-t^2/U .
```
The term $`t^2/U`$ tends to zero. If the restriction map for block $j$ has rank $r$, each fiber contains at most $`2^{D-r}`$ payloads. The residual entropy given the restriction is at most $`D-r`$ bits. With $`\rho_j=|E_j(S)|/U`$, this gives
```math
H(X_S\mid j)\ge \log_2 m-D+t\rho_j-t^2/U\ge t\rho_j-O(\Delta).
```
Extend the stacked rows to a basis. In these coordinates $S$ is contained in the product of its $q$ projections and all settings of the remaining coordinates. Hence $`|S|/N\le\prod_j\rho_j`$. Average the last entropy bound over the uniform block and apply the arithmetic-geometric mean inequality. This proves (8) for the same law regardless of the tested cut.

## Once-per-gate verification of the comparison size

The basis change is a permutation of the **positions** of the given table. It is free outer wiring. In the new indexing write the input as $`T(y_1,\ldots,y_q,z)`$, each $`y_j`$ ranging over the $U$ addresses, and $z$ over the remaining bits. Take the common baseline $`c=T(0)`$ and the $q$ axis restrictions $`a_j(u)`$ obtained by varying only address $j$.

1. Mark $j$ active if any $`a_j(u)\ne c`$ and allow at most one active block. Check its axis word lies in $C$. If none is active, require the constant address word of value $c$ to lie in $C$. Inactive axes need no membership test. A fixed linear space in $U$ bits has at most $U$ parity checks of length at most $U$ by taking a basis of its orthogonal complement. With four gates per XOR, all axis work costs $`O(qU^2)=2^{O(\ell^2)}=o(N)`$, including the flags and their combination.
2. Compute the expected values
```math
c\ \oplus\ \bigoplus_{j=1}^q (a_j(y_j)\oplus c).
```
Use one running XOR per distinct nonempty prefix of the address tuple, shared by every continuation. There are $`\sum_{i=1}^q U^i\le 2U^q\le 2N`$ such prefixes. Reuse the final values over all $z$. Compare with the raw bits and AND the checks, at cost $`O(N)`$.

A member of $`C_j`$ passes, and these checks force the input to be the single active axis extended over the other coordinates or the admitted constant. This proves the asserted linear bound even with charged negations and constants. Repeating an independent computation on each axis and **every** table position would have introduced a spurious factor $q$.

Thus the common family and balanced-cut entropy alone allow linear size. The next [strengthening](singleton.md) also addresses singleton residuals and the positive sparse ball.
