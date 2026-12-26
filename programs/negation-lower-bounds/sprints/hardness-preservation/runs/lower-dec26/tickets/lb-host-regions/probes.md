# Recovering local pivots with help from outside the region

**HOST · family · mixed clauses.** At [the same weights and two promises](reserve.md#target-and-model), even arbitrarily many clauses mixing **arbitrary regional predicates** cannot give a polynomial cover if each region interacts with $`o(\log m)`$ other regions in its term. This includes a graph of bounded degree with a different graph and different partition per term, with no rank bound and no restriction on expansion at bounded degree. We prove a necessary condition on actual true alternatives as well.

Let $`L,\ell,m,k,c,\lambda=\log_2 m,b,a`$ be as [before](reserve.md#target-and-model). Define

```math
 u=\lfloor c/\lambda\rfloor,\qquad e=\lfloor mc/(1024k)\rfloor,\qquad
 j_*=\lfloor c/2\rfloor,\qquad \rho=k/m.
```

The number of positions available to inspect outside is $`e=\Theta(m/\log m)`$. We treat the entire input on that many positions as free even when selected adaptively. The proof uses a **smaller** reserve than the [rectangle argument](reserve.md). This allows the winner to have an additional property. Apart from known background and padding, it consists exactly of the pivots, a subset of the random polynomial image.

## A prediction bound for every small menu

Choose disjoint $`B,C`$ uniformly with $`|B|=p-k`$, $`|C|=k`$, ordering $C$ uniformly. On the remaining positions include each independently in $R$ with probability $`m^{-1/8}`$. Draw the polynomial image $S$ independently of all this with **no** conditioning. For the moment let $K$ be any subset of $`S\setminus(B\cup C\cup R)`$.

A prediction rule has a fixed set of positions $U$ and a parameter $`u\le t\lt 2u`$. Give it $`B,C`$ with the order, the value $`|K|`$, and the entire enlarged set

```math
 A=R\cup T,\qquad T=K\cap U,\qquad |T|=t .
```

The split of $A$ is hidden. Allow a deterministic tree querying membership in $K$ for at most $e$ distinct positions **outside** $U$, chosen adaptively. It then outputs one guess for $T$. All computation is free. A fixed menu of at most $`2^{c/16}`$ rules can use arbitrary prechosen advice, including a separate rule per possible advice value within the menu size. With probability $`1-2^{-\Omega(c)}`$ **no** rule guesses correctly **for any** such $K$. We may additionally require that each of a prechosen list of $`2^{c/16}`$ sets of size at most $`m/2048`$ meets $S$ in fewer than $`k/64`$ positions.

### Proof by counting paths

For the last assertion apply [the inclusion estimate](reserve.md#draw-a-pool-independently-of-the-polynomial) to $c$-subsets. A set $J$ of the indicated size has

```math
 \Pr[|J\cap S|\ge k/64]
 \le \frac{\binom{|J|}{c}\rho^c}{\binom{\lceil k/64\rceil}{c}}
 \le (128/2048)^c.
```

For the last inequality use $`k/64-c\ge k/128`$ eventually. Fix a rule, $`B,C`$ and a numerical guess at $`|K|`$. We sum over this last guess, without conditioning on it. For each possible $A$ the tree is fixed. Write $`\mu`$ for the law of $R$ given $`B,C`$. For $`T\subseteq A`$ of size $t$,

```math
 \mu(A\setminus T)\le m^{t/8}\mu(A).
```

A path with $j$ positive replies up to its leaf is one of at most $`\binom ej`$ such records. A prefix ending at the $`j_*`$-th positive reply is one of at most $`\binom e{j_*}`$ such records. In each case the positive steps determine the record by simulation with zeros elsewhere until the stop. We may skip repeated queries and take all paths to have distinct query positions.

* **Below the threshold.** The terminal record specifies the guessed $T$, hence the old reserve $`A\setminus T`$. Invalid guesses are ignored. The $j$ named positive positions and $T$ are disjoint and must all belong to $S$. Since $`j+t\le c`$ eventually, each fixed prescription costs at most $`\rho^{j+t}`$ in probability. Sum over the records and $A$ to bound the probability of success of this kind by
```math
 (m^{1/8}\rho)^t \sum_{j\lt j_*}\binom ej\rho^j
 \le (m^{1/8}\rho)^t\exp(e\rho)
 \le 2^{-c/3}.
 \qquad (1)
```
Indeed $`\log_2(m^{1/8}\rho)=-3\lambda/8+O(1)`$, $`u\lambda=(1-o(1))c`$ and $`e\rho\le c/1024`$.

* **At or above the threshold.** Stop at the $`j_*`$-th positive reply. The output is still unknown. Pay for **every** choice of $T$ within $A$, bounding their number by $`\binom mt`$. Again $`j_*+t\le c`$. Summing gives at most
```math
 \binom mt (m^{1/8}\rho)^t\binom e{j_*}\rho^{j_*}
 \le \left(\frac{\mathrm e k m^{1/8}}t\right)^t
     \left(\frac{\mathrm e c}{1024j_*}\right)^{j_*}
 \le 2^{-3c}.
 \qquad (2)
```
Here $`\mathrm e`$ denotes Euler's number. The first factor is at most $`2^{(1/4+o(1))c}`$ since $`t\lt 2c/\lambda`$ and $`k/t=O(\lambda^2)`$, while $`\mathrm e c/(1024j_*)\lt 1/128`$ eventually.

In both sums the remaining factor is $`\sum_A\mu(A)=1`$. The cost for the at most $`k+1`$ guesses of $`|K|`$ and the whole menu fits. This argument allows the queries to depend on $A$, which itself depends on the hidden positions. No conditional independence of the replies is used.

### Arrange the winner without exposing additional unknown positions

Write $`P=B\cup C\cup R`$. With probability $`1-o(1)`$, $`|R|\le 2m^{7/8}`$, $S$ is valid and every witness misses more than $`k/16`$ positions from $P$. Use the mean and variance and the [uniform pool bound](reserve.md#draw-a-pool-independently-of-the-polynomial) since $P$ is uniform given its size and $`p+2m^{7/8}\le m/8`$ eventually. On that event choose $K$ minimal and $W$ a witness in $`P\cup K`$ as there, using only $`P,S`$. Thus $`K=W\setminus P`$ and $`|K|\gt k/16`$.

Given $`P,S`$ the uniform $`(p-k)`$-subset $B$ of $P$ contains $`W\cap P`$ with probability at least

```math
 \prod_{i=0}^{k-1}\frac{p-k-i}{|P|-i}
 \ge \exp(-O(km^{-1/8}))=2^{-o(c)}.
```

This dominates the entire failure probability already bounded. Choose a draw with all properties. Let $`C'`$ be the first $`k-|K|`$ elements of $C$ and put

```math
 X=B\cup C'\cup K .
```

It contains $W$, has weight $p$ and all of $K$ is pivotal by minimality. For any $`T=K\cap U`$ in the prediction range and any $t$-set $`Z\subseteq A\cap U`$ other than $T$, replacing $T$ by $Z$ preserves weight and loses at least one pivot. The result lies in $`P\cup K`$ and is false. It loses at most $`t\lt 2u\le a`$ positions of $W$, so the original negative promise applies.

## A necessary condition on the true alternatives

Take a purported polynomial cover. For every term list all unions of its regions of size at most $`m/2048`$ for the small-set assertion above. For any union $U$ of its regions, call a clause touching if it has any atom on a region in $U$. Assign constants to one region as well. For every disjoint union $E$ of other regions of total size at most $e$ list the following rule for this term, $`U,E,t`$. The two lists fit their budgets since $`L=o(c)`$ and $`G=O(\ell^5)`$.

1. Inspect $K$ on $E$, using at most $e$ queries. This determines $X$ on $E$ because the rule knows $`B,C,|K|`$.
2. On each touching clause, keep just its atoms on $U$ and $E$. Select the first $t$-set $`Z\subseteq A\cap U`$ making all these shortened clauses true with $`(B\cup C')\cap U`$ and $Z$ as the inside ones. If there is none, output a failure symbol.

Take the common $`X,K`$ from the prediction bound. Fix **any** accepting term and any $U$ with $`u\le |K\cap U|\lt2u`$. For **every** allowed $E$, some touching clause has **no true atom on either** $U$ **or** $E$ at $X$. Indeed, if every shortened clause passed, $T$ itself would be an option in step 2. Any option preserves acceptance because untouched clauses keep all their inputs. The promise forces the only option to be $T$, yielding a correct prediction.

Equivalently, among touching clauses with no true atom on $U$, each needs an outside region supplying a true atom. Every set of such regions serving all these clauses has total size greater than $e$. The choice of regions and of true alternatives per clause may depend on the input. This statement permits different choices at every cut.

## Consequences for the region graph

Join two distinct regions when some one clause mentions both. A common region per clause gives no edges. More generally, for **any** assignment of one true atom per clause at $X$, keep just the edges from the supplying region to the other regions of that clause. Treat these edges as undirected. Even this smaller graph has the following property. For each $U$ in the prediction range, the union of its outside neighbors has more than $e$ positions, since those neighbors supply all the required alternatives.

Fix $`F\ge1`$ with $`Gb\le Fm`$, possible since $`G=O(\ell^5)`$ and $`b=O(m/\ell^5)`$. In fact for all sufficiently large lengths the regions of degree at least $`\lambda/(2^{20}F)`$ in this graph have total size **greater than** $`m/4096`$. To see this, suppose they have total size at most $`m/4096`$. Discard them and also all regions with at least $u$ pivots each. The latter have total size at most

```math
 (k/u)b=O(\lambda^2 b)=o(m).
```

Together the discarded regions have at most $`m/2048`$ positions eventually and hence fewer than $`k/64`$ pivots. Group the rest in any order until at least $u$ pivots are present and restart, omitting the last incomplete group. Each full group has fewer than $2u$ pivots. There are at least $`k/(64u)`$ such disjoint groups eventually since more than $`3k/64`$ pivots were left.

Sum the outside-neighbor sizes over the full groups. Bound each from above by adding the size at the other end of every edge out of a group vertex. Each such contribution costs at most $b$ and we have fewer than $`\lambda/(2^{20}F)`$ incident edges per retained vertex. Hence

```math
 \frac{k}{64u}e\lt \frac{Gb\lambda}{2^{20}F}
 \le \frac{m\lambda}{2^{20}},
```

impossible since $`e\ge mc/(2048k)`$ and $`u\le c/\lambda`$. In particular a vanishing maximum degree relative to $`\lambda`$ cannot suffice. There is also a weighted version independent of $F$. Let $`N(H)`$ be the union of the neighbors of region $H$. The regions with $`|N(H)|\ge |H|\lambda/2^{20}`$ have total size greater than $`m/4096`$. Otherwise discard them and the regions with at least $u$ pivots. Sum $`|N(H)|`$ over the retained ones to get the same impossible upper bound.

This obstruction permits any clause count, high joint rank and arbitrarily large supports within the regions. Signed literals supply ordinary atoms at their regions in both graphs. The proof does not exclude a dense pattern of interactions even if every clause mentions only two regions. Moreover, adding redundant clauses can enlarge the graph. The argument applies afresh to any equivalent simplified cover meeting the same promises.

## Checks

[Probe.lean](Probe.lean) enumerates final and stopped records recursively on an adaptive tree, bounds their lengths by Pascal recursion and proves actual records are included. The three declarations used only `propext` and `Quot.sound` at trust zero. The interpolation use, averaging, graph consequence and asymptotics remain hand proofs.

Run `python3 -B probes.py` here. [The script](probes.py) uses three small adaptive trees depending on the enlargement, uniform hidden sets on six to eight positions, and exhaustive choices of exterior subsets. It checks the two bounds before asymptotics by exact integer arithmetic. The 1,728 stopped prefixes include all choices of enlargement. There were 1,726 cases with both a short and a long successful transcript for different exterior subsets at the same hidden set, reserve and addition. The sums count choices of addition and may therefore exceed total probability mass. No independent review or priority claim.
