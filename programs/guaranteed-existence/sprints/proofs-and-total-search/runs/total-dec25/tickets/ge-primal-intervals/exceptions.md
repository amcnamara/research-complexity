# Arbitrary interactions with exceptional vertices

Here the maximum degree can exceed $n$. The gain is a single list on a larger family of mixed tournaments. Fix a partition $`V=A\sqcup B`$ before the input, with $`a=|A|\ge K\ge3`$ and $`b=|B|\ge1`$. Put $`n=a+b`$. The first construction covers **either** of the following with one integer list.

* The leading strongly connected component of $V$ has size at most $K$.
* The leading component of the tournament induced on $A$ has size at most $K$.

In the second case the whole tournament may be strongly connected. All comparisons in $B$ and between $B$ and $A$ are unrestricted. The runtime need not recognize either promise. These are pointwise assertions about the same static columns.

For $`L=\log_2 n`$, $`K\sim cL`$ and $`b=n^{\alpha+o(1)}`$, with $`0\lt c\lt1/4`$ and $`0\lt\alpha\lt1`$, the logarithms of total absolute coefficient mass and support are at most

```math
\left(\max(2c,\alpha^2/2)+o(1)\right)L^2 . \qquad (14)
```

The same holds with $`c=0`$ for $`K=o(L)`$. The degree is at most $`n+a`$. We will also cover odd regular inputs using rational weights and add a condition where the exceptional labels need not be specified.

## Split identity

Write $`G(V)`$ for the [integer triangle sum](coherent.md) on $V$ or the triangle part of the [joint list](joint.md). Take $`G_K(A)`$ from the integer construction on $A$ and put $`E_A=\sum_{i\in A}s_i(A)+G_K(A)`$. Write $`F=F(V)`$. For the triangle part of the new proof take

```math
J=G(V)+(F-G(V))E_A,\qquad
F-J=(F-G(V))(1-E_A). \qquad (15)
```

In particular it suffices for **one** of the two old proofs to work. This formula is shorthand for a legal expansion. The product $`-G(V)E_A`$ already preserves its triangle. In $`F G_K(A)`$ we retain the positive copy and subtract $`s_x(V)G_K(A)`$ for every $`x\in B`$. Terms with $`x\in A`$ are inconsistent, since each term of $`G_K(A)`$ specifies an incoming edge at every label of $A$.

For the remaining local-star products we use a separate identity for every $`i\in A`$.

```math
s_i(A)F=s_i(A)F(B+i)
+\sum_{x\in B}s_i(A)s_x(B+i)
      \left(1-\prod_{u\in A\setminus\{i\}}x_{xu}\right). \qquad (16)
```

If $i$ wins $A$, only a winner of $`B+i`$ can win globally. A local winner $i$ is already a global winner. A local winner $x$ from $B$ must additionally beat $`A\setminus\{i\}`$. This proves (16). Expand $`F(B+i)`$ by the [direct difference recursion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937`. In the parentheses use one positive term per possible first loss $u$ in a fixed order, with all earlier comparisons required wins. This forces $`x\to i\to u\to x`$. These mixed triangles include failures even when the internal winners have already been compared.

### Cost

Let $`M,S`$ denote the triangle mass and support of $`G(V)`$ and $`P,Q`$ those of $`G_K(A)`$. Let $`H_{b+1}`$ be the unit triangle count of the direct recursion. The triangle mass is bounded by

```math
M(1+a+P)+(1+b)P+aH_{b+1}+ab(a-1). \qquad (17)
```

Replace $`M,P`$ by $`S,Q`$ respectively for an upper bound on distinct terms. Add $n$ for the bare global stars. These bounds count every product with its multiplicity and sign before dropping conflicts and merging. The maximum degree $`n+a`$ pays for the largest product in (15). The mixed terms in (16) need at most $`n+a-2`$ comparisons. All coefficients are integers for the integer choice, or have denominators dividing the initial common denominator in the joint choice. The maximum magnitude is bounded by the mass. In particular (1) and the upper bound $`\log_2 H_{b+1}=(\log_2 b)^2/2+O(\log b)`$ as $b$ grows give (14). The joint version adds only polynomial factors to support and mass for the regular choice in (11).

## Unspecified labels with few losses

A different list handles the existence of **any** vertex with at most $h$ losses, for $`0\le h\lt n`$. Write $`L_h`$ for a triangle sum giving exactly $F$ if such a vertex exists and zero otherwise. This covers, for example, the existence of an **unknown** exceptional set of at most $s$ labels whose removal leaves a nonempty tournament with leading component of size at most $K$, provided

```math
h\ge s+\lfloor (K-1)/2\rfloor .
```

Indeed some vertex of that component has at most its average number of internal losses, and outside the component only the removed labels could add losses.

Expand the union of the low-loss events by inclusion-exclusion. For a set of $t$ specified vertices the sign is $`(-1)^{t+1}`$. Fix their full incident rows consistently, requiring at most $h$ losses in each. There are no terms for $`t\gt2h+1`$, since internal comparisons alone give $`\binom t2`$ losses. Each assignment counted by the intersection gives exactly one such row specification.

To multiply this specification by $F$, take the first specified vertex $v$, its predecessor set $`P_v`$ and the remaining outneighbors $`Q_v`$. If $`P_v`$ is empty, the answer is zero. Otherwise the needed multiplier on that row is

```math
F(P_v)+\sum_{i\in P_v}s_i(P_v)
 \left(1-\prod_{u\in Q_v}x_{iu}\right). \qquad (18)
```

Any global winner must beat $v$, so it must win $`P_v`$. Such an $i$ fails globally exactly when some $u$ in $`Q_v`$ beats it. Again take the first loss, producing the triangle $`i\to v\to u\to i`$. Expand the first term by the direct formula, or the two-copy formula. Discard contradictions with the specified rows, including all the other rows in the intersection. Equality after summing over the rows proves the assertion about $`L_h`$.

The internal orientations have at most $`2^{\binom t2}`$ choices. If the internal losses are $`d_i`$ then each specified vertex chooses at most $`h-d_i`$ additional predecessors. With negative budgets excluded, the number of choices is at most $`(h+1)^t n^{th-\binom t2}`$ in total. Including the choices of labels and the expansion of (18), both mass and support are bounded by

```math
U=(2^h+nh)\sum_{t=1}^{\min(n,2h+1)}
2^{\binom t2}(h+1)^t n^{t(h+1)-\binom t2}. \qquad (19)
```

This uses the two-copy bound when $`|P_v|\le h`$. Each occurrence is a signed unit and the degree is at most $`(2h+2)n`$, also capped by $`\binom n2`$. The exponent of $n$ in the summand peaks at most at $`(h+1)(h+2)/2`$. Thus $`h=o(\sqrt L)`$ gives $`\log_2 U=o(L^2)`$.

## Simultaneous list and counterexample

Take the triangle list $`J+(1-J)L_h`$ and add the bare global stars. If the tournament has a winner then $`L_h=0`$ and $`J=0`$ by the original domain. Without a winner, $`L_h`$ either equals one or vanishes, so this single list works on the **union** of all earlier domains. If (17) is $R$ then the new triangle mass is at most $`R+(1+R)U`$, with the same substitution for support as before. Degree is at most $`n+a+(2h+2)n`$ and at most the total number of comparisons. The denominator is unchanged. Multiplying these lists uses only literal conjunctions. One can stream the products and sort to merge, with time per occurrence polynomial in $n$ and in the bit length of the counts and common denominator. Each term can be encoded in $`O(n^2)`$ bits for comparisons plus sign and $`O(1+\log_2(D(1+R)(1+U)))`$ bits for a numerator with common denominator $D$.

As a concrete choice take odd $n$, $`K=3`$, $b$ the largest even integer at most $`\sqrt n`$, $`h=\lfloor L^{1/3}\rfloor`$, and the joint formula centered at a fixed label of $B$ for regular tournaments of size $n$. Both support and mass have logarithm at most $`(1/8+o(1))L^2`$. This includes every regular input, arbitrary cross comparisons whenever the restricted $A$ has leading size at most three, and arbitrary unknown exceptions of the size allowed above. It does **not** give this exponent on the full problem. Put a regular tournament on $A$ above a transitive $B$. For large sizes, the low-loss test is inactive and both underlying integer lists vanish. No triangle uses the specified center in $B$. Hence the new full list gives zero on a winnerless input.

[Exact replay](exceptions.py) compares signed lists on every six-label tournament using $`a=4`$, $`b=2`$, $`K=3`$. It checks the error product in (15) even outside the promise. The split covers 21,248 promised assignments, adding 14,784 to the original domain. Its merged triangle support is 369, mass 378, peak magnitude two and degree ten. It also checks (18)–(19) for one and two allowed losses. A further nine-label control evaluates the joint split list and the low-loss factor on the same input, including the failure with seven regular labels above two.
