# A common restriction at depth six

**Candidate result for the second pool.** There are explicit polynomial-size tautological DNFs on $K$ input bits for which every monotone arithmetic certificate of ordinary depth at most six has size $`2^{\Omega(K^{1/4})}`$ at every shift $`2^{-cK^{1/4}}\le\epsilon\le1`$, for a sufficiently small fixed $`c\gt0`$. This covers either output gate, unbounded fan-in and shared circuits. The run supervisor suggested using a second common pool, and independently suggested keeping the inner raw bits by allowing local selector dependence. The latter saves an entire padding cost.

The proof uses [the local charge argument](local.md). It extends the **unreviewed** depth-five reasoning at [cf604321e](https://github.com/amcnamara/research-complexity/commit/cf604321ec2b688b179e70738e459cab0ec3e520). Neither that premise nor this conclusion is covered by the earlier depth-four review. The common restriction below is a separate, elementary assertion.

## Output and input accounting

Use the [inner DNF](local.md#inner-instance) with $m$ edge roles, $N$ data bits, $r$ raw selector bits per role and $L$ terms. Write $Q$ for the least power of two at least $`2N^2`$, and $`b=\log_2 Q`$. Replace only the $N$ data bits with roles addressed into one new pool of $Q$ bits. Give each an independent binary word of length $b$. Keep all $mr$ raw bits.

1. Include one term for each unordered pair of outer roles and each common location, fixing both outer words there.
2. For each inner term mentioning $d$ data bits, list all injections of these $d$ roles into the outer pool. For each, fix those outer words, the specified bits at their selected locations, and exactly the original raw literals. For $`d=0`$ this keeps the term unchanged.

The count is positive on outer collisions and equals the inner count on every outer injection, including on inner collisions. All outer words represent locations. No claims on the unselected data need to be added. We have

```math
K=Q+Nb+mr=\Theta(m^4),\qquad
L_{\rm out}\le\binom N2 Q+LQ^\Delta,\qquad
w_{\rm out}\le\max\{2b,(1+r+b)\Delta\}.
\qquad (5)
```

Indeed $`d\le\Delta`$ even though a term can mention logarithmically many raw bits. Enumeration and total literal cost are polynomial in $K$. The minimum count is one. The formal output has coefficient count minus $\epsilon$ at each monomial choosing one of $`x_i^0,x_i^1`$ per bit, zero elsewhere. The unshifted count and the all-ones tensor each have polynomial-size depth-three formulas by padding missing literals with unary sums. The DNF as a Boolean function is constant one.

We count operation gates on a path, allowing nonnegative real scalars and weights, and first count leaf occurrences $S$. Prune zeros, flatten adjacent equal operations, and pad with fan-in-one identities as needed. At every gate all monomials use one variable per bit of a fixed scope. Indeed, extending by one monomial of each multiplicative sibling on the path to the root has to give a supported full monomial by nonnegativity. Thus product children partition their parent's bits, and sum children have equal scopes. This covers proper subsets of inputs and constants.

## Common restriction lemma

Temporarily use $D$ addressed bits, $`Q\ge2D^2`$, $`D\ge2`$, and any number of extra raw variables left untouched. Consider a collection of bottom $`\Pi\Sigma\Pi`$ occurrences on **arbitrary** scopes with at most $S$ leaves in total. Each is a product of sums of explicit monomials. It suffices that each occurrence has disjoint factor scopes with the fixed support property just proved. Different occurrences may overlap arbitrarily.

There is a **single** outer injection and pin of all unused data such that, for each occurrence $p$ and **every** setting of its own untouched raw bits, its remaining table admits a sum of at most $`R_p`$ nonnegative unary products, with

```math
\sum_p R_p\le 8S^2 .
\qquad (6)
```

The decomposition may change with the local raw word. No raw word is fixed by this lemma.

Draw the injection uniformly without replacement, and pin every other data bit independently and fairly. Let $`w=2\lceil\log_2(2S)\rceil`$. For a monomial on $a$ outer data bits in a factor of width $`a\ge w`$, **ignore all raw and outer address conditions**. If $B$ is its set of data positions and $U$ the live set, the probability of surviving the other pins is at most

```math
2^{-a}\mathbb E\,2^{|B\cap U|}
=2^{-a}\sum_{J\subseteq B}\Pr[J\subseteq U]
\le ((1+D/Q)/2)^a\le(5/8)^a .
```

There are at most $S$ bottom monomials. With probability at least $`1-S(5/8)^w\ge1/2`$ every such wide monomial dies. Call this event $G$. Each occurrence with a wide factor then vanishes for every raw setting and may take $`R_p=0`$.

For an occurrence with only narrower factors, complete its data partition with a **separate singleton for each missing location**. This keeps the widths bounded, even when its data scope is empty. Let $`C_p`$ count draws hitting a previously hit block. At each local raw word a surviving factor with $a$ live bits is a nonnegative table. Slice all but one bit if $`a\ge1`$, and take a scalar otherwise. Multiplying over disjoint factors gives $`R_p=2^{C_p}`$ as a valid cap. Extra singleton locations add zero repeat hits and do not enter the represented function. After $i$ draws at most $iw$ positions are in previously hit blocks. Therefore

```math
\mathbb E\,2^{C_p}
\le\prod_{i=0}^{D-1}(1+iw/(Q-i))
\le e^{w/4}\le 2^{w/2}\le4S .
```

Take the sum over narrow occurrences **without conditioning on** $G$. Its mean is at most $`4S^2`$. Its conditional mean on $G$ is at most twice that by nonnegativity. One outcome there proves (6) simultaneously. Choosing different pins for different gates would not justify substitution into the higher layers.

## Both outputs

**Sum.** The padded form is $`\Sigma\Pi\Sigma\Pi\Sigma\Pi`$. Apply (6) with $`D=N`$ to all fourth-layer products counted from the output. These are disjoint occurrences in the formula. Fix that single outer slice. What remains is the exact inner output on every inner word. A factor at layer three is a sum of these restricted occurrences with common scope. For **each** setting of the raw bits in this scope, concatenate their lists. This costs at most $`8S^2`$ products per factor. There are at most $S$ top products. The scopes remain fixed, even for a word on which a table vanishes. Layer-three factors can be normalized on their full local cubes since different siblings have disjoint scopes. Equation (4) of [the local bound](local.md#which-bits-must-stay-hidden) applies with $`R=8S^2`$. This is a bound on conditional representations. Concatenation need not produce one syntactic depth-five formula on the raw bits.

**Product.** The padded form is $`\Pi\Sigma\Pi\Sigma\Pi\Sigma`$. Fix any valid outer slice. Every pair of remaining data locations can now be live together under some injective choice of inner addresses. On any such choice pin the unused inner data arbitrarily. Each nonzero root factor has positive mean on its live scope. In edge signs the resulting target is

```math
T_\epsilon(z)=n/2-\epsilon-\tfrac12\sum_v(-1)^{c_v}\prod_{e\ni v}z_e ,
```

where $`c_v`$ is the charge. Each vertex star has a nonzero Walsh coefficient. If split among disjoint product factors, each nonempty part would also have a nonzero coefficient, by using all other means. A proper nonempty subset of a star cannot be another star in the simple graph with minimum degree at least three. Connectedness therefore puts all live bits in one root child. The scopes were fixed before choosing the inner words, so the pair property puts **all** inner data in one child. Address-only children may still be nonconstant.

Expand only the outer sum of the distinguished $`\Sigma\Pi\Sigma\Pi\Sigma`$ child. Include the remaining root children as separate selector-only factors in each top product, retaining their values on every raw word. The layer-four sums within the child have at most $S$ products of unary forms by fixed support. The selector-only factors cost one scalar at each local word. This meets the same local bound with $`R\le S`$. Dividing by a selector-dependent scalar before applying the target estimate would have required extra justification.

In both cases $`\log_2 S=\Omega(m)`$ at all $`2^{-hn/12}\le\epsilon\le1`$. A DAG with $s$ wires unfolds at depth six to at most $`\max(1,s)^6`$ leaves. For $s$ operation gates combine repeated sum inputs by weights and combine constants. Repeated nonconstant product children would violate disjointness. The unfolding then costs at most $`(s+2K+1)^6`$. This proves the stated bound since $`n=\Theta(K^{1/4})`$.

## If every bit is wrapped

The original suggestion also works literally. Put $`D=N+mr`$ and use $Q$ the least power of two at least $`2D^2`$. Now there are no untouched selectors, so (6) really converts the sum-root formula to a depth-five one on the inner variables. Concatenate lists and use at most $`2D`$ variable leaves per unary product, plus scalar leaves if charged. The cost is $`O((D+1)S^2)`$. For the product root fix any outer injection and use the same inner argument as above.

Writing $`w_0`$ for maximum inner term width, there are at most $`B=\binom D2 Q+L Q^{w_0}`$ terms. A term of width $`w_0=\Theta(\log m)`$ alone has $`Q(Q-1)\cdots(Q-w_0+1)`$ substitutions, with new width $`(1+\log_2 Q)w_0=\Theta(\log^2 m)`$. Thus literal enumeration takes $`2^{\Theta(\log^2 m)}`$ terms, too many for the natural input length. Add $B$ padding bits to obtain $`K'=Q+D\log_2 Q+B`$. One may use all of them by splitting one collision term along a balanced binary decision tree with $B$ internal nodes, one distinct padding bit per node. Its $`B+1`$ path guards partition all words. This is the guard partition suggested in the earlier synthesis comparison adapted to the larger budget. The count stays unchanged, and fixing any padding word recovers the same tensor. The term count is at most $`2B`$, with width $`O(\log K')`$. We get $`\log_2 K'=\Theta(\log^2 m)`$, so for some $`a\gt0`$ the size is at least $`2^{2^{a\sqrt{\log_2 K'}}}`$ throughout $`2^{-2^{a\sqrt{\log_2 K'}}}\le\epsilon\le1`$ for large parameters. This is superpolynomial. Formula (5) avoids that loss.

## Finite adverse controls

Run `python3 -B outer.py` from this directory. The toy DNF has 106 outer terms, 768 valid words with identical counts and 256 colliding words. Across all 4,960 triples from 32 positions, each of 31 matching partitions separately permits zero repeats but the sum of their repeat counts is always three. The test also includes proper subsets, an empty scope and a wide monomial, measuring the mean on the simultaneous good event. A second test explicitly compiles the sliced unary lists for 5,376 local settings and live words, with data pinned before choosing raw bits. The star test excludes all 254 proper data splits for a four-vertex complete graph on eight available locations. These are checks of finite identities. The small instances do not satisfy the asymptotic hypotheses of the lower bound.
