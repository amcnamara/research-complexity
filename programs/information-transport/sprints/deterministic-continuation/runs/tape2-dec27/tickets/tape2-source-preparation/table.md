# Short descriptions for the graph after restricting its witnesses

This is the combinatorial part of the positive result. In the [earlier graph](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/strips.md) there were far too many shifts to distribute from a single source on the tape. The following construction reduces the size of the description to $`Q^{9/16}`$ times a polynomial in $n$. Each site needs only one such description and its own address. We will use the same description at **all** physical copies of the graph.

## Statement

Keep $`q,Q,m,K,p,b`$ as in [the cost calculation](cost.md#what-would-suffice). Set

```math
J=2^m,\quad R=J^2,\quad f=\lfloor19m/20\rfloor,\quad h=\lfloor5q/(2m)\rfloor,\quad
L=R^h,\quad L'=(R+J)^h,\quad M=KL,\quad M'=KL',\quad V_0=2^{\lfloor9q/16\rfloor}.
```

Use $K$ ordered blocks of $L$ sites on the left and $K$ ordered blocks of $`L'`$ sites on the right. Between each pair of blocks put an increasing injection of all left sites into right sites. Its edges are labelled by the traversal $t$ equal to the right block number minus the left one modulo $K$, from zero. Hence in traversal $t$ every left site gets one edge and every right site gets at most one. We have $`M\le Q^6`$, $`M\ge Q^5`$ eventually and $`M'/M=(1+1/J)^h=1+o(1)`$. In particular $M$ is a power of two.

For all sufficiently large $q$, there is a fixed formula taking a binary string of length

```math
\lambda=8q h\,2^{b-1} V_0 = O(Q^{9/16}\,\mathrm{poly}(n))
```

to these injections, such that all but a fraction $`2^{-\Omega(q^2)}`$ of the strings give the following property.

> No nonempty set of edges with at most $`V_0`$ incident sites has degree greater than $p$ at **every** incident site.

Every string, including all failures, gives valid injections. One can evaluate a single requested image or invert at a right site with a possible missing value, without materializing the whole table. No claim that a prescribed constant string has the property is needed.

## Ordered lifts and a bounded amount of independence

Begin with the complete graph between the two block sets. Each step replaces a parent edge by the matching from digit $i$ at its left endpoint to digit $i+s$ at its right endpoint, for $`0\le i\lt R`$ and a shift $`0\le s\lt J`$. The two digit alphabets have sizes $R$ and $R+J$. No wrap occurs. This preserves strict order between the descendants of every block pair. Descendants of any individual edge are matched at every later level. Graphs stay simple.

At depth $j$, starting at zero, the parent edges have unique names consisting of a block pair and the $j$ preceding left digits. This is independent of past shifts. There are at most $`K^2 L\le Q^7`$ such names. Inject them into the field of size $`2^{8q}`$ by binary indexing. In the following experiment take the description uniformly. Use disjoint portions at the $h$ depths. At each depth use $`k_0=2^{b-1}V_0`$ successive field elements from the description as coefficients of a polynomial of degree less than $`k_0`$. Use the low $m$ bits of its value at a parent name as the shift there. The representation is in a fixed polynomial basis.

Conditional on the past, any at most $`k_0`$ different parent shifts are independent and uniform. For $`k\le k_0`$ evaluations, fix all but the first $k$ coefficients and apply the invertible Vandermonde matrix on the chosen points. Taking low bits preserves the independence. This is the elementary polynomial construction of limited independence. There is no independence requirement between uses of the same graph in the readers.

## Counting small sets

Here are the details of the changes to the [one-step estimate](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/strips.md#a-numerical-bound-that-survives-one-step). On both sides allow each parent to assign its children arbitrary integer costs in $`[0,f]`$, with at most $`2^t`$ children of each cost $`t\lt f`$. No limit is imposed on the number at $f$. Initialize the rank of each edge to $q$. When endpoint costs of its child are $`t,u`$, set

```math
r'=\max\{b,r+1-f+\min(f,t+u)\}. \qquad (5)
```

Inductively, for **every** allowed past assignment and every vertex set of size $`v\le V_0`$, require at most $`2^k v`$ internal edges of rank at most $k$. Take thresholds $`b\le k\le q+h`$ since all ranks are in that range. The initial property follows from $`K\le Q`$.

Fix a depth whose property holds and the entire previous graph. Fix a set of $`v\ge1`$ parents, a threshold $k$, an extendible history on their paths and the current child costs there. A parent edge inside this set is eligible if some child has rank at most $k$. It suffices that all these tests have at most $`2^k v`$ eligible parents. For a proposed child set, let $`z_x`$ count its children at $x$. Each eligible parent edge $xy$ contributes at most $`\min(z_x,z_y)`$ edges. Sum the tests on the parent sets where $`z_x\ge i`$ over positive integers $i$. The total upper bound is $`2^k`$ times the child set size, and every parent set tested has size at most $`V_0`$.

Old ranks at most $k-1$ account for at most $`T=2^{k-1}v`$ parents. Let $Y$ count additional eligible parents. For such an edge a witnessing pair must have $`t+u\lt f`$ and old rank at most $k-1+f-t-u$. At most $`2^{k-1+f-t-u}v`$ parents satisfy the latter bound, with at most $`2^{t+u}`$ candidate pairs on each. Each pair occurs for at most one of the $J$ shifts. Thus

```math
\mathbb E Y\le \eta T,\qquad \eta=(f+1)^2\,2^{f-m}.
```

A separate indicator occurs for each parent edge. Given this fixed test, each depends only on its own shift. The full tail at $T$ may require many more than $`k_0`$ independent variables. Instead set $`z=2^{b-1}v\le\min(k_0,T)`$. The expectation of $`\binom{Y}{z}`$ is a sum of products of $z$ individual probabilities, hence at most $`(\eta T)^z/z!`$. Since $`\binom{T}{z}\ge (T/z)^z`$ and $`z!\ge(z/e)^z`$,

```math
\Pr[Y\ge T]\le (e\eta)^z\le 2^{-mz/40}
             \le 2^{-vq\sqrt m/80} . \qquad (6)
```

The second inequality holds for large $m$ because $`m-f\ge m/20`$. No joint independence of the tests is used.

For fixed $v$ there are at most $`2^{O(vq)}`$ tests. The vertices come from at most $`3Q^6`$ names. For old costs specify only the $h$ or fewer costs on each named path, at most $`O(h\log(f+1))=o(q)`$ bits per vertex. All old ranks within the specified set then follow from the fixed graph. Only extendible choices enter the union bound. The current lists at a vertex are specified by the fewer than $`2^f`$ exceptional children of cost below $f$, taking $`O(m2^f)=o(q)`$ bits. Include the threshold as well.

For $`v\lt2^{b-1}`$ the bad event in (6) is impossible, since there are at most $`v^2`$ parent edges. Sum (6) times the test count from $`v\ge2^{b-1}\ge q/(2\sqrt m)`$ onward. This is a geometric upper bound of order $`2^{-\Omega(q^2)}`$ for failure of the next property. A union bound over the $h$ first-failure possibilities proves the same error for all steps. In particular the final choice of costs can depend on the whole graph.

## What this guarantees at depth $h$

Suppose there is a violation of the stated property. Retain $p+1$ incident edges at each used site and take the union. This keeps all used degrees above $p$, while the new edge count $W$ and site count $`v_*`$ satisfy

```math
1\le W\le (p+1)V_0,\qquad v_*\le V_0,\qquad
2\log_2 W\le(9/8)q+O(\log q).
```

For each used endpoint path assign a positive-count child cost $`\min(f,\lceil\log_2(w_x/w_y)\rceil)`$ where $`w_x,w_y`$ are the numbers of selected final edges descending on that side through the parent and child. Give all other children cost $f$. The quotas hold by summing the child counts. Along either endpoint path the cost sum is at most $`\log_2 W+h`$.

At each level, at most $`2^b v_*`$ selected final edges have an ancestor at rank $b$. In fact count distinct used final sites under each ancestor, and apply the minimum-count argument for matched descendants as above at threshold $b$. Every ancestor level set used here has at most $`v_*`$ elements. Summing (5) with a charge of $f$ at each new rank $b$ gives, as in [the pinned telescoping argument](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/strips.md#why-a-small-dense-set-cannot-survive),

```math
0\le W(q+3h-fh+2\log_2 W)+fh\,2^b v_* .
```

Indeed each path step increases rank by at most $`1-f+t+u+f\,{\bf1}_{r'=b}`$, and final ranks are nonnegative. Now $`fh/q\to19/8`$ and $`h/q\to0`$. The coefficient of $W$ divided by $q$ is at most $`1+9/8-19/8+o(1)=-1/4+o(1)`$. Eventually use $-1/6$ and $`fh\le(5/2)q`$. This yields $`W\le15\cdot2^b v_*`$, contradicting $`2W\ge(p+1)v_*`$.

## Local computation

For a left site evaluate the $h$ shifts along its path for the indicated block pair, adding the shift at each digit. For a right site, the traversal fixes the left block. Having recovered the left prefix, evaluate the next shift at that prefix. Subtract from the next right digit. A result outside $`[0,R)`$ means a missing row. This computes exactly the mask bit for that traversal. Neither inversion nor the order of the sweep requires a search over sites.

All arithmetic for a single Horner step uses polynomially many cells and steps in $n$. Even copying the register from the polynomial's start to the next coefficient and back each time gives $`O((1+\lambda)^2\,\mathrm{poly}(n))`$ head steps per traversal and site including the $h$ levels. A local scan can instead move the short register along the description. This is a bound for each site after the description has been brought there. Copying it to all sites and the source of the description must still be charged.
