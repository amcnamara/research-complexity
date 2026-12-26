# Improved mass with exact small induced tournaments

**Candidate answer for locally uniform witnesses.** Use [the order-dependent rank extension](insertion.md) and [the mass proof](mass.md) at `1364ef00983c603e3b6993c044db6d13605d8f88`. In this note $`L=\log_2 n`$, $`K=\lceil L^2\rceil`$, $`\log_2 m=\Theta(L)`$, $`m\le n/L^{100}`$, and $`k=\lfloor\log_2(m+1)\rfloor-1`$. Thus $`b_i=2^{k-i+1}`$. Put $p=m/n$ and $`z=\log_2(1/p)`$.

There is a **single invariant real signed completion** of the marked laws through $k$ rows, of mass one, such that after source deletion and placement every induced tournament on at most $`b_2`$ labels has the uniform transitive marginal, and the peak over all actual triangle refinements satisfies
```math
-\log_2\Delta\ \ge\ kz+\tfrac12 k(k+1)-O(L\log L).
\qquad (45)
```
To express this local guarantee in terms of the first insertion width, use a declared budget $k'=k-1$ and terminal width $`b'_{k'}=2`$. Indeed $`b'_i=b_{i+1}`$, so our insertion rules include all these weaker prescriptions, initial support is sufficient, and the local size is $`b'_1=b_2`$. This is a change in the free coefficients compared with [the specific modification (24)](../ge-order-completions/scope.md). Local agreement on the indicated range holds even on observations without a small cover.

* For $`m=2^{k+1}-1`$ with $k+1$ nearest $L/2$, this is $`3L^2/8-O(L\log L)`$ at $m=\Theta(\sqrt n)$, with local size $(m+1)/4$. In particular the quarter obstruction does not follow just from local agreement, the gap insertion rules and rank support.
* Taking $`m=\lfloor n/L^{100}\rfloor`$ yields $`L^2/2-O(L\log L)`$ while retaining local agreement on at least $m/8$ labels. The resulting lower bound matches the leading coefficient of the reviewed unrestricted upper proof.

The exact range proved after deletion is $`b_2`$. We do not claim the whole larger range $`b_1`$ at the sharp threshold for budget $k$. Before deletion [equation (42)](mass.md#one-functional-on-all-comparisons) already gives that larger range. The unrestricted mass argument (40) does not require the additional correction below.

## Intersections with a source

Use the notation $\mu$ of (42) and $V$ for the block. For $v\in V$ write $`S_v`$ for its full source event and $`V'=V\setminus\{v\}`$. Consider a character $`\chi_F`$ on $V'$ incident to at most $`b_2`$ labels, with $\tau(F)\lt K$. We claim
```math
\mu(\chi_F S_v)=0.
\qquad (46)
```
Expand $`S_v`$ in products $`X_J`$ of signs on the pairs directed from $v$ to $J\subseteq V'$. For each $J$ the union graph has cover size at most $K$. Write $D$ for its selected minimum cover and $R$ for the labels incident to $F$.

* If $v\in D$, then $`D\setminus\{v\}\subseteq R`$, since any further vertex would be redundant in the cover. By [exact agreement after (41)](mass.md#exact-agreement-when-few-extra-labels-are-involved), the moment equals its value in $`\lambda_{\{v\}}`$. Here use $`C=\{v\}`$, with $`|R|\le b_2`$.
* If $v\notin D$, then $J\subseteq D$ and $`|J\setminus R|\le1`$. Otherwise replace those vertices by $v$ for a smaller cover. Every member of $D$ belongs to $R\cup J$. The whole observation and $v$ use at most $`b_2+2\le b_1`$ labels, so the same agreement with $C$ empty gives the ordinary order value under both markings.

Summing over $J$ proves (46) by rank support at $v$. The fact that the selected covers are minimum matters in this argument.

For the remaining characters, apply only [the correction (19)](extension.md#correcting-sources) at `cbefaaa15b58dc86122bf0bff533bd85f9973e2c`, replacing its threshold $k$ by $K$. For each $v$ and $F$ on $V'$ having no universal vertex and $\tau(F)\ge K$ add the following to the indicated moment,
```math
\eta_v(\chi_F X_{V'})=-2^{m-1}\mu(\chi_F S_v).
\qquad (47)
```
Keep all other entries unchanged and denote the resulting measure by $\mu'$. Each changed graph has exactly one universal vertex, has cover number greater than $K$ and spans the block. Each proper part in that star expansion has no universal vertex. Thus the corrections are simultaneous, preserve all prescribed moments and all local laws through $`b_1`$, and annihilate the indicated intersections. They also do not affect (46) since its entire expansion uses graphs of cover number at most $K$.

For any local character on at most $`b_2`$ labels, intersection with a source at $v$ reduces, up to sign, to $`\chi_F S_v`$ with $F$ as above on at most $`b_2`$ labels of $V'$. It has no universal vertex there since there is an isolated vertex and $m\ge7$. By (46) or (47) the intersection vanishes. Disjointness of sources leaves all these local marginals unchanged through deletion.

## Corrected peak

For every block subcube $W$ the [full-row estimate (20)–(21)](extension.md#paying-for-a-full-row) gives
```math
|\eta_v(W)|\le 2\,2^{s(W)}
\qquad\text{for large }n,
```
where $s(W)$ counts labels with a required win. We spell out why that proof applies with a cutoff beyond the consistent row marginals.

1. Use $H=\mu-O$ of (42). The changed moments use a full row, so $`2^{m-1}`$ cancels in the fair coin expansion of $W$. The $O$ part is bounded by one. For $H$ the two conditions $\tau(F)\ge K$ and $`\tau(F\cup\text{pairs of }X_J)\le K`$ force $`|J|\le K`$. In the upper-cover scan use **exactly the same deterministic rule** as in (42), even for deterministic positive pairs imposed by $J$ and by inclusion-exclusion. This fixes the actual selected marking for every remaining choice. The second scan merely filters $F$ on the same coins. There is no appeal to agreement between different large covers.
2. Estimate every fixed order contribution by (37), at most $`2^K`$ per choice of steps. Forcing $a$ universal vertices off the row costs $`2^{-a(m-1)+a(a+1)/2}`$ and at most $a$ extra flips in the profile of each ordinary unmarked vertex. Exactly as in (21), after paying for the $J$ expansion this leaves an upper bound on the $H$ part of
```math
2^{s(W)}(K+1)^2 m^{2K} 2^{O(K^2+K\log K)}(3/4)^m
=o(1)\,2^{s(W)}.
```
Here $m$ grows exponentially in $L$ while $K$ is polynomial in $L$. This proves the asserted correction estimate.

For the notation of (43), the corrections have **zero** contribution when the supplied cover has size $a\le K$. For $a\gt K$ use $s(W)\le a+j$ and pay at most another $`2m\,2^{a+j}`$. Thus an overall factor $1+2m$ suffices for the second branch of (43).

For a triangle refinement with $a\le k$ the response before deletion is exactly zero by the prescribed row observations. Repeat [the placement argument](mass.md#random-leaders-and-source-deletion) using this additional fact. Write $`B_K=(32(K+1))^{20}`$. In the first branch sum only $a\ge k$ and bound
```math
(4pB_K)^a\le (16pB_K)^k(1/4)^a .
```
This is valid for large $n$. Sum using the same binomial estimate there. The second branch is unchanged apart from its extra factor. After deletion the peak is at most
```math
(n+1)\left((16pB_K)^k (2K)^k 2^{-k(k+1)/2}+(1+2m)2^{-K}\right).
\qquad (48)
```
The logarithmic overheads are $O(L\log L)$ and $`kz+k(k+1)/2\le L^2/2+O(L)`$, proving (45). Uniformly relabeling the completed block before deletion preserves every covered observation, commutes with deletion, and has the same bound. The transitive tail is uniformly ordered independently of the signed block. After uniform placement each local marginal is supported on transitive orders as a signed marginal, invariant, and of mass one, hence uniform. Full sources can only occur internally, so deleting before or after placement agrees.
