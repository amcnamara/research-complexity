# Two lower bounds and a decoding restriction

Use the [exact private model and notation](upper.md), including the fixed budget $`0\le p\le b\sqrt R`$. These tests isolate the dependence on the word length $b$. The reader learns no supplier bits except through the report. In every lower argument we fix one first message before comparing reports.

## Ordinary indexing

Take integers $`t,h\ge1`$ with $`th\le R`$. Use the [opening table family](../../../../../../BASELINE.md#a-family-attaining-the-scale) from `1c13d1b9d550debd9ff2a4080578a3061b70d837`, allowing also one row or one symbol. The supplier holds $`x\in[h]^t`$. The observer has $`(u,V)`$ where $`u\in[t]`$ and the $h$ entries of $V$ are arbitrary $b$-bit words. With $`z=(v,i,j)\in[t]\times[h]\times[b]`$ require $`x_v=i`$ and $u=v$. Return bit $j$ of $`V_i`$. The two codes are empty and $`V_{x_u}`$. Triangular length is at most $th$ since two diagonal pairs in a list cannot repeat the question's $`(v,i)`$.

For a first-message class $F$, let $`I_{F,u}=\{x_u:x\in F\}`$. Some projection has size at least $`h2^{-p/t}`$. Indeed, each class has size at most the product of its projection sizes and there are at most $`2^p`$ classes. With this class and row fixed the reports must distinguish all assignments of words on these indices. A changed bit gives a common legal question with opposite answers. Therefore

```math
q\ge bh2^{-p/t}.
```

For $p=0$ use $t=1$, $h=R$. This achieves $`W(R,b,0)=bR`$ by the zero-message upper bound. For $`p+1\le R`$ use $`t=p+1`$ and $`h=\lfloor R/t\rfloor`$. For $`p+1\gt R`$ one index already forces $b$ bits. In all cases

```math
W(R,b,p)\ge \max\left\{b,\frac{bR}{4(p+1)}\right\}. \qquad (1)
```

This matches the proposed scale within a factor $4b$ and gives a uniform comparison when $b$ is bounded. For $p$ bounded the one-row choice gives $`q\ge bR2^{-p}`$ for arbitrary $b$.

## When the word can name a position

Here is an explicit regime with constants. Assume $`R\ge324`$ and $`b\ge12\lceil\log R\rceil`$. Take

```math
t=\lfloor 8p/b\rfloor+1,\qquad
D=\lfloor R/t\rfloor,\qquad d=D-1,\qquad
n=2^{\lfloor b/3\rfloor}.
```

We have $`t\le9\sqrt R`$ and $`D\ge2`$. Also $`n\ge d^2`$ and $`\log(n/d)\ge b/3-1-b/12\ge b/8`$.

Use the [excluded-position argument](../sb-cover/proof.md) at `334664b7673381040ed5daff4fd39aa21c23e341` with this new row count. The following checks include $d=1$. Take $`n^D`$ words of length $n$ on $`[n^2]`$ with at most $d$ agreements per distinct pair. A maximal such family covers the full word space by sets of words agreeing with a center at $D$ or more positions. Each set has at most $`\binom nD(n^2)^{n-D}`$ members, so there are at least $`(n^2)^D/\binom nD\ge n^D`$ centers.

Now $`x\in[n]^t`$, $`y=(u,V)`$ and $`z=(v,S,G)`$ with the two words among the centers, $`u,v\in[t]`$ and $`S\subseteq[n]`$ of size at most $d$. Require

```math
P(x,z)\iff x_v\notin S,\qquad
Q(y,z)\iff u=v\ \land\ \left(V=G\ \lor\ \forall i\notin S,\ V_i\ne G_i\right).
```

Return $`[V=G]`$. The supplier's separate message is empty. For the second cut send $`(x_u,V_{x_u})`$ in $`3\lfloor b/3\rfloor\le b`$ bits. The reader compares the indicated entries. In a triangular list, the pairs with a fixed $v$ use distinct symbols at that row, as each later exclusion set contains all earlier symbols there and omits its own. The last such set thus has room for at most $d$ prior ones. Summing gives $`\tau(P)\le tD\le R`$.

If every class projects to at most $d$ symbols in every row then $`n^t\le2^p d^t`$, impossible since $`t\log(n/d)\gt p`$. Fix a class and row with more than $d$ possible symbols. For distinct $V,W$ let $S$ be the set of agreements. Some supplier in the class avoids $S$ at that row. The common reader input $`(u,S,V)`$ forces opposite answers on the two observer inputs. All $`n^D`$ words require different reports. As $`D\ge R/(2t)`$, $`t\le8(p+b)/b`$ and $`\log n\ge b/4`$, this yields

```math
W(R,b,p)\ge D\log n\ge\frac{b^2R}{64(p+b)}. \qquad (2)
```

For $`R\lt324`$ the lower bound $b$ alone gives a factor 324 comparison. The choice of $n$ in this test limits its application for large $R$ and short, growing words.

## Why a collection of binary comparisons loses a factor

Suppose $`D_2(l,z)=g_z(l_{j(z)})`$ for a public position $`j(z)\in[b]`$ and unary Boolean maps $`g_z`$. The position can depend on the entire question. Add an index $`i\in[b]`$ to the observer's input. Restrict its promise to $`Q(y,z)\land i=j(z)`$ and use the single separate bit $`\beta(x,y)_i`$ with decoder $`g_z`$. The first separate cost is still zero, and $P$ is unchanged. For $`p\le\sqrt R`$ the [upper proof](upper.md) gives one first map and reports of at most $`150R/(p+1)`$ bits for this single task.

The observer can now concatenate the reports for all $b$ possible indices, using the **same** supplier message. The reader selects the indicated report. Thus this restriction permits

```math
q\le\frac{150bR}{p+1}.
```

Together with (1) this settles the restricted worst case for $`p\le\sqrt R`$. For example, at $`p=b\le\sqrt R`$ with $b$ growing, reading just one indicated bit cannot give the unrestricted target of order $bR$. The restriction concerns the supplied second-cut decoder. It leaves the chain decoder arbitrary.
