# Reduction to one law on bases with pairwise odd witnesses

**SUPPORT · circuit · candidate hand theorem.** The [independent-set version](dense.md#two-independent-sets) can require that the negatives be **exactly the bitwise complements of the positives**. Both sets come from one binary matrix with independent designated columns. A weak test for a single distribution on its positive bases suffices. Below are the exact reductions and the cost of using this version in the [shared port construction](price.md).

## The scalar test

Let $`d=g+1`$, $`h\ge1`$, $`r=h+d`$ and $`q=2h+d-1`$. Use a full row rank binary $`r\times 2r`$ matrix

```math
G=[A\mid F\mid t],\qquad GG^{\mathsf T}=0 ,
```

where $A$ has $q$ variable positions and the $`d+1`$ designated columns $`F,t`$ are independent. Write $F$ also for the span of its columns. The row space of $G$ equals its orthogonal complement by dimensions. This gives an identically self-dual binary matroid in the [usual terminology](https://doi.org/10.1016/S0195-6698(84)80019-0). No connectivity, representability over other fields or additional regularity is needed.

Use the $h$-sets $X$ of variable positions such that $`X\cup F`$ is a basis and the expression of $t$ on this basis uses **only** positions of $X$. Call this family $`\mathcal X`$. The sole task is to accept every $`X\in\mathcal X`$ and reject every $`\bar X`$, complementing **only** the $q$ variable bits. An empty positive family makes the task trivial. Take binary monotone gates and free reuse of wires as before. Two facts will be useful.

1. The complements are exactly the independent $`(h+g)`$-sets spanning a hyperplane containing $F$ and missing $t$.
2. Write $`Z_X\subseteq X`$ for the unique expression of $t$. For any $`X,X'\in\mathcal X`$, including equal ones, $`|Z_X\cap Z_{X'}|`$ is odd. In particular the positive sets are intersecting. The input need not reveal which subset is the expression.

For the first fact put the columns of $`X,F`$ first. If these form a basis, row-reduce to $`[I\mid C]`$. Orthogonality gives $`CC^{\mathsf T}=I`$, so the complementary columns $`\bar X,t`$ form a basis too. The converse follows by swapping the roles. The coefficients of $t$ at $F$ are the entries in the last column of $C$ at the $F$ rows. In the reverse basis change $`C^{-1}=C^{\mathsf T}`$ these same entries are the coefficients of $t$ in the expressions of the columns of $F$. Thus they vanish in precisely the claimed case. For the second fact, the vector with support $`Z_X\cup\{t\}`$ lies in the kernel, hence in the row space. Two such vectors have zero dot product, including their common one at $t$.

## Extending arbitrary lists by fixed positions

Start with **any** list on $q$ positions for the two independent promises, with independent $`F,t`$, without assuming orthogonality. If $G$ lacks full row rank neither endpoint exists. Otherwise let $`s_0=2r+1`$. Append $`s_0`$ positions to be wired low and $`s_0`$ to be wired high. Increase the ambient dimension by $`s_0`$. The new matrix has the form

```math
 \widetilde G=
 \begin{pmatrix}
 U & 0\\[0pt]
 M & I_{s_0}
 \end{pmatrix}.
```

Here $`U=[G\mid G\mid 0]`$. The middle $`[G\mid 0]`$ is the low block, and $M$ occupies the first $`4r+1`$ columns in the bottom rows. We construct $M$ with rows orthogonal to $U$ and $`MM^{\mathsf T}=I_{s_0}`$. It follows that $`\widetilde G`$ has full row rank $`r+s_0=3r+1`$ and mutually orthogonal rows, each orthogonal to itself too.

Let $E$ be the row space of $U$. Since $`E\subseteq E^\perp`$, the dot product descends to a nondegenerate symmetric form on $`E^\perp/E`$ of dimension $`2r+1`$. The last coordinate unit vector witnesses a nonzero self-pairing. This space has an orthonormal basis. Split off a norm-one vector, repeating until the remaining form is alternating. In a nonzero nondegenerate alternating remainder, take a nonzero $u$ and a $v$ with pairing one. Their plane is nondegenerate and can be split off. For each such pair and a previously obtained unit vector $e$ orthogonal to it, replace the three vectors by

```math
 e+u,\quad e+v,\quad e+u+v .
```

They are orthonormal, leaving unit vectors available to continue. Lift the finished basis arbitrarily to rows in $`E^\perp`$ to obtain $M$.

The last $`s_0`$ high columns are independent pivots. Contraction recovers $G$ on the original positions, including the designated columns. Thus enabling those pivots and disabling the added low positions implements **both** original independent endpoints by wire substitution. It preserves the gap and takes $h$ to $`H=h+s_0=3h+2d+1`$. After reordering, the variable length is $`2H+d-1`$, as required. The designated columns are still independent by projection. Although the actual wires for added positions are fixed, the supplied test must handle the full complementary family of the augmented matrix. In particular the support of a distribution on positives used below need not be confined to the slice with those wires fixed.

## Exact equivalence and one-sided weak testing

Let $`J(h,d)`$ be the worst minimum monotone size of the complementary task above. Projecting the variable list modulo $F$ immediately gives a basis-versus-hyperplane problem in dimension $h$ with nonzero target the image of $t$. Programs with all source columns at incoming roots and unused basis identities low, as in [the fixed transfer](dense.md#a-common-block-on-the-sparse-matrix), give

```math
 J(h,d)\le B(n,g)\qquad (2h+d-1\le2n,\quad 1\le g\lt n).
```

Conversely take the fixed matrix at index $b$ and put $`h=M(b)`$. Pad its $`2h`$ inputs by $g$ additional zero positions set low, obtaining $`q=2h+d-1`$. The [tag and shift reduction](dense.md#two-independent-sets) followed by the just-proved augmentation gives

```math
 B(b,g)+1\le4(q+1)2^d \big(J(3h+2d+1,d)+1\big).
```

Now fix a matrix for $J$ and $`0\lt\gamma\le1`$. Suppose that for **each** law $`\mu`$ supported on $`\mathcal X`$ there is a monotone test of at most $s$ binary gates with

```math
 \mathbb E_{X\sim\mu}\big(T(X)-T(\bar X)\big)\ \ge\ \gamma . \qquad (1)
```

This is one law and a prescribed pairing, with no quantification over independent negative laws. The test is allowed to depend on the law. A separator trivially suffices with $`\gamma=1`$. Conversely finite minimax gives a mixture of tests with expected difference at least $`\gamma`$ on **each** pair. Mix each test equally with its monotone dual $`T^*(x)=1-T(\bar x)`$, implemented at the same price by swapping AND/OR and constants. The resulting acceptance probability is at least $`(1+\gamma)/2`$ on each positive and at most $`(1-\gamma)/2`$ on each negative. This argument is related to [SYNTH's finite-game criterion](https://github.com/amcnamara/research-complexity/blob/16b1922af0091953e50aa68cc10e87c3a61b9a87/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md). Here the pairing follows from the matroid itself. Merely testing a single uniform law would not give the minimax conclusion.

A majority of $m$ independent draws, with $m$ odd, makes pointwise error at most $`\exp(-m\gamma^2/16)`$ by the [same exponential estimate](price.md#one-ordered-list-in-one-window). At variable length $q$ choose $`m=2\lceil 8(q+1)/\gamma^2\rceil+1`$ to obtain one exact circuit by a union bound over all words. For any odd $m$, the budget is

```math
 W(m,s)=ms+2^j j(j+1)/2,\qquad j=\lceil\log_2 m\rceil . \qquad (2)
```

Indeed pad with zeros to $`2^j`$ bits and sort with comparators (AND and OR). Recursively sort opposite directions on halves. The ones then occupy a circular interval. On such a bit string compare antipodal pairs, putting the larger bits in the first half. If at most half the bits are ones, the second half is zero and the first half has a circular interval of ones. Otherwise apply the same argument to the zeros. Thus after one layer each half can be merged recursively. Each merge takes $j$ layers of $`2^{j-1}`$ comparators, so the full sort has $`j(j+1)/2`$ layers at two gates per comparator. Read the desired threshold. This construction also handles ties among equal inputs.

In particular existence of one polynomial exponent for the original scalar task at $`g(b)=\lceil\log_2\log_2 b\rceil`$ at all large orders is equivalent to (1) with polynomial $s$ and inverse polynomial $`\gamma`$ for all the complementary tasks at their corresponding growing gap $`g(h)`$. Here are the rescalings to avoid a quantifier issue. From $B$ use index $`n=2h`$ and extra disabled zero columns when the supplied gap is larger. To obtain $B$ from (1) at index $b$, use independent-test dimension $`h=M(b)`$ and, for example, supply the complementary task at $`H=4h`$. Use gap $`g(H)`$, padding to that gap before the tag reduction, extending negatives for the monotonicity argument. The extension from $h$ to $`3h+2d+1`$ leaves room. One may increase the final dimension to $H$ by direct sum with pairs of identical new unit columns, one high and one low per pair. This retains orthogonality, the endpoint conditions and the gap. All factors in the prices are polynomial under these rescalings.

## Direct price at the host cap

Use the graph, charges, closures, three premises for the lower comparison, physical cost model, $`n=P`$ and quantities of [price.md](price.md#fixed-comparison). Take $`G=g`$ in its finite budget (the symbol $G$ there is a gap). One can use (1) at just

```math
 H=3n+2d+1,\quad d=g+1
```

without a factor $n$ for making every individual supplying test exact. In [formula (1) of price.md](price.md#finite-budget) leave the selection, $D$ and $S$ unchanged and substitute for the per-copy scalar cost $B$ the value

```math
 B_{\rm use}=32\cdot 2^d \big(W(m,s)+1\big),\qquad
 m=2\lceil 16(d+8)/\gamma^2\rceil+1 . \qquad (3)
```

This is a substitution **inside the randomized construction**, with the same exact final guarantee. It does not bound the exact scalar minimum by (3).

Indeed each prefix completion uses a fixed $n$-row matrix with $`n+g`$ input positions including the spare zeros, and $n$ row identities controlled by the piece flags. Treat these identities as ordinary additional columns, giving $`q=2n+g`$ positions. If the chosen bottom is $a$, the $`n-a`$ trailing identities are enabled. Contracting them leaves exactly the designated $a$ rows. Thus each certified independent endpoint is a basis of size $n$ before contraction and each certified negative endpoint has size $`n+g`$, rank $`n-1`$ and misses the designated coordinate. The same argument holds at bottom $b$ before dualizing the complementary circuit. The ordered prefix and its target row are fixed before the flags are read.

Apply the tag reduction to this $n$-dimensional problem, with 32 independent tag choices and all $`2^d`$ shifts per choice. For each shift use the orthogonal augmentation and an independent $m$-draw majority. The tags and completions are fixed when choosing mixtures for the individual matrices. Inputs still enter as constants, row flags and ordinary variables. A majority errs at a specified required endpoint with probability at most $`e^{-2(d+8)}`$. For each basis every tag choice has a good shift. For each negative a given tag is onto with probability greater than $`1/4`$ and then every shift has the required negative endpoint. Thus OR over shifts and AND over choices has pointwise failure probability at most

```math
 (3/4)^{32}+32\cdot2^d e^{-2(d+8)}\lt1/1024 .
```

Only the promised shifts need to be correct. The circuit remains monotone for every realization. We can apply this bound at the fixed certified subset or superset of the actual word in the prefix test and use monotonicity. The resulting probability of a forced one for an independent prefix exceeds $`9/32-1/1024`$, and the probability of an uncertified rejection at the first failure is at most $`1/4+1/1024`$. Even allowing the original $`1/128`$ deviation puts these strictly on opposite sides of $`17/64`$. Draw fresh circuits for independent trials. Dualize the chosen gates for the complementary query, including interchanging the constants in the augmentation, using the complementary row flags already charged. The proof of the exact outer threshold now applies unchanged. All AND and OR combinations after the copies fit in the extra unit per copy of (3).

At $`g=\lceil\lg\lg P\rceil`$ suppose (1) holds at these dimensions with $`s=O(P^\sigma)`$, $`\gamma=\Omega(P^{-\eta})`$, $`\sigma,\eta\ge0`$. The resulting cost is

```math
 O\left(P^3+P^{2+\sigma+2\eta}(\lg P)^6\right).
```

Indeed $`2^d=O(\lg P)`$, $`m=O(P^{2\eta}\lg\lg P)`$ and the sorting depth is $`O((\lg P)^2)`$. Therefore at $`P^8`$, **any $`\sigma+2\eta\lt6`$ suffices**. For example size $`P^3`$ and advantage $`1/P`$ would work. More generally any fixed $`a\gt\max(3,2+\sigma+2\eta)`$ suffices for the same bound

```math
 K_a(P)\le\lceil\lg P\rceil-\lfloor\lg(g+1)\rfloor .
```

This statement is pointwise in the available orders. A supply on just an unbounded subsequence of these dimensions gives the corresponding subsequence conclusion. At a common exponent for all large orders it would give a growing saving for all large orders. The [checked interval](price.md#fixed-comparison) at cap eight remains unchanged without this hypothesis.

### Using the public dense test directly

The same count also prices an **exact** supplier in [the public block version](dense.md#a-common-block-on-the-sparse-matrix). Use $`n_0=6P`$, so $`q=2P+g\le\lfloor n_0/2\rfloor`$ and $`2^d\le n_0/2`$ for the predicted gap eventually. Replace $`W(m,s)`$ in (3) by $`B_{\rm pub}(n_0,g)`$ using the direct programming of the independent list. No majority or orthogonal augmentation is needed in this variant. A scalar upper bound $`O(n_0^{6-\epsilon})`$ on **just these prescribed dense endpoints** would still suffice at cap eight. This conclusion also follows without an assumption about responses on every omitted set.
