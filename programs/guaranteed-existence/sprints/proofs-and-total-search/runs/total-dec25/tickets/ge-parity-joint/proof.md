# A simultaneous bound for rows and adaptive residuals

Let $t$ be the number of sites. Each pointer can read $q$ rows. The decoder can interleave $r$ row reads with $`\ell`$ additional full residuals. Put

```math
d=3q,\qquad K=\max(0,t-d-r-\ell-2),\qquad
P(d)=\min_{a,b\ge1,\ ab\gt d}(a+3)(b+3),
```

where the minimum uses integers. **Every correct graph** in the model below satisfies

```math
t\ge P(d) \quad\Longrightarrow\quad 4^K\le 2^{\ell+1}3^K. \qquad (1)
```

In particular, with $`c=\log(8/3)/\log(4/3)`$,

```math
t\le\max\{P(3q)-1,\ 3q+r+1+c(\ell+1)\}. \qquad (2)
```

Taking $`a=q+1,b=3`$ gives $`P(3q)\le6q+24`$. Thus $`t\le c(2q+r+\ell+1)+20`$ since $`3\lt c\lt 7/2`$. The total budget in the question must grow linearly. Taking $`a=b=\lfloor\sqrt{3q}\rfloor+1`$ also gives $`P(3q)\le 3q+8\sqrt{3q}+16`$. In particular, for $`\ell=o(t)`$ a necessary condition is $`3q+r\ge t-o(t)`$. The [table construction](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) suffices for $`2q+r\ge t`$ on the same inputs.

## Exact model

Use [the parent relation](../ge-parity-extra/proof.md#exact-setting) at `36e1f09bba4e43c1ffc0ef63d00f2d0d2d7410d5`. At $`t\ge1`$ sites the input consists of independent rows, each with a two-bit target $`b_i`$ and two-by-three binary blocks $`B_{ij}`$ at $`j\ne i`$. The diagonal blocks are zero. A tag $u$ has a three-bit word per site. Over the binary field put

```math
R(u)=b+Bu,\qquad V_u=[\forall i,\ (u_i\ne0)\Longleftrightarrow(R_i(u)=0)] .
```

Any tag satisfying this predicate is an acceptable answer on that input. [Oddness](../ge-parity/proof.md) ensures existence.

There are arbitrarily many but finitely many labels, each with a fixed tag, possibly repeated. Each successor and predecessor at a label with tag $w$ receives $`R(w)`$ and can adaptively read up to $q$ rows of $B$. Each known block row gives its target using the initial residual. Each pointer names a label or null. Keep only mutually chosen directed edges. The distinguished label has no predecessor and is always a proper source. Its successor has the same budget.

At **every** other proper source and every proper sink the decoder must be correct. At label $v$ it receives $`R(w)`$ and makes up to $r$ block row queries and up to $`\ell`$ additional residual queries in any order. The type and address of each next query are determined by $v$ and the answers so far. It can output any tag, queried or otherwise. There is no sign bit, pointer log, neighbor observation or other input-dependent advice. All choices are exact and deterministic with arbitrary nonuniform computation. Complete arbitrary unused branches within these budgets.

## Three calls per signed term

Write $`F_v`$ for in-degree minus out-degree. Over the integers $`\sum_{v\ne *} F_v=1`$ pointwise since each edge cancels and the root contributes $`-1`$. This step needs orientation and both kinds of reporting endpoints.

At a fixed nonroot label group inputs by its two proposed names and the three full residuals at the label and the two proposed neighbors. Use the label itself at a null for the residual, with that reciprocal check false. For a fixed key $j$ let $`w,u,z`$ be the three tags and put $`f=[\text{key}=j]F_v`$. In the [zero-row proof](../ge-parity-groups/proof.md) at `e5261a4265701768630c0cb4427c7cf1a926e530` this key determines the imbalance. Paid rows can change it within the key.

Split $f$ into a positive incoming check and a negative outgoing check, each gated by the key. Refine each of them by the union $S$ of rows queried by **both** pointers at $v$ and the **one** reciprocal pointer relevant to that sign. Each summand depends only on

```math
R(w),R(u),R(z),\ (B_i)_{i\in S},\qquad |S|\le d .
```

Indeed, start with any input passing the key and set tests. Identical listed observations preserve the two paths at $v$, hence the names, and then preserve the indicated reciprocal path. They preserve the set test too. Interchanging the inputs covers a failed test. The union can vary arbitrarily with the transcript. This is an additive decomposition, with no validity assumption on either sign alone.

## A signed count with jointly charged row sets

Take positive integers $a,b$ with $`ab\gt d`$ and $`(a+3)(b+3)\le t`$. Use $`n=b+3`$ disjoint groups of $`a+3`$ rows each. Use the [parent signed weight](../ge-parity-extra/proof.md#a-signed-test-for-any-number-of-groups) with all tags. In residual order $00,01,10,11$ put

```math
h_0=(-3,1,1,1),\quad h_c=(1,-1,0,0)\ (c\ne0),\qquad
H_A(y)=\prod_{i\in A}h_{y_i}(R_i(y)).
```

Sum over partial assignments of distinct tags to groups. An assignment with $j$ empty groups contributes the product of its assigned factors times $`(-1)^j j!`$. Call the resulting weight $D$. Each contrast has zero sum and equals one at every permitted value. Under uniform inputs the mean of $D$ is $`(-1)^n n!`$ by independence of groups.

The affine span $C$ of $`w,u,z`$ consists of at most $`w,u,z,w+u+z`$. Every residual on $C$ is fixed on the key. If some $`y\in C`$ is valid there, the weight multiplying $f$ reduces to full injections avoiding $y$. Each incomplete assignment avoiding $y$ cancels against its $j$ possible insertions of $y$ since its factor is one. In a remaining injection at most three tags belong to $C$. At least $b$ groups have tags outside $C$.

For any one summand of $f$, one of these outside groups meets the summand’s $S$ in fewer than $a$ rows, since the groups are disjoint and $`|S|\lt ab`$. That group has at least four unread rows. By the separation argument below, one unread row permits arbitrary translations of the corresponding outside residual while preserving the three observations. The summand and all other factors stay fixed. Averaging that row's contrast gives zero. This proves $`\sum_x D(x)f(x)=0`$ for every key having a valid span member. The row and the group may depend on the summand and injection.

Summing over all keys and labels gives the nonzero mass of $D$. Hence there is a key with **no valid span member and with $f$ nonzero somewhere**. Fix this key and this function. Subsequent counts use the full set of completions of fixed observations. Membership in the key and nonzero imbalance will be enforced by $`f\ne0`$ at the eventual witness.

## A count that retains nonzero imbalance

A cell fixes $`h+1`$ residuals, starting with the triple above, and a set $T$ of block rows. It consists of all completions of these constraints. It is a product over sites since every residual coordinate uses just its corresponding input row. Write $U$ for the affine span of the observed tags. It contains at most $`2^h`$ tags with fixed residuals.

For any $`y\notin U`$ a binary affine scalar function vanishes at the observations and takes value one at $y$. Translate by the first observed tag and separate by a linear functional on a basis. Its linear part $L$ has to satisfy $`L(y+v)=1`$ for every observed $v$. Express the all-ones right side in a basis of columns of this consistent system. That uses at most $`h+1`$ bits of the tag. Choose the constant to vanish at the first observation.

In any row outside those sites and $T$, add that affine function times an arbitrary pair of bits to the residual map in that row. Only the target and off-diagonal blocks there change. These independent translations permute cell completions and make $`R_i(y)`$ uniform in each such row. Each row accepts at most three out of four pairs. For any integer $`0\le k\le t-|T|-h-1`$ the fraction of completions where $y$ satisfies every row **outside** $T$ is at most $`(3/4)^k`$.

**Signed version.** Suppose $f$ is nonzero somewhere on a nonempty cell. Suppose on this cell it is a sum of functions each depending on at most $d$ further rows, possibly different sets. For a fixed set $`Y\subseteq U^{\mathrm c}`$ assume

```math
k+d+|T|+h+1\le t,\qquad |Y|3^k\lt 4^k .
```

Some completion has $`f\ne0`$ and each member of $Y$ fails a row outside $T$.

Prove this by induction on $d$. If $f$ is constant, use the preceding count and a union bound. This includes $`d=0`$. Otherwise a pair of completions differing in only one row $`i\notin T`$ has different values, since changing rows successively connects any two completions. Fix that row at its first value. On the smaller cell take the difference of $f$ with that row set to its second and first values. The difference is nonzero somewhere. Terms missing the row disappear, and each remaining term depends on at most $`d-1`$ further rows. Apply induction with $`T\cup\{i\}`$ and the same $k$. Every failure found is independent of row $i$. At least one of its two values gives nonzero $f$. Restoring that choice preserves every failure and proves the assertion.

The signed version never conditions a uniform distribution on $`f\ne0`$. Such conditioning could bias even an unread row. The auxiliary row fixings in this induction are local to a single use of the count.

## Interleaving

Suppose the strict reverse of (1) holds. Then $`K\ge2`$. Begin on the full triple cell of the chosen key with $`T=\varnothing`$. Maintain two facts. All tags in the current span are invalid, and $f$ is nonzero somewhere on the cell. The original decomposition of $f$ still uses at most $d$ additional rows per term since the triple remains fixed.

* For a block row query choose the row at any nonzero witness and intersect the whole cell with that row answer. This increases $`|T|`$ by at most one, keeps the witness and leaves the span unchanged.
* Before an additional residual query at tag $z$ we have $`h\le\ell+1`$ and $`|T|\le r`$. The address is fixed by the transcript. The enlarged span is $`U\cup(z+w+U)`$. Its new members form a set $Y$ of size at most $`2^h`$. Apply the signed count with $`k=K`$. Fix only the residual at $z$ at the resulting witness. All members of the enlarged span remain invalid throughout this cell, and the witness still has nonzero $f$. This covers dependent and repeated queries.
* At a leaf the answer is fixed. If in the span it already fails at the witness. Otherwise apply the signed count to this singleton with $`k=1`$. There is room because $`h\le\ell+2`$ and $`K\ge2`$.

This yields a real input with the chosen key, nonzero imbalance and an incorrect answer, proving (1). The argument allows the decoder tree to be selected by the entire key. It does not give it the sign of the imbalance. Taking logarithms gives (2), including the case $`K=0`$. For the integer consequence, $`(4/3)^5\gt4`$ gives $`2(t-3q-r)\le7\ell+8`$ whenever the size hypothesis of (1) holds. Otherwise $`t\le6q+23`$. In all cases

```math
2t\le 12q+2r+7\ell+46\le 7(2q+r+\ell)+46 .
```
