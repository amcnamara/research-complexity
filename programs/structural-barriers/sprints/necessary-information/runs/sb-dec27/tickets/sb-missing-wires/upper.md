# Two ways to finish a partially read table

[REDESIGN](../../../../../../OBLIGATIONS.md) · [Gate compiler](diagrams.py) · [Merge and omission controls](merges.py)

For $`h=2^n`$, $`n\ge1`$ and $`0\le s\lt h`$, put

```math
u=\lfloor\log_2(s+1)\rfloor,\quad B=2^u,\quad m=n-u,\quad
b=\min\{j\ge0:n\le 2^j\max(1,m)\}.
```

Both constructions compute $`[x=i]V_i`$ for two $n$-bit addresses and an arbitrary $h$-bit table. All paths query each address wire once and query distinct table cells, at least $h-s$ of them. We count every gate, including terminals and control for invalid guesses, on the worst seed. The programs are acyclic and need no clock, extra state or table-run bound.

## Exact construction

Read corresponding address bits in pairs, retaining the prefix of $i$ and one agreement flag. Read $`V_i`$, conjoin it with agreement and keep the answer. Omit the rest of the aligned block of $B$ cells containing $i$. This leaves $`B-1\le s`$ omissions.

Start the [sibling scan](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/upper.md) at block size $B$. At size $a$, retain $`\lfloor i/a\rfloor`$ and the answer. Read the whole sibling block in increasing order, ignoring replies, and halve the retained block number rounding down. All cells in the enlarged block have now been read or deliberately omitted. No later step touches that block again. Double $a$ until the whole table has been covered. This requires $m$ stages, possibly zero.

There are at most $6(h-1)$ address gates by summing the two possible flags and the prefix counts, then $2h$ target gates. Each stage uses $`2(h/a)a=2h`$ gates. Two terminals give

```math
N_{\rm ex}\le(8+2m)h-4 .
\qquad (1)
```

At $s=h-1$ this reads just the target. At $s=0$ it completes the whole table.

## Public coins

For $m=0$ or $`b\lt8`$ use (1). Otherwise set

```math
q=\lfloor b/4\rfloor,\qquad R=2^q,\qquad
T=qR,\qquad p=\lceil m/q\rceil,\qquad c=pqT .
\qquad (2)
```

We will use $p$ groups of $T$ consecutive chunks of $q$ bits each in $x$. The groups occupy only $c$ bits. Indeed $`q\ge2`$, $`p\le m`$, $`q\le2^q`$, $`3q\le b-2`$ and $`2^{b-1}m\lt n`$. Hence

```math
c\le m q^2 2^q\le m2^{3q}\le m2^{b-2}\lt n/2.
\qquad (3)
```

In each group classify an address by the first all-zero chunk, using a final class if all chunks fail. Order the classes by that position, with failure last. Repeating in disjoint groups defines a tree of buckets of table indices. The root is the entire table. In any parent the unused chunks are still free. Child number $j$ from one to $T$ has fraction $`(1-1/R)^{j-1}/R`$. The last fraction is $`(1-1/R)^T\le e^{-q}\le 2^{-q}`$. Thus **every** leaf has size at most $`h2^{-pq}\le h2^{-m}=B`$. Each leaf is nonempty, and there are at most $`2^c`$ leaves.

Choose two independent uniform parity checks on $n$ bits using the public seed. Keep their two accumulated values, initialized to zero, and update them with each actual address reply in both words. At the end they are the checks on the bitwise difference of the two addresses. These two bits multiply the relevant gate counts by four.

### Reading the buckets

Process $x$ group by group. Test chunks in order, reading all $q$ bits even on early failure. If a chunk fails, immediately read and discard **all cells in its child bucket** and continue to the next chunk. If it succeeds, read the rest of the group for the checks, enter that child and proceed to the next group. After all failures, enter the last child. No cells of the chosen child have been read on entry. Exactly the earlier siblings at each ancestor have been discarded. In particular, on reaching a leaf, precisely the preceding leaves in tree order have been read.

Finish the remaining bits of $x$ for the checks. Now read all bits of $i$ in the same position order using a binary prefix tree of the selected leaf. If a child is absent, redirect that edge to the existing child. Update the checks with the **true** bit, even when redirected. This always gives a representative $j$ in the selected leaf. If $i=x$ then $j=i$. Read $`V_j`$ and retain its conjunction with both checks being zero. Finish by reading every cell in the later leaves in order, ignoring replies. All later-leaf scans share one chain per saved answer, entered at the appropriate cell. The terminal returns that answer.

On every input and seed only the other cells of the chosen leaf are omitted. Equality gives the correct answer surely. For any fixed unequal pair each parity check is fair by conditioning on all coefficients except one at a differing position. Independence makes the false-positive probability at most $1/4$, giving success at least $3/4$. No randomness in the input or the table is needed.

### Size on each seed

* At one stage all rejected-child chains together use at most $4h$ gates. The children are disjoint across the entire stage. A chain resumes at a fixed next test or enters the last child.
* The tree has no unary internal nodes, hence fewer than twice as many nodes as leaves. The tests need at most eight gates per chunk bit including the running zero test and both checks. The cost of finishing a group on success is at most $4n$ per child. The remaining $x$ bits cost at most $4n$ per leaf. These costs total $`O(n2^c)=O(h)`$ by (3).
* Across all $i$ trees the first $c$ bits require at most $`2^c(2^c-1)\le h`$ gates before the factor four. Each allowed prefix then admits every suffix, so all remaining internal gates together cost at most another $h$ before that factor. The target gates cost at most $4h$. Later-leaf chains and outputs use at most $2h+2$ gates.

Since $`q\ge b/8`$, this gives the uniform upper bound

```math
N_{\rm pub}=O\!\left(h\left(1+\frac m{1+b}\right)\right).
\qquad (4)
```

This is smaller by an unbounded factor than (1) in some regimes. For instance, take an integer $`t\ge2`$, $`n=2^{4t}`$ and $`s=2^{n-t}-1`$. Then $m=t$ and $`b=\lceil4t-\log_2 t\rceil\ge3t`$. The public program has $O(h)$ gates while the proposed common order grows as $`h(1+t)`$.

## Adverse cases

The [small graphs](merges.py) use $n=2$ and $s=1$. All four address reads come first. On equal addresses zero and one the exact table orders are respectively $`(0,2,3)`$ and $`(1,0,2,3)`$. On the zero table they meet at the same gate for cell two after different numbers of queries. For index two use $`(2,1,3)`$. On the zero table this also meets the index-zero path before cell three at equal depth with different pasts. An argument assigning a unique previous set or query depth to each gate would fail both controls.

On unequal addresses this exact graph skips the target. A second graph skips it on **every** input and answers zero. Give the first graph two of three equiprobable seeds and the second the remaining seed. The worst input succeeds on exactly two seeds. The path of the second graph is unchanged under a target flip. Its union of possible pasts can still acquire the omitted target at a merge. The tests distinguish this from an omission left outside every selected segment.
