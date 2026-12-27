# Count short prefixes even when paths can give inconsistent replies

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate lower bound · [Exact scan](upper.md) · [Read-once parent](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md)

## Result

Let $`n\ge2`$, $`D=n^2`$, $`h=2^n`$. On all $n$-bit addresses $`x,i`$ and arbitrary $h$-bit tables $V$, output $`[x=i]V_i`$ with probability at least $`2/3`$ for each input fixed before the public coins. Each path reads every table wire once and both addresses in full, using exactly $D$ individual address reads with repetitions allowed. One wire is queried per layer. The layer and transition descriptions are free. Width $W$ is the maximum number of states including all control, over layers and seeds.

With $`u=1+\ln n`$, the following finite lower bound holds.

```math
W\ge 1+\frac{n\ln 2-\ln(180n^4)-n/u}{\ln(nu)}.
\qquad (1)
```

Consequently the minimum width is $`(1+o(1))n/\log_2 n`$ both with public coins and for deterministic exact computation. Indeed $`\ln(nu)=\ln n+O(\ln\ln n)`$, the numerator in (1) is $`n\ln 2-o(n)`$ and the [deterministic upper bound](upper.md#bound-and-layout) matches.

The lower bound uses only average success $`2/3`$ on a uniform diagonal address $`a=x=i`$ and an independent uniform table. It suffices that on those inputs each seed uses **at most** $D$ address probes. Any fixed finite number of layers is allowed. With the seed and table fixed, non-address steps must be deterministic, and all steps must advance exactly one layer. No quota on inconsistent sequences of replies is needed.

## Why a restriction alone is insufficient

At $`n=3`$, read the high bit of $x$. On zero reread that wire and on one read $`V_0`$. Ignore the second reply and merge. Read the high bit again. On zero read $`V_0`$ and on one reread the high bit. Retain the third reply and the value of $`V_0`$ if needed. Every real input has now used three address reads and one table read. Finish with the other five address wires, one extra reread and the seven remaining cells. With sufficient states the answers are exact, since $`V_0`$ can only matter when the high bit of $x$ is zero.

After fixing $V$, the union of paths actually taken can first follow the zero branch and then take the one branch at the merge. This graph path uses **ten** address reads and misses the first table wire. Each of its edges occurs on some input. The same example works if only diagonal inputs supply paths. Thus bounding the longest path in this graph by nine would fail.

## A spanning tree for counting

Fix one seed and table, and retain the union of the runs over all diagonal addresses. Each vertex records its layer and state. Mark address tests. All other nonterminal vertices have a unique outgoing edge, since the table is fixed. Paths in the graph can mix incompatible histories.

Give each edge cost one if it leaves a marked vertex and zero otherwise. Define $`d(v)`$ to be the least cost of a graph path from the source to $v$. For every vertex except the source choose a minimum-cost incoming edge, meaning an edge $`z\to v`$ with

```math
d(v)=d(z)+[z\text{ is marked}].
\qquad (2)
```

There is always such an edge by taking the last edge of a shortest path. Since layers decrease along predecessor pointers, the selected edges form a spanning tree and every tree prefix ending at $v$ costs exactly $`d(v)`$.

Each $v$ lies on a real run of cost at most $D$. Its prefix up to and **including** the test at $v$, if any, witnesses

```math
d(v)+[v\text{ is marked}]\le D.
```

Even a vertex that loses both children in the spanning tree is therefore charged correctly. We use the tree for a count only. Its paths can still be inconsistent.

Put

```math
L(D,W)=\sum_{j=0}^{W-1}\binom{D}{j},\qquad K=D L(D,W).
\qquad (3)
```

There are at most $`L(D,W)`$ leaves. At the first split, both subtrees have budget at most $`D-1`$. The subtree ending earlier has width at most $`W-1`$, because the other subtree occupies at least one state in every layer up to that time. Ties are harmless. Induct on height using $`L(D-1,W-1)+L(D-1,W)=L(D,W)`$ and the single-leaf case for chains. Every mark belongs to a leaf path containing at most $D$ marks. Hence there are at most $K$ marked vertices, just as in the [parent count](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#a-width-bound-after-fixing-the-table).

## Return to all real edges

Number these marked vertices and pad to $K$ slots. Restore every transition used by real runs. Bypass deterministic stretches to the next address test or one of the two output bits. Record the initial destination and, for each test, the coordinate in the common address and both reply destinations. Fill unused slots and replies arbitrarily. This yields at most

```math
M=(K+2)\bigl(n(K+2)^2\bigr)^K
\qquad (4)
```

reports. The decoder knows the common address and follows the indicated replies for at most $D$ tests, using a default output if necessary on invalid codes. By induction the real query follows the original run, including all repeats, until its terminal answer. Only the edges of that real run matter for replay. A shortest-path tree used as a decoder could lose needed replies.

For completeness, give a fixed report's prediction vector score $Z$ equal to agreements minus disagreements with $V$ over all $h$ addresses. For a fixed vector the moment $`\mathbb E_V e^{Z/3}=(\cosh(1/3))^h\le e^{h/18}`$ by independent fair bits and the power series for the exponential. For the report selected after seeing $V$ write the score as $`Z_*`$. Jensen's inequality and summing over all reports give, at each seed,

```math
\mathbb E_V Z_*/3\le\ln \mathbb E_V e^{Z_*/3}
\le \ln M+h/18.
```

Average over seeds, with the **same** uniform input distribution. Since the mean score is at least $`h/3`$, we obtain $`h\le18\ln M`$. This is the [parent random access estimate](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#random-access-with-error).

## Extracting the leading constant

Since $`1\le K\le D2^D\le2^{2D}`$, we have $`K+2\le2^{3D}`$. In particular $`\ln M\le\log_2 M\le3D+7DK\le10DK`$. Thus

```math
2^n\le180 n^4 L(n^2,W).
\qquad (5)
```

For every $`q\gt1`$ the binomial theorem gives

```math
L(D,W)\le q^{W-1}(1+1/q)^D\le q^{W-1}e^{D/q}.
```

Take $`q=nu`$ and apply natural logs to (5). Since $`D/q=n/u`$, this yields (1). Keeping the binomial sum rather than bounding it by a power of $D$ is what recovers the leading constant.
