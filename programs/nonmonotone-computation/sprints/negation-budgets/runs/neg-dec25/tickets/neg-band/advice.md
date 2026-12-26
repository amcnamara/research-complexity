# How much target-specific wiring is necessary?

Consider the [signed-call interface](barrier.md), now with an unrestricted choice of template based on the target description. Charge $h$ bits if there is a common menu of at most $2^h$ templates. The choice is made once for the entire input band. In each template all calls still see the supplied target. Counting bits of choice allows exponentially many different wirings and even unbounded computation to choose one.

**Claim.** There are explicit collections of total monotone functions with one hidden set at each of $K$ addresses for which exact deterministic simulation with polynomially many calls needs

```math
h\ge (1-o(1))K d\log_2 n. \qquad (3)
```

Here $n$ is even, $`1\le K\le n^{O(1)}`$, $`d\to\infty`$, $`\log d=o(\log n)`$, and the $D=d+1$ layers start at half the total length. This covers the triple iterated logarithm. The leading term is sharp with free monotone computation between calls. For $`d=O(\log n)`$ the [bucket construction](buckets.md) matches the order with polynomially many binary gates as well. Neither bound limits an unrestricted target-specific circuit.

## Family

Let $`a=n/2`$, $`b=a+d`$, $`s=\lceil\log_2 K\rceil`$, $`N=n+2s`$. Use a one-out-of-two encoding per address bit, fixing $K$ distinct address words of weight $s$. Below selector weight $s$ output zero, above it one. At weight $s$ output zero on unused addresses and at address $i$ use the data function

```math
f_{X_i}(Z)=[|Z|\ge b+1]\lor [X_i\subseteq Z],
\qquad X_i\in\binom{[n]}a.
```

The $K$ sets can be chosen independently. This is monotone even off the address promise. One threshold for the data, an AND for each address and its hidden set, and selector thresholds give size $`O(n^2+K(n+s))`$ with binary gates. One can also truncate below and above the total band by thresholds. Use the signed guards from the [first proof](barrier.md) on the entire description. The variability at address $i$ relative to the baseline $`H(Z)=[|Z|\ge b+1]`$ is confined to exact queries with $`X_i\subseteq Z`$ and $`|Z|\le b`$. All descriptions can have the same size.

## One address

Fix a template with $`q\le n^C`$ calls for constant $C$, and fix the targets at every other address arbitrarily, allowing baselines. Write $X$ for the hidden set at this address. Call $X$ good if the template succeeds on the following local tests at this address.

* It accepts $X$.
* It rejects every $b$-set $Y$ with $`1\le |X\setminus Y|\le 2d`$.

There are at most $`L=n^{O(d)}`$ tests per hidden set. For a uniformly random $X$ we show

```math
\Pr[X\text{ good}]\le n^{-d+o(d)}. \qquad (4)
```

Use distance $`|X\setminus X'|`$ between $a$-sets and write $`B_j=\sum_{\ell=0}^j\binom a\ell\binom{n-a}\ell`$ for the ball size. Put $`M=\binom b a`$. A good $X$ is sparse if its ball of radius $2d$ contains at most $`(q+1)M`$ good sets. The fraction of all $a$-sets that are sparse and good is at most $`(q+1)M/B_d`$. Indeed each point lies in at most $`(q+1)M`$ balls of radius $d$ centered on sparse good sets, since any two such centers have distance at most $2d$.

Fix a remaining good $X$ and any $`Y\supseteq X`$ of size $b$. The run on $Y$ with **baseline** at this address must reject. Otherwise its $q$ queries can distinguish at most $qM$ alternative sets by a first answer change, since each exact query of size at most $b$ contains at most $M$ choices. At most $M$ more alternatives lie inside $Y$. Some good $X'$ within distance $2d$ of $X$ therefore changes no answer and is not contained in $Y$. It must reject $Y$ by its local tests, a contradiction. The baseline run need not itself satisfy any correctness promise.

Compare this rejection with acceptance on $X$ under its own target. As in the first proof, a first drop requires both runs to use the same exact query at this address with data word $`X\subseteq Z`$ and $`|Z|\le b`$. Although $Z$ can extend outside $Y$, its intersection with $Y$ lets us count the incidences.

Take a fixed integer $`t\gt C+1`$, eventually at most $d$. Conditional on $X$, choose a uniform $b$-superset $Y$. Each lower-run site has at most $d$ elements in $`Z\setminus X`$ for a possible witness. The fraction of neighbors with any witness satisfying $`|Y\cap Z|\ge a+t`$ is at most

```math
\eta=q\binom d t\left(\frac d{n-a}\right)^t=o(1).
```

This follows by choosing $t$ of these elements and testing inclusion in the random extension. For smaller intersections, fix $Y$ instead. Each baseline site then covers at most $`\binom{a+t-1}a`$ possible $X$, all inside $`Y\cap Z`$. Uniform incidences have uniform marginals, so the fraction of remaining good sets among all $a$-sets is at most $`q\binom{a+t-1}a/((1-\eta)M)`$. Together the bounds give (4), since $`M=n^{d+o(d)}`$, $`B_d\ge n^{2d-o(d)}`$, and $t,C$ are fixed.

## Why access to other addresses does not invalidate the product

Choose all $`X_i`$ uniformly and independently. For a fixed template run the local tests at all addresses. Draw an arrow from $i$ to $`j\ne i`$ if any test at $i$ makes a call whose result differs from replacing address $j$ by its baseline **at those same rails**. A query hits at most one such address. For any fixed rails and a fresh uniform hidden set there, the probability of a hit is at most

```math
\delta=\frac{M}{\binom n a}=2^{-n+o(n)}.
```

Let $`r=\lceil K/\sqrt n\rceil`$. If fewer than $r$ distinct destinations occur, guess their set $R$ and expose its hidden sets. At each $`i\notin R`$ replace all addresses outside $`R\cup\{i\}`$ by baselines. No first answer change can occur in its tests. These modified tests depend only on $`X_i`$ once the values in $R$ are fixed. We bound the event by success of those independent tests, without conditioning on the arrows. By (4), summing over at most $2^K$ guesses costs at most

```math
2^K\left(n^{-d+o(d)}\right)^{K-r+1}.
```

Otherwise choose one incoming arrow per destination. A random cut places at least $r/4$ of them from the left to the right in expectation. Guess a cut realizing at least $`u=\lceil r/4\rceil`$ distinct such destinations, and expose the left sets. Run just the left tests in a fixed order, padding to at most $`P=KL\max(1,q)`$ query positions. Their inputs are now known.

Guess the positions of the first hits on the first $u$ distinct right destinations. Simulate using baselines at all unexposed addresses until a guessed position. At that position require a query to a fresh right address, reveal its set, require a hit and retain the set for later calls. **Do not test missed queries for actual misses** in this simulation. Thus each new address is still independent and uniform given the history, and each required hit has conditional probability at most $`\delta`$. Correct guesses reproduce the real run up to the last discovery, by induction. The union bound is at most

```math
2^K(P\delta)^u\le 2^{-\Omega(K\sqrt n)},
```

since $`\log P=o(n)`$. This argument allows different probes at every test and arbitrary dependence on earlier calls. Treating the original tests as independent would be unjustified.

Combining the cases, a fixed template succeeds everywhere on at most a $`2^{-(1-o(1))K d\log_2 n}`$ fraction of targets. Taking a union over the menu proves (3). The proof charges target-specific information once, even if the wiring uses it at every address.

## Sharp leading term with free monotone maps

Fix a prime $`n\lt p\le 2n`$ by Bertrand's postulate. At each address supply the first $d$ power sums of the elements of its hidden set modulo $p$. This takes $`Kd\lceil\log_2 p\rceil`$ bits. Two $a$-sets with these sums inside a common $b$-set coincide. Cancel the common part. Each remainder has the same size at most $d$, and Newton's identities determine all elementary symmetric coefficients since $`p\gt d`$. The monic polynomials with these roots coincide.

For each advice string at an address, OR the containment tests of all consistent $a$-sets separately for each signed literal they realize. At data weights through $b$ this gives either one exact candidate or all-zero rails. Require completeness, add the fixed exact address and call once. A true answer on a candidate implies a true answer on the input by monotonicity. Conversely a contained hidden set is the unique candidate. Combine addresses by the same selector gates as above. This can use exponentially many ordinary gates. The [polynomial construction](buckets.md) replaces these enumerations.

This is a description-choice bound for a particular interface. The family itself has the small monotone circuits given above. Neither a lower bound on general circuit size nor a claim that these targets are individually hard follows.
