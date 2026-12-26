# Sharp mixed branch costs for almost complete choices

Use $m$ pairs of independent bits, $`n=2m`$, fixed integer $`e\ge2`$, full-cube correctness and [common branch access](mixed.md#branch-sites). Let $C$ indicate a collision. Call an empty pair a hole. Consider **any** positive guard $G$ such that

* a collision is high, and
* on words without collisions, high implies at most $`e-1`$ holes.

Equivalently $`C\le G`$ with disagreement height at most $e$. A high collision-free word can be extended all the way to a complete orientation through high collision-free words. Conversely every extra high word has weight at least $`m-e+1`$ and at most $m$.

The worst minimum site counts over this class, also attained up to constants by [the single guard (9)](family.md), are

| Requirement | Sites |
|---|---|
| Exact | $`\Theta_e(m^e/(\log m)^{e-1})`$ |
| Fixed pointwise error $`0\lt\epsilon\lt1/2`$ | $`\Theta_{e,\epsilon}((m/\log m)^e)`$ |

In each case the upper bound uses fixed positive queries and total binary gates at most a constant times $`s+1`$ times the site bound, with $s$ counting the whole source. The distribution has the site and gate caps on every draw. Randomness is external. The lower bounds allow adaptive positive queries with free gates. They compare different targets, so they give no obstruction to a better target-specific gate bound. The logarithmic improvements over [the direct repair](family.md#price-over-all-increasing-representatives) also show how exact and randomized common access can have different orders even with a polynomial guard certificate.

## Many holes

Choose $`k=\lfloor(\log_2 m)/8\rfloor`$, for large $m$. A list $`\mathcal D`$ consists of sets $J$ of $e$ distinct groups. Let $`x^{-J}`$ clear all their ports. The circuit will be

```math
A(x)\lor\left(B(x)\land
 \bigwedge_i A(x\cup\mathrm{pair}_i)
 \land\left(\bigvee_{J\in\mathcal D} B(x^{-J})\ \lor\ N(x)\right)\right). \qquad (17)
```

A true high word passes $A$. A true low word passes $B$ and all pair tests by total monotonicity. A false low word fails both branches. A false collision fails some pair test and $A$. At any remaining false high word there is no collision, so **every** $`x^{-J}`$ is low and remains false. On a true low word an erasure naming only holes leaves the input intact. Thus it suffices to hit the hole sets of size greater than $k$, with $N$ to take care of smaller sets.

For the exact construction partition the groups into $`r=\lfloor k/(e-1)\rfloor`$ nearly equal parts. Use all $e$-sets in one part, over all parts. More than $k$ holes imply at least $e$ in some part. The list size is at most $`r\binom{\lceil m/r\rceil}e=O_e(m^e/k^{e-1})`$.

For bounded error take independent uniform $e$-sets. A fixed input with more than $k$ holes has hit probability at least $`(k/(2m))^e`$ per draw for large $m$. A list of length $`\lceil(2m/k)^e\ln(1/\epsilon)\rceil`$ fails there with probability at most $`\epsilon`$. Every negative remains rejected. The rest of the circuit will be deterministic.

## Few holes without identifying an absent bit

Take a family of colorings of the $m$ groups by $k$ colors such that every set of at most $k$ groups receives distinct colors under some coloring. This is the [color-coding argument of Alon, Yuster and Zwick](https://math.haifa.ac.il/raphy/papers/color.pdf). For a fixed $k$-set the probability is $`k!/k^k\ge\exp(-k)`$. A union bound over at most $`m^k`$ sets gives a fixed list of size $`O(\exp(k)k\log m)`$. Smaller sets extend to size $k$. No randomness for these maps is needed in the final circuit.

For a coloring $f$ let $`O_f`$ require that every color class have at most one hole. This is a positive occupancy test. For every set $S$ of at most $`e-1`$ **group indices** and every vector $`\sigma`$ of $k$ parity bits, construct an extensive positive word map $`U=U_{f,S,\sigma}(x)`$ as follows.

* Keep all original ports. For each group $`i\notin S`$, add port $b$ if every other group of color $`f(i)`$ admits a present port choice with joint parity $`\sigma_{f(i)}\oplus b`$. Here zero and one are the two port names and the bits of $`\sigma`$ are hardwired. Equivalently run the two parity recursions on that class with $i$ omitted. Empty parity is even.
* Form a second positive word $Z$ by exchanging the two ports of $U$ in every group outside $S$ and using two ones in every group of $S$.

Use the dual guard and put

```math
N(x)=\bigvee_f\left(O_f(x)\land
 \bigwedge_{S,\sigma}\big(A(U_{f,S,\sigma}(x))\lor G^*(Z_{f,S,\sigma}(x))\big)\right). \qquad (18)
```

If $x$ is low and true with at most $k$ holes, choose $f$ separating the holes. Then $`O_f`$ passes. In every test all groups of $U$ outside $S$ are occupied. A hole there was alone in its color class, so one of its two ports completes the required parity. If $U$ is high it is true by monotonicity and passes $A$. Otherwise it has no collision, so $Z$ is exactly the complement of $`U^{-S}`$. That subword is low and the dual passes. This proves completeness.

If $y$ is a false high word with no collision, take $S$ to be its actual holes. For **each** coloring, choose the parity in every completely occupied class to match the present ports. In a class containing a hole the parity can be arbitrary. No group in $S$ is edited. A group outside $S$ whose class has a hole sees that hole among the other groups, so neither parity is available. In a complete class it can only add its own present port. Hence $`U=y`$ and $Z$ is the complement of $y$. Both parts of that test fail. This proves soundness of (18), including where the actual guard tests an arbitrary positive predicate on the orientations.

There are at most

```math
O_e\left(\exp(k)k\log m\cdot 2^k m^{e-1}\right)
=o\big((m/\log m)^e\big)
```

tests because $`\log_2(2\exp(1))/8\lt1`$. For each coloring use prefix and suffix even/odd pairs in each class. Combining the prefix before a group with the suffix after it by the two parity rules computes both omission parities in constant gates per group. This costs $`O(m)`$ per coloring including $`O_f`$ by the one-hole prefix table. A test costs $`O(m+s+1)`$ gates for the words, $A$, the dual of $G$ and binary combinations. There is one branch site at $U$. Each erasure and pair addition also uses one copy with fixed wires. The identity uses both answers. For large $m$ the guard depends on all $`2m`$ inputs by the collision tests at singletons, so $`s\ge 2m-1`$ by fan-in two. Thus the gate claim includes the entire construction. Even if the guard is supplied separately one can use the explicit $`O(m+s+1)`$ factor with $s$ including its size.

## Both lower bounds on the same example

Use (9) and [the two experiments of (13)](mixed.md#branch-sites). Choose $Y$ uniformly among full orientations containing $L$. Omit a uniform $d$-set $J$ of the $`M=m-1`$ other groups to get $X$. Now choose

```math
d=16\lceil e\log_2 m\rceil.
```

For large $m$ we have $`e\le d\lt M`$ and $X$ is low. Fix the seed and a site. Even in an adaptive construction the lower query depends only on $X$ and the upper query only on $Y$, since the two targets are chosen that way. The following are necessary events for a **first** drop.

* At an $A$ drop the lower word is high, contained in $Y$ and contains $X$. It fixes at least $`d-e+1`$ of the missing orientations. Given $X$ these are unbiased independent bits. The probability is at most $`2^{e-1-d}`$.
* At a $B$ drop the upper word is low, contains $L$ and lies between $X$ and $Y$. It must omit at least $e$ nonfirst groups of $Y$. Given $Y$, choose one such $e$-set from the query if possible. A drop requires it to be contained in $J$, of probability at most $`(d/M)^e`$.

Since both answers must be correct with probability at least $`1-2\epsilon`$, a union bound gives

```math
1-2\epsilon\le Q\big(2^{e-1-d}+(d/M)^e\big).
```

This gives the randomized lower bound.

### The extra logarithm for exact simulation

Suppose an exact construction has $`Q\le c_e M^e/d^{e-1}`$, where $`c_e=(16/17)^e/32`$. For each fixed $Y$ form the hypergraph on the $M$ other groups with at most one $e$-edge from each possible upper drop as above. It has at most $Q$ edges. Take a uniform $`r=17d/16`$ subset. Its expected number of contained edges is at most $`Q(r/M)^e\le d/32`$. With probability at least one half it contains at most $`d/16`$ edges. Delete one vertex per such edge to find an independent $d$-subset inside it.

Consequently a random $d$-subset is independent with probability at least

```math
\frac{1}{2\binom r d}\ge 2^{-1-d/2}.
```

Indeed sample it uniformly inside the random $r$-subset, which gives the correct marginal. The inequality uses $`\binom r {d/16}\le(17\exp(1))^{d/16}`$. For each independent $J$ no first $B$ drop can occur. Averaging over $Y$ still gives at least this fraction of pairs. But the entire probability of a first $A$ drop is bounded by $`Q2^{e-1-d}\lt 2^{-1-d/2}`$ for large $m$ by the choice of $d$. Some pair therefore has no first drop, impossible. This proves the exact bound. A distribution with zero error also admits a deterministic seed on this finite set of tests.
