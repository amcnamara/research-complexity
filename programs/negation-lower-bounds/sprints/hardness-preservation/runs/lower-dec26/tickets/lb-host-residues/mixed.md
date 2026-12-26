# Signed literals and local measurements in the same clause

**HOST · family · candidate.** Allow all signed literals for free in the **rank** account, charging their occurrences in the polynomial description. We can still rule out many overlapping measurements in the same CNFs. This differs from bounding the rank of all atoms together, since the singleton tests can already span the whole input. It also allows the measured values to change which literal clauses must pass.

Use the [same seed and promises](vectors.md#price-and-promises), including $`p\in[m/32,m/16]`$ and $`\lambda=\log_2 m,\ \nu=\log_2\lambda`$. Fix $`A\ge1`$. In an OR of signed CNFs with total description at most $`n^A`$, form the coefficient matrix in each term from **only the nonliteral atoms**. Use one row per field component of a test, on every coordinate with zero coefficients outside its support. There is no restriction on the number of different supports, which rows a clause uses, or choices of membership sets.

**Mixed clause bound.** For every sufficiently large length at every such $p$, a successful cover needs some term of nonliteral field rank greater than

```math
\frac{c\nu}{2048\lambda}
=\Theta\!\left(\frac{L\log_2\ell}{\sqrt\ell}\right).
\qquad (1)
```

In fact the proof excludes terms with at most $`2^{c\nu/2048}`$ possible simultaneous residue vectors each. The field rank criterion is sufficient for that range bound. Any constant number of regional supports per atom and a different partition for each term are allowed as in [the specified conversion](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). The proof works even with unrestricted supports.

## Two certificate bounds

Here are the statements used. We write $r$ for the reserve size **in this file**. Round each choice of $r$ down to an even number. List at most $`n^A`$ systems as in [the vector argument](vectors.md), with $`\delta=1/512`$. Each can retain all bits on its own $J$ of size at most $`\delta m`$. On any set of at most $r$ positions outside $J$, the number of possible additive vectors on its subsets must be at most $`2^{\delta r/64}`$. Also give a family of signed **literal** CNFs with at most $`n^A`$ distinct clauses across the family. In each row of the table, there is one required winner such that for **every** listed system and **every** choice of up to $u$ CNFs, some required loser agrees on the entire observation of that system and on all the chosen CNF answers.

| Regime | Reserve size | Number of available CNFs | Answers used together |
|---|---|---|---|
| Many choices | $`k\sqrt{\ell}`$ | at most $`2^{c\nu/1024}`$ | $`u=1`$ |
| More measurements | $`\xi m/L`$ | at most $`n^A`$ | $`u=\lfloor c/(128t)\rfloor`$ with $`t=\lceil2(A+2)L\rceil`$ |

Here $`\xi\gt0`$ is sufficiently small depending only on $A$ and the fixed constants. The list choices can depend arbitrarily on the input. A certificate requires only that agreement on the given observations suffice for acceptance on promised inputs. The second row for example permits $`\Omega_A(\sqrt\ell)`$ separately selected answers, together with order $`m/(L\log m)`$ independent modular rows at a sufficiently small constant. These observations may be processed by any function, and even false CNF answers can be used.

**Derivation of (1).** For each term fix a possible entire residue vector. Remove every clause having a true residue atom and delete the remaining residue atoms from all other clauses. This gives one literal CNF, possibly constant. Its value equals the term on every input with the specified vector. The number of distinct remaining clauses across all vectors is at most the original clause count, since each clause can only be removed or keep its entire literal part. The number of CNFs is at most $`n^A2^{c\nu/2048}\le 2^{c\nu/1024}`$ eventually. Each term supplies one system with $`J=\varnothing`$. The same vector bound fits $`2^{\delta r/64}`$ since $`c\nu=o(k)`$. The winning term would be certified by its vector and the corresponding CNF answer. The first row rules this out. We have made no commitment to one satisfying atom per clause.

## Keep a common live set and a flexible exterior weight

Let $P$ be uniform of size $`p+r/2`$ and $S$ an independent unconditioned polynomial image. Choose $R$ a uniform $r$-subset of $P$ with a random ordering. Write $`B=P\setminus R`$. Equivalently $R$ is uniform and $B$ uniform of size $`p-r/2`$ in its complement. Put $`\Lambda=S\cup R`$ and leave every position in it live. Use $`B\setminus\Lambda`$ as the exterior ones. For each integer $`0\le j\le k`$ draw a uniform $`Z_j\subseteq R`$ of size $`r/2-j`$ independently given $R$, independently of $`P,S`$ and the order.

We first ensure short trees for every CNF. The live set obeys the [inclusion bound](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live) with $`q=(k+r)/m`$ for sets of size at most $c$. Given $`S,R`$ and $`f=|B\setminus\Lambda|`$, the exterior ones are uniform of size $f$ outside $`\Lambda`$. The actual distribution of $f$ can depend on the live set. For each possible $`f\in[p-r/2-k,p-r/2]`$ use a fresh experiment with the **unconditional** live law and that fixed exterior weight. Failure jointly with that particular weight in the actual experiment is bounded by failure in the fresh one, by dropping the conditional probability of the weight. Pay a factor at most $`k+1`$.

Apply [biased switching, (2)–(4)](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#finite-estimate) in each such experiment. The bias $`\rho=f/(m-d)`$ for a possible live size $d$ lies in $`[1/64,1/8]`$ eventually. Use

```math
 s=\lceil L\rceil,\qquad
 a=\lceil 32(A+2)L/\rho\rceil,\qquad
 b=\lceil 32(A+2)L/(1-\rho)\rceil .
```

The two wide clause errors per clause are at most $`\exp(-16(A+2)L)`$ each. Also $`(a+b)q=O_A(1)`$ so the marked-set error per clause is at most $`(O_A(1)/s)^s`$. These bounds pay for $`n^A`$ distinct clauses and all polynomial factors in $m$. Clause order for the trees may differ because the marked sets can be fixed once for each distinct clause.

* In the first row use $`t=\lceil c/128\rceil`$. The query factor $Q$ is $`O_A(Lk\sqrt\ell/m)=O_A(1/\ell)`$. Thus $`\log_2(1/Q)\ge\nu-O_A(1)`$. The path error $`2Q^t`$ pays for $`2^{c\nu/1024}`$ trees and the polynomial factors.
* In the second row use the displayed $t$ in the table. The factor $Q$ is $`O_A(\xi)+o(1)`$, at most $`1/4`$ for sufficiently small fixed $`\xi`$. The path error $`2Q^t`$ pays for $`n^A`$ trees and the polynomial factors.

We have $`t+s-1\le c`$ eventually in both rows. With probability $`1-o(1)`$ every CNF therefore has a tree of depth below $t$ on this common restriction. No interior values have been fixed. The union of the positions queried on $u$ chosen paths contains at most $`g=\lceil c/128\rceil`$ positions in either row.

## Protect even adaptively queried reserve positions

First fix one system, one $j$ and a set of at most $g$ slots in the **random ordering** of $R$. Write $F$ for their positions and $`R'=R\setminus F`$. Then $`R'`$ is uniform at its size. Apply the [movement lemma](movement.md) to $`R'`$ with the columns zeroed on $J$ and an extra weight coordinate on its complement. For fair independent bits on $R$, their restriction to $`R'`$ is also fair. The log range is at most $`\delta r/64+\log_2(r+1)\le\delta |R'|/16`$ eventually. The probability of at least $`\delta m`$ blocked positions outside $`R'`$ is $`\exp(-\Omega(r))`$ or less.

For $`Z_j`$ the same bound holds with a changed constant. Condition the bits on $R$ to have exactly $`r/2-j`$ ones. The event costs probability at least

```math
\frac{1}{r+1}
 \prod_{i=0}^{j-1}\frac{r/2-i}{r/2+i+1}
 \ge \frac{1}{r+1}\exp(-O(k^2/r))=2^{-o(r)}
```

by the central mode and $`k=o(r)`$. This step does not refer to the polynomial.

The blocked set is a function of the specified slots, ordered reserve, system and $`Z_j`$. Its union with $J$, when of size at most $`2\delta m`$, meets $S$ in fewer than $`k/32`$ positions except with probability at most $`2^{-(1/2-o(1))c\nu}`$, by [the centered moment estimate](vectors.md#an-exterior-image-point-outside-all-the-obstructions-for-a-given-system). Use deviation threshold $`k/64`$ there since $`2\delta=1/256`$, changing only the absolute constant in the moment bound. This uses independence of $S$ before any input-dependent choices.

The number of slot sets is at most

```math
(g+1)(\mathrm e r/g)^g
\le 2^{(5/256+o(1))c\nu}.
```

Indeed $`r/g=O(\ell^{5/2})`$ in both rows. Also $`r/(c\nu)\to\infty`$. Sum the two failure bounds over these slots, $`k+1`$ values of $j$ and the $`n^A`$ systems. The result is at most $`2^{-c\nu/3}`$ eventually. This allows $F$ later to consist of exactly the queried reserve positions, even though the paths may depend on the word, the polynomial and the answers. Treating an adaptively chosen $`R'`$ itself as uniform would be unjustified.

## Assemble a winner before choosing the measurements to preserve

With probability $`1-o(1)`$, $S$ is valid and every witness has more than $`k/16`$ positions outside $P$, as in [the pool calculation](vectors.md) since $`|P|\le m/8`$ eventually. On that event take $`K\subseteq S\setminus P`$ minimal with $`h(P\cup K)=1`$ and a witness $`W\subseteq P\cup K`$, using only $`P,S`$. Then $`|K|\gt k/16`$ and $`K\subseteq W`$. Given these choices,

```math
\mathbb E[|W\cap R|\mid P,S]\le kr/|P|=O_A(\ell^{3/2})
```

so with probability $`1-o(1)`$ this intersection has size at most $`\ell^3`$. For $`j=|K|`$ the probability $`Z_j`$ contains this entire intersection is at least $`3^{-\ell^3}`$ for large lengths, by sampling without replacement and $`k=o(r)`$.

These witness and reserve conditions therefore hold with probability at least $`3^{-\ell^3}/2`$ eventually. This exceeds the total failure probability above. In particular the switching failure, including polynomial factors, is $`2^{-\Omega_A(L)}`$ or less in both rows by the displayed estimates. No independence between successful switching and the winner is used.

Fix a draw satisfying all these conditions. Set $`X=B\cup K\cup Z_j`$ with $`j=|K|`$. This is a $p$-set containing $W$, with every position in $K$ pivotal. For any chosen system and at most $u$ CNFs, follow their trees at $X$. Among positions of $R$ retain the queried ones as $F$. For that slot set and that $j$, write $D$ for the blocked set. The number of positions of $K$ outside $J$, the blocked set and **all** queried positions is at least

```math
 |K| - |S\cap (J\cup D)| - g
 \gt k/32-g\gt0 .
```

Drop one such position and restore the additive observation and weight by changing only $`R'`$, leaving $J$ unchanged. All the selected trees retain the same paths because every changed bit is live and unqueried. The loser is a subset of $`P\cup K`$ omitting a member of $K$, hence false. It misses at most $`1+\ell^3`$ positions of $W$, within the prescribed promise. This proves both rows.
