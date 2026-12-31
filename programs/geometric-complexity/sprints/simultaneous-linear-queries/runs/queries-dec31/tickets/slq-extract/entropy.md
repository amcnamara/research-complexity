# How often can one affine rule work?

**Author bound uniform over dictionaries, cubes and policies.** In the [full problem](../../../../SPRINT.md), suppose a redesigned decoder can exhibit affine choices that together recover even a fixed fraction of the outputs. It suffices that the **same affine functions** work on a set of $`2^{\Omega(\sqrt u\log^2 u)}`$ points of a Boolean cube of dimension $`\Theta(u)`$ to force the $`u^{3/2}`$ lower threshold at constant overhead. For the sharper threshold it suffices to have $`2^{\Omega(u)}`$ such points. The successful set can be chosen freely. The addresses representing those functions can be arbitrary and need only work there.

On the original **integer** grid the calculation proves an unconditional restriction on every subquadratic scheme. If we describe its choices by a query-dependent tag selecting a family of affine functions as above, that tag needs essentially the entire entropy of the query. No charge for the tag is part of the original model. The statement measures how far this kind of extraction can generalize across queries.

## Statement with all parameters

Write $`V=\mathbb R^{u\times u}`$, $`E_a=\{az^\top:z\in\mathbb R^u\}`$. Use a real affine map $`x\mapsto a(x)`$ of linear rank $m$ from $`\mathbb R^m`$ into $`\mathbb R^u`$. Let $A$ be any nonempty subset of $`\{0,\ldots,Q-1\}^m`$ with $`Q\ge2`$, $`1\le m\le u`$. For the application, its images are legal queries. Fix **one** family of affine maps $`f:\mathbb R^m\to V`$. At each $`x\in A`$ require the following.

* Every $`f(x)`$ belongs to the span of at most $k$ vectors from a fixed dictionary of length $L$, with $`k,L\ge1`$. One may even use a separate dictionary per function.
* Their joint span $`Y_x`$ has dimension at most $s$. For $`a(x)\ne0`$, it contains at least $p$ independent directions of $`E_{a(x)}`$, where $`1\le p\le u`$. Which directions can depend on $x$.

No condition applies outside $A$. In particular the chosen spans may come from arbitrary new lists of length at most $s$. No witness for a value has to be on those lists as long as the value is in their span and has the indicated separate representation. Arbitrary real coefficients, reuse and cancellation are allowed. Use $`s\ge1`$ and set

```math
 R=\log_2 Q,\qquad B=\log_2(2L),\qquad
 \sigma=3ks/p,\qquad \ln^+(y)=\max(0,\ln y).
```

Then

```math
           \log_2|A|
           \le \sigma R+\sigma B
               \left(1+\ln^+\frac{mR}{\sigma B}\right).             \qquad (30)
```

A bound on the mean rank over $A$ suffices with $s$ replaced by twice that bound and one bit added on the right, by retaining at least half the words. The same argument works with an upper estimate on mean rank from counting the **union** of all readings.

## A family of restrictions chosen by dimension

For $`0\lt t\le R`$ let

```math
     C(t)=\max_{\varnothing\ne F\subseteq A}
        \big(\log_2|F|-t\dim\mathop{\mathrm{aff}}\nolimits F\big).
```

Choose a maximizer $F$, put $`U=\mathop{\mathrm{aff}}\nolimits F`$ and $`r=\dim U`$. For every affine subspace of $U$ of codimension $b$ the fraction of $F$ it contains is at most $`2^{-tb}`$. Indeed, if the intersection is nonempty it competes in the same maximum and has affine dimension at most $`r-b`$. This argument works with arbitrary real subspaces of the input, including ones defined using the actual dictionary.

Let $W$ be any subspace of the output matrix space $V$ and consider a single affine choice modulo $W$. Let $w$ be the dimension of the **linear** span of its projected values on $F$. This is also the dimension using all of $U$, and its affine image on $U$ has dimension at least $`w-1`$. For any one span of $k$ projected dictionary vectors the preimage in $U$ is empty or has codimension at least $`w-1-k`$, by rank and nullity. The $`L^k`$ ordered tuples, allowing repeated labels, cover $F$. Consequently

```math
                w\le1+k+\frac{k\log_2 L}{t}.                        \qquad (31)
```

For $`w\ge1`$ the proportion $z$ of this choice escaping $W$ on $F$ satisfies

```math
    z\ge1-2^{-t\max(1,w-1)},\qquad
    \frac{w}{z}
       \le w+\frac{2}{t\ln 2}
       \le 3k(1+B/t).                                               \qquad (32)
```

The zero fiber, if present, is proper and has codimension at least $`w-1`$. For the middle bound use $`1/(1-e^{-y})\le1+1/y`$ for $`y\gt0`$. In particular, a wide new section has much higher escape probability than a line. Charging both by the worst line probability would lose a factor at small $t$.

Start with $`W=0`$. Pick any function with positive incremental width $w$ and add the span of its values on $F$ to $W$. Continue until all the functions are covered. At any fixed input the choices that escape their respective earlier spaces are independent. Thus the sum of the escape probabilities is at most $s$. By (32) the final dimension is at most $`3ks(1+B/t)`$. On the other hand $`a(F)`$ has affine dimension $r$, so it contains at least $r$ linearly independent query vectors. Their output spaces add directly, by applying dual coordinate functionals to their first factors. Hence the final dimension is at least $pr$. We obtain

```math
                       r\le\min(m,\sigma(1+B/t)).                  \qquad (33)
```

The finite maximum defining $C$ is continuous and piecewise linear, with derivative $`-r`$ except at finitely many breakpoints. At zero it equals $`\log_2|A|`$. At $R$ it is zero, since projection onto $r$ pivot coordinates is injective on any affine $r$-space in the grid, and a singleton attains zero. Integrate (33) between these endpoints. The term $`\min(m,\sigma B/t)`$ integrates to at most $`\sigma B(1+\ln^+(mR/(\sigma B)))`$, by splitting at $`\sigma B/m`$ if inside the interval. This proves (30).

The argument adapts the [conditioning charge (17)](../slq-information/sections.md) at `6d6c5111c788ef75d30b127954a869a76b61ddce`. The additional steps are charging the **incremental** width by its own escape probability, optimizing the subset for each dimension price and summing the resulting slopes. The maximizing subsets need not be nested.

## What arbitrary nonlinear choice can do

Suppose the query is uniform on the $Q$-ary cube. A tag $J$ chosen freely from the query and design selects a template, meaning one family of affine maps. The actual lists, sparse witnesses and coefficients need only satisfy the conditions on the fiber of that tag. Different tags may use unrelated families. The dictionaries may all be chosen after the original scheme. We charge only the actual selected rank and work with a uniform bound on witness dictionary length. By (30), if its right side is $D$, then

```math
       \max_j\Pr[J=j]\le 2^{D-mR},\qquad
       H_2(J)\ge mR-D,                                              \qquad (34)
```

where $`H_2`$ is Shannon entropy in bits. This follows by bounding each fiber size and averaging the negative log probabilities. It applies to any policy, even an optimal one. The tag always exists in the uninformative form of the entire query, by taking its actual selected readings as constant functions.

Take $`p=\Omega(u)`$, $`k=O(1)`$, polynomial witness storage, and $`m=\Theta(u)`$.

* For $`Q=2`$, at $`s=o(u^2/\log u)`$ the right side of (30) is $`o(u)`$, using $`v(1+\ln(1/v))\to0`$ at zero with $`v=\sigma B/m`$. Even arbitrary nonlinear selection among $`2^{(1-\epsilon)m}`$ templates for fixed $`\epsilon\gt0`$ would contradict this. At $`s=o(u^{3/2})`$ the right side is $`o(\sqrt u\log^2 u)`$. It now suffices to save order $`\sqrt u\log^2 u`$ bits from the full tag. Equivalently, a **single** template on that many bits' worth of inputs suffices. The hypotheses include actual output directions. A dimension witness unrelated to the outputs on a tiny exceptional set need not pass (33).
* For $`m=u`$, $`a(x)=x`$ and $`Q=u^4`$, at any $`s=o(u^2)`$ one has $`D=o(u\log u)`$ by the same limit, since $`B=O(R)`$. Thus every such design requires $`(4-o(1))u\log_2 u`$ bits in the affine tag. This is an obstruction to extracting **one rule for many grid queries**. It does not exclude the favorable choice of a binary cube. The full-grid tag theorem is nonvacuous by [CONSTRUCT's reviewed one-stage construction](../slq-check-query/review.md) at `599a7aa90d2d174f714a2add102191ac778323e7`. At the [signed address rate](../slq-address/proof.md) at `84a8bc0ff1f7e18ee6de67e9da1d918967d9bace` the bound is $`D=O(u\log\log u)`$. That stronger input is a separate author result.

A simple check on the full-grid estimate uses one tag for all the high bits, leaving the low bit of every row free. On a fiber write $`a=a_0+x`$ with $x$ binary. Store one binary block table in addition to the signed address dictionary, using half the final bundle length in that dictionary. Take blocks of $`\lfloor(\log_2 u)/2\rfloor`$ rows. Read the old list at $`a_0`$ and the $u$ low-bit lookups per block. Constant old readings and affine block readings now recover every output. The common charge stays $`O(u^2/\log u)`$ and the storage is $`O(u^{5/2}/\log u)`$ since each final table multiplier is at most $`\sqrt u`$. Ordinary coordinatewise high bits have at most $`\lceil u^4/2\rceil^u`$ joint possibilities, saving $`u-o(1)`$ bits. A short final fiber for odd alphabet causes no difficulty. This controls the leading term in (34), leaving a gap in the size of the possible saving.

## Scope for the lower argument

For any original cubic scheme one can apply this test directly to its lists, or to new lists obtained by any redesign proving the stated rank cost. Only a polynomial bound on the separate representations enters. A successful proof of extraction with constant-factor mean rank on the successful subset and polynomial storage would transfer from that original scheme by (30), using the half-subset observation. At the minimum target keep this constant overhead when using the smaller successful set. For the larger set of exponential size in $u$, even an overhead $`O(\sqrt u/\log u)`$ works for that target. No claim is made that the protocol always produces such a subset.

[CONSTRUCT's binary reduction](../slq-union/binary.md) at `e9ccf2d14a3921be29bcf25bcda172a09db2b23c` turns sufficiently efficient binary schemes on arbitrary data subspaces, or on sign subsets of fraction $`\exp(-o(m))`$ with full data, into violations at the stronger threshold. Its cost includes an increase in side length and an alphabet conversion. [DIMENSION's density result](../slq-dimension/density.md) at `048643d44f75d821aeab8025d7d38e65a9946549` instead completes partial coverage of the full integer grid by differences and common directions. Equation (30) goes in the lower-bound direction under an affine template, including on much thinner sets. We use neither conversion to assume affine structure. The reductions and entropy estimates here are hand proofs.

## Comparison and verification

[Göös, Pitassi and Watson, Section 3.3, Lemma 5](https://arxiv.org/pdf/1703.07666#page=6), [journal version, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7), give a related density-restoring partition. On a product alphabet they fix selected blocks until every projection to free blocks has high min-entropy relative to its length. The distribution in (31) must resist **arbitrary real affine** tests after restriction, including preimages under projected sections. Control of coordinate projections would not directly give this. For example, condition $N$ fair bits on sum $`N/2`$, with $N$ large and even. On any $j$ coordinates the largest atom is at most $`\binom{N-j}{\lfloor(N-j)/2\rfloor}/\binom N{N/2}`$. For $`j\le N/2`$ each consecutive central-binomial ratio is at most $`(1+2/N)/2`$, and for $`j\gt N/2`$ the atom is at most $`(N+1)2^{-j}`$. Thus all projections have min-entropy at least $`0.9j`$ although one nontrivial affine equation holds identically. Here one maximizer at a time suffices, and the envelope tracks the costs over all rates. This is a comparison of operations. No communication bound is used.

[Escape.lean](Escape.lean) checks the passage from an upper price per incremental dimension and escape count to the total dimension versus mean rank. It uses the intersection increment from the earlier [Charge.lean](../slq-information/Charge.lean) with the same attribution as (17). Apply `weighted_charge` to any positive rational upper bound for the right side of (32) and take the infimum. Both axiom checks return `propext`, `Classical.choice` and `Quot.sound`. Replay as in [the recoding verification](mixing.md#formal-scope) with `Escape.lean`. The extremal subset calculation, real probability bounds, integral and applications are outside this formal check.
