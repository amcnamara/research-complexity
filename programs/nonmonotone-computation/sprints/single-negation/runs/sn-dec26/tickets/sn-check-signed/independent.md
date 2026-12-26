# A direct check at two exposed bits

Use independent raw and helper bits when merging literal-conjunction columns. Each true word has signed sum within $`1/3`$ of one at its actual helper word. The common helper exposes at most two bits. Its input is the entire raw word. The two soundness conventions are treated below.

Write $`w_i=u_i\land v_i`$, $`t=\sum_i w_i`$ and $`Z=\bigwedge_j z_j`$. We need the bit $`[t\ge1]Z`$ for $`d=\lfloor(\log_2 N)^7\rfloor`$. For all sufficiently large $N$ there is at least one pair and $`2d\le N`$. Support $T$ counts nonzero columns and mass $M$ sums their absolute coefficients.

## Zero NOTs in the common helper

Here is a single estimate implying both lower bounds. With original merged coefficients $`c_i`$, put

```math
R=\sum_i\min\{1,|c_i|\},\qquad
q=\lfloor(d/2)^{1/3}\rfloor,\qquad D=\lfloor\sqrt q/4\rfloor .
```

I claim

```math
\min\{T,M\}\ \ge\ R\ \ge\ \frac{1}{12}(4/3)^{D+1}.
```

Only the accounting weights are capped. Keep every signed coefficient intact. For the individual witness rule, each term vanishes on every false input, regardless of the helper word. Under the cancellation rule the same is assumed only of the sum. The proof uses just this latter fact.

**Paired choices.** Set all padding bits to one. Take $`2q^3`$ of the pairs and group them into twos. Fix any others to $01$. In each group choose one pair uniformly to become $`(a,a)`$ for a fresh Boolean variable $a$. Independently set the other to a fair choice of $01$ or $10$. Use independent choices across groups. The residual decision is OR of $`q^3`$ variables. The two helper bits are increasing in these variables, even if the original circuit has arbitrarily many gates. Supplement a shorter word by zeros.

Measure width by the number of selected **pairs** touched by a raw column among those $`2q^3`$, before sampling. Ignore the helper test. A touched pair, if fixed, passes its literals with probability at most one half, for either sign. Thus a group touched once survives with probability at most $`3/4`$. A group touched twice survives with probability at most $`1/2\le(3/4)^2`$. A width $w$ column survives with probability at most $`(3/4)^w`$. This estimate allows further contradictions when a live pair is identified.

If the claimed lower bound on $R$ fails, the expected sum of capped weights of surviving columns wider than $D$ is at most $`(3/4)^{D+1}R\lt1/12`$. Fix a choice attaining less than $`1/12`$. Each such survivor then has absolute coefficient less than one, so their **actual** total mass is less than $`1/12`$. Discard them. At every input and every helper word the loss in evaluation is less than $`1/12`$. At any fixed word the remaining sum has degree at most $D$, even with negative literals and after further positive identifications.

**Asymmetric helpers.** Index the live variables by triples from $`[q]`$. View these as leaves of a tree with three levels of branching. Label each node by the two helper bits when exactly its descendant leaves are active. Descend to any child with a different label while possible. Each step decreases the sum of the two bits. Consequently some internal node has all children of its own label $y$. Every nonempty union of these children has label $y$, since the corresponding input lies between a child and the parent. This argument compares only ordered pairs of inputs.

Use one fresh bit for each of these $q$ children, identify its leaves with that bit, and set every other leaf to zero. This preserves OR. [Blocks.lean](Blocks.lean) proves existence of this projection for arbitrary increasing pairs of Boolean functions, including the preservation of nonemptiness. I found the same descent principle as the parent. The paired random choices above take place before **any** choice of subtree.

**The false input.** Freeze the word $y$ in the truncated sum. At zero the original decision is false. The original sum at this word is zero even if the actual helper there differs. At nonzero inputs the word is genuine and the original error is at most $`1/3`$. Thus the truncated polynomial $P$ satisfies

```math
|P(0)|\le 1/12,\qquad |1-P(x)|\le5/12\quad(x\ne0).
```

A bound on false words only at the actual helper would lose the first inequality. Under that weakening of collective soundness the single column $`A(y)=y_1`$ with empty raw part and helper equal to the decision works with both costs one. It fails the individual witness rule.

**Interpolation check.** Average $`1-P`$ on each layer of the smaller cube. After multilinearization a degree $a$ monomial averages to $`\binom{s}{a}/\binom{q}{a}`$ on layer $s$. Hence a univariate polynomial $Q$ of degree at most $D$ has $`Q(0)\ge11/12`$ and $`|Q(s)|\le5/12`$ at every integer from one to $q$.

Interpolate at one and $`16j^2`$ for $`1\le j\le D`$, all distinct and within the interval. At zero the absolute interpolation weight of one is at most

```math
\prod_{j=1}^D(1-1/(16j^2))^{-1}\le(1-2/16)^{-1}=8/7 .
```

Here $`\sum_{j\ge1}j^{-2}\le2`$ by integral comparison and the product of the factors before inversion is at least one minus the sum of their deficits. For the node $`16j^2`$, factoring the differences of squares gives absolute weight

```math
\frac{1}{16j^2-1}\prod_{\substack{1\le i\le D\\i\ne j}}\frac{i^2}{|i^2-j^2|}
=\frac{2(D!)^2}{(16j^2-1)(D-j)!(D+j)!}
\le\frac{2}{15j^2}.
```

The sum of absolute weights is at most $`8/7+4/15\lt3/2`$. Thus $`|Q(0)|\le(3/2)(5/12)\lt11/12`$, a contradiction. This proves the estimate for every list, with no bound on either resource assumed separately. Since $`D+1=\Omega((\log N)^{7/6})`$, both costs exceed each fixed power of $N$ eventually.

This calculation uses the classical square-node idea for OR. Compare [Špalek, Definition 3](https://arxiv.org/pdf/0803.4516#page=3). The interpolation weights above are for the stated approximation error after discarding wide terms.

## One NOT suffices for a deterministic list

Take $`b=\lceil d^{1/4}\rceil\ge2`$ and $`m=\lceil\sqrt b\rceil`$. Let $`B_j=[t\gt b^j]`$ for $`j=1,2,3`$. Expose

```math
(B_2,\ B_3\lor(B_1\land\neg B_2)).
```

The four words in binary order code counts up to $b$, then through $`b^2`$, then through $`b^3`$, then above. Compute all pair bits once and all prefix count thresholds by the recurrence for at least $j$ successes among $i$ trials. OR the previous threshold with the current bit AND the previous threshold at $`j-1`$. Supply constants at impossible and zero thresholds. This uses at most $`d+d(d+1)+3`$ gates including one shared NOT and two final binary gates.

For code $`i=0,1,2,3`$ set $`a=b^i`$. All its positive counts lie in $`[a,ba]`$. With $`T_m`$ the first-kind Chebyshev polynomial take

```math
X(t)=\frac{a(b+1)-2t}{a(b-1)},\qquad
p_i(t)=1-\frac{T_m(X(t))}{T_m(X(0))}.
```

The numerator has magnitude at most one on the interval. The denominator is at least $`1+2m^2/(b-1)\gt3`$, since $`T_m(\cosh v)=\cosh(mv)\ge1+m^2(\cosh v-1)`$ by the power series. The constant coefficient of $`p_i`$ is zero.

Expand each positive power $`t^j`$ directly into the $`d^j`$ ordered products of pair bits. Collapse repetitions, attach $Z$ and the exact helper code test, then merge. Every raw part forces a true pair and all padding bits. Thus it certifies individually and gives zero at false inputs for every code. On a true input exactly the correct code applies and the error is below $`1/3`$.

There are at most $`4md^m`$ columns before merging. For mass, the absolute coefficient sum of $X$ as a polynomial in $`t/d`$ is at most $`3+2d\le5d`$. The recurrence $`T_{j+1}=2XT_j-T_{j-1}`$ bounds the corresponding sum for $`T_m(X)`$ by $`(11d)^m`$. Each power of $`t/d`$ expands as an average, so $`M\le4(1+(11d)^m)`$. Merging cannot increase either price. Both log costs are $`O(d^{1/8}\log d)=o(\log N)`$. Even writing all padding literals costs only polynomial length.

## Decision cost

Each raw bit matters. For a pair member set its mate and the padding to one and disable all other pairs. For a padding bit complete one pair and set the other padding to one. In the connected output cone with $B$ binary, $U$ unary and $C$ constant nodes, the $`2B+U`$ wires must give every nonoutput node an outgoing wire. Hence $`2B+U\ge N+C+B+U-1`$. A positive formula pays $`d+(d-1)+(N-2d)=N-1`$, attaining the lower bound at both budgets. These minima concern the decision alone.
