# Changing the decoded tag preserves the linear row bound

**Decision.** For $t$ sites, give each pointer at most $q$ extra block rows and each decoder at most $r$. All three calls at a label get the residual of that label's fixed tag. The decoder may output **any** valid tag. With arbitrary finite graph size and exact deterministic choices,

```math
\begin{aligned}
\text{every such graph satisfies}\quad &t\le 4q+2r+5,\\[0pt]
\text{a graph exists whenever}\quad &t\le 2q+r .
\end{aligned}
```

In particular $`q+r\ge\lceil(t-5)/4\rceil`$. The first bound holds even with $`2q+r`$ replaced in $`t\le 2(2q+r)+5`$ by the maximum number of distinct rows used jointly by the two pointers testing an incidence and the decoder at the reporting end. The constants leave a gap.

## Model

Use the [same input and relation](../ge-parity/proof.md) as for [mutually checked pointers](../ge-parity-pointers/proof.md). Take $`t\ge1`$, $`m=2+6(t-1)`$ and $`N=tm`$. Input row $i$ consists of a two-bit target $`b_i`$ and the off-diagonal two-by-three binary blocks $`B_{ij}`$ for that row. Set $`B_{ii}=0`$. A tag $w$ has three bits at each of the $t$ sites. Residuals use binary arithmetic.

```math
R(w)=b+Bw,\qquad
V_w=[\forall i,\ (w_i\ne0)\Longleftrightarrow(R_i(w)=0)] .
```

The [parent parity identity](../ge-parity/proof.md) gives an odd number of valid tags on each input. Only the existence comparison below needs that fact.

Give each of $L$ vertex labels a fixed observation tag, possibly repeated. Each successor and predecessor separately sees its own tag's $`2t`$ residual bits and adaptively probes at most $q$ rows of $B$. Each probe returns $`m-2`$ bits and also determines that row's target using the residual. Each pointer names a label or null. Retain just the mutually chosen edges. The distinguished vertex has no predecessor and is always a proper source. Its successor has the same budget.

Every proper sink and every additional proper source must decode correctly. Each label has a deterministic decoder with its own residual and up to $r$ adaptive row probes. It receives no other input-dependent information, including which kind of endpoint it is or any neighbor's observations. It may return any $`3t`$-bit tag $d$ satisfying $`V_d=1`$. Give the decoder arbitrary answers off its required domain, completing unused tree branches within budget. There is no correctness condition at isolated or balanced labels. All trees may depend on their label and be nonuniform. Label storage, the table and output lengths are accounted for separately.

## The quantity supported on correct answers

Use $`E_{uv}`$ for the indicator of a retained edge from $u$ to $v$. Write $`d_v`$ for the decoder at $v$. For each nondistinguished label and possible answer form the integer function

```math
f_{v,d}=[d_v=d]\,\sum_u (E_{uv}-E_{vu}).
```

There are two essential facts.

* On each input $`\sum_{v\ne *,d} f_{v,d}=1`$. This uses direction. Across **all** vertices every edge cancels and the distinguished source contributes $`-1`$. Extra sources contribute negatively.
* If $`f_{v,d}\ne0`$ then $`V_d=1`$. This holds for the **sum of incidences** at $v$. A balanced vertex may have both incidences present and decode incorrectly.

Fix $v,d$ and write $`f=f_{v,d}`$ and $w$ for the observation tag at $v$. Distribute the signed difference and refine each occurrence according to the union $S$ of rows probed by the relevant successor, predecessor and decoder. Each summand $g$ now depends only on $`R(w),R(z)`$ and the rows in $S$, where $z$ is the neighbor's tag and $`|S|\le s=2q+r`$. Indeed, preserving these observations on a matching input preserves all three paths, hence also $S$. Applying the same argument starting from either input proves stability of the indicator including the zero case. One may delete identically zero summands.

Importantly, a summand need not imply $`V_d`$. Adding the residual of $d$ to its observations would introduce a third tag. Values at three points can determine a fourth by affine dependence.

## Two groups of rows

Assume $`t\ge2s+6`$. Choose disjoint groups $A,C$ of at least $`s+3`$ rows each. Use the [previous integer test](../ge-parity-pointers/proof.md) at `2d5303e13f3f5bf29178b7eef907edaa4f6b185e`. In residual order $00,01,10,11$ let

```math
\begin{aligned}
h_0&=(-3,1,1,1),\qquad h_a=(1,-1,0,0)\quad(a\ne0),\\[0pt]
H_J(u)&=\prod_{i\in J}h_{u_i}(R_i(u)),\\[0pt]
D&=2-\sum_u H_A(u)-\sum_u H_C(u)
               +\sum_{u\ne y} H_A(u)H_C(y).
\end{aligned}
```

Pairs are ordered, over the entire tag alphabet. Each row has mean zero over the target and equals one on all its permitted values. The row groups are independent under the uniform input distribution, so $`\sum_x D(x)=2^{N+1}`$.

**Mixed moments.** For any distinct tags $u,y$ both different from $w$, and any integer function $K$ of $`R(w)`$ alone,

```math
\sum_x H_A(u)H_C(y)\,K(R(w))\,f=0 .
```

To see this, expand $f$ into the summands $g$. For a given summand at least one of $u,y$ lies outside $`\{w,z\}`$. Suppose it is $u$. Choose a site where $u$ differs from $w$ and one where it differs from $z$. Among the at least three rows of $`A\setminus S`$ take $i$ avoiding both sites. The punctured word $`u_{-i}`$ differs from both observed punctures. In row $i$ the residual is a uniform affine function of a punctured word. At any three distinct binary points its values are independent and uniform, since two distinct nonzero difference vectors are independent. Repeated observed punctures impose only one value. Thus even conditioning on both observed residuals and every other input row, $`R_i(u)`$ is uniform. Averaging its contrast gives zero while all remaining factors stay fixed. For $y$ outside the two tags use $`C\setminus S`$ instead. Summing proves the identity, including the multiplier $K$.

**Transfer to a different answer.** On the support of $f$ both products at $d$ equal one. In $D$ the two single terms at $d$ cancel the constant and the ordered pairs containing $d$ cancel the other single terms. Therefore, pointwise on every input,

```math
Df=\sum_{\substack{u\ne y\\u,y\ne d}} H_A(u)H_C(y) f .
```

For a pair avoiding $w$ its total is zero by the mixed moment with $`K=1`$. For a pair with $`u=w`$, one has $`w\ne d`$ and $`y\notin\{w,d\}`$. Use the pointwise identity

```math
H_A(w)H_C(y) f
   =H_A(d)H_C(y)\,\underbrace{H_A(w)}_{K(R(w))}\,f .
```

The right side sums to zero by the mixed moment at $`d,y`$. For $`y=w`$ use $`H_C(d)`$ in the same way. If $`d=w`$ neither exceptional case occurs. The insertion is justified **before** expanding into signed terms. The extra multiplier uses the shared observation at the reporting vertex for free.

Thus $`\sum_x Df_{v,d}=0`$ for every label and answer. Summing gives $`\sum_x D=0`$, a contradiction. This proves the lower bound independently of the number of labels, the number of transcripts or the complexity of the decoder's computation.

## A decoder can genuinely change the answer

Here is a component using zero extra rows at $`t=2`$. It tests the issue with treating individual edges as certificates. Give three vertices $U,W,Y$ tags $`(0,001),(0,000),(0,010)`$ respectively. The second residual is the same at all three vertices. When that residual is zero and the first residual at $W$ is zero, $W$ names $U$ as predecessor and $Y$ as successor. Otherwise it names neither. Let $U$ point forward to $W$ and $Y$ point back to $W$ precisely when the first bit of their own first residual is one and their second residual is zero. Leave the other pointers null.

The outside vertices report their own tags. Each is valid whenever its edge is present. At $W$ use the answer $`d=(0,011)`$. If exactly one edge is present, the two outside first residuals differ in their first bit. By the affine identity $`R(d)=R(U)+R(W)+R(Y)`$ with vertex names denoting their tags, $`R_1(d)\ne0`$ and $`R_2(d)=0`$. This makes $d$ valid. The tag of $W$ itself is invalid whenever active. If both edges are present, the outside residuals can coincide, giving $`R_1(d)=0`$ and an invalid decoded answer at a balanced vertex. Such prescribed first residuals extend affinely at the three distinct punctures. This component can be appended disjointly to a graph with a proper distinguished source. It tests both signs of the required output.

## Existence comparison with separate budgets

Suppose $`2q+r\ge t`$. Split the rows, including their targets, into consecutive parts $a,b',c$ of lengths $`i=\min(q,t)`$, $`j=\min(q,t-i)`$ and $`t-i-j\le r`$. Fix a valid tag table $`F(a,b',c)`$ by oddness. Use the all-zero observation tag everywhere. There is a source, a middle vertex $`M_p`$ for each possible first part, and a terminal $`T_{p,h}`$ for each possible pair of first and second parts.

* The distinguished source names $`M_a`$. The predecessor of $`M_p`$ is the source exactly if $`p=a`$, and null otherwise.
* The successor of $`M_p`$ is $`T_{p,b'}`$. The terminal $`T_{p,h}`$ names $`M_p`$ as predecessor exactly if $`p=a`$, and null otherwise. Terminal successors are null.
* A terminal reads only the last part and returns $`F(p,h,c)`$.

The predecessor tests use only the first part, and the middle successor uses only the second. Every wrong first part is rejected at both steps. Only the two edges on $`*\to M_a\to T_{a,b'}`$ remain. The sole reporting vertex returns a valid answer, including when some parts are empty. This uses

```math
L=1+2^{im}+2^{(i+j)m}
```

labels and permits an arbitrary table of $`3t\,2^N`$ bits. A pointer result uses $`\lceil\log_2(L+1)\rceil`$ bits and a decoded answer uses $`3t`$ bits. For $`r=0`$ the [previous construction](../ge-parity-pointers/proof.md) can reduce the number of labels by using a tag instead of the second part. For $`q=0,r=t`$ even one fixed edge suffices using the full table. These are nonuniform existence comparisons. They supply no efficient method to obtain a table.
