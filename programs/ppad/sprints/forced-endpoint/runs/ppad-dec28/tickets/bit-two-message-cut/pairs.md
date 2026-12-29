# When the successor holder speaks first

The first speaker has $p$ letters $`X_1,\ldots,X_p`$ of $n$ bits each. The replier has an index $`1\le i\le p`$, the actual prefix $`X_1,\ldots,X_{i-1}`$ and a list of at most $s$ pairs of bit positions in $[n]$. Both endpoints of every listed pair must have identical histories in this prefix. Ask whether **all** the listed pairs still agree in $`X_i`$. The prefix and the index are part of the replier's private data. The prefix condition restricts the pairs of inputs used for the lower bound. The first speaker receives no side information about $i$.

## Realization by mutual edges

Use [the clock and public controls](prints.md#model-and-shared-clock). Make the first bit the control for positive even times. Add $n$ data coordinates. Their successor rows, each reading one control name, write $`X_j`$ on entering time $`2j`$, and zero on entering odd times. Equivalently a row uses the subset of times $`2j-1`$ at which its letter bit is one. The predecessor rows similarly write $`X_j`$ at the tail of time $`2j`$ by reading the subset of head times $`2j+1`$ for $`j\lt i`$ having that bit set. They write zero otherwise. The prefix is known to the replier.

For each test $B$ of the head, allocate two bits $`u,v`$. On both maps the following rules use only the old state, with primes for the head.

```math
 S:\quad (u',v')=(u\land\neg v,0),
 \qquad P:\quad (u,v)=(B,u').
```

Here $B$ is the XOR of the two designated data bits. Pad the list to $s$ tests by using the XOR of two distinct zero pads. Add one more test $B$ reading the clock bit $`t_{2i+1}`$ at the head. These are all rows of locality at most two. In a mutual pair $`v=B\land\neg v`$. Thus $B$ must vanish and both sides' test bits must all be zero. Conversely zeros work when $B$ vanishes. This one-sided test uses two bits per forbidden event.

Controls and clocks on any edge are canonical. The data are determined uniquely at both ends of each potential edge by the sending controls. At times through $`2i-1`$ the relevant prefix values agree, and all tests pass, including at odd times with zero data. Thus there is one path from zero to time $`2i-1`$. At time $`2i`$ the data at the head are $`X_i`$ and the tail data are zero. Exactly when all pairs agree there is one more edge to this head. All edges entering later times fail the clock test. These checks account for **every** possible mutual pair, since no coordinate remains undetermined and the two incidences at each interior time specify identical states. At zero all predecessor outputs are zero and the first successor is distinct and mutual even for $`i=1`$. Thus the sole other endpoint is at time $`2i-1`$ or $`2i`$ and its first bit is the requested predicate.

With $`L=2p+1`$ the required width is

```math
   m_0=n+2(s+1)+2+L+2^L.
```

Arity and tables can be public and all private choices are input names. The maps on every pair of the restricted domain can be printed by the owners locally. Reading the names against the public controls recovers all letters on one side, and the index, supplied prefix and tests on the other. This takes $`O(N^3)`$ gates with direct scans, including generation of all padded names. A circuit reading both halves can select the indicated letter and evaluate the tests within the same bound.

## What a first message leaves open

Allow $a$ first bits and $b$ reply bits, with arbitrary deterministic functions. The first input may draw each letter independently from a fixed alphabet $`F\subseteq\{0,1\}^n`$ of size $`2^k`$. Write $C$ for any nonempty class with the same first message and

```math
   r=(\log_2|C|)/p.
```

In the prefix tree of $C$ there is a node with at least $`2^r`$ children, since otherwise multiplying the per-level upper bounds gives fewer than $`|C|`$ leaves. Fix that node's prefix and use its next index as $i$. Let $V$ be the possible next letters there, and let $d$ be the maximum size of a set of bit positions **shattered** by $V$. This means every assignment on those positions occurs for some next letter. Every such assignment has an actual extension in $C$.

Partition a shattered set by the histories of its coordinates in the fixed prefix, giving at most $`G=2^p`$ groups. For an integer $`h\ge1`$, in each group reserve $h$ anchors, or the entire group if smaller. There are at least $`d-Gh`$ other positions. Use any

```math
     u=\min\{s,\max(0,d-Gh)\}
```

of these as test positions. For each, the replier may independently choose any of the $h$ anchors in its own group. All these queries have correctly matched histories and use the same index and prefix.

Two distinct choices differ at a test position. Assign opposite bits to its two proposed anchors, choose any remaining anchor bits, and set **all** test bits to agree with the first choices. These assignments never conflict because anchors and test positions are disjoint. Shattering and extension give one sender input of $C$ on which the first list yields one and the other yields zero. Both pairs are legal with exactly one other endpoint. They must have different replies even though the reply can see the whole first message. Therefore

```math
     b\ \ge\ u\log_2 h. \qquad (3)
```

The argument charges a reply required to recover just the final bit. It does not require communicating a matching, an endpoint, or a statistic.

## A finite bound and a constant in printed length

Take all $`2^n`$ letters, $`3s\le n`$ and $`h=4^p`$. For each first class let $`B_C`$ be the number of distinct replies reached with it on promised inputs. We claim

```math
  |C|\,h^s\ \le\ 2^{np}B_C h^{8^p}. \qquad (4)
```

Here $`8^p=Gh`$ pays for all reserved anchors. To see the claim, the [Sauer–Shelah inequality](https://doi.org/10.1016/0097-3165(72)90019-2) gives

```math
 |V|\le\sum_{j=0}^d\binom nj\le 4^d(5/4)^n.
```

For completeness split on the last bit. The union of the two trace families has dimension at most $d$, their intersection at most $`d-1`$ since every shattered set there can acquire the last bit, and their sizes sum to the original size. Induct by Pascal's identity with empty intersection at dimension zero. For the second inequality weight a term by $`4^{d-j}\ge1`$ and include the remaining nonnegative terms.

Now $`4^s 5^n\le8^n`$ since $`4\cdot5^3\le8^3`$. Thus $`|V|4^s\le 2^n4^d`$. When $`d\le s`$ raise this inequality to the power $p$ and use $`|C|\le |V|^p`$ to get $`|C|h^s\le2^{np}h^d`$. When $`d\gt s`$ just use $`|C|\le 2^{np}`$. Either way the exponent on the right can be taken to be $`\min(d,s)`$. The reply argument gives $`B_C h^{8^p}\ge h^{\min(d,s)}`$. This proves (4).

Summing (4) over the first classes shows that the number of distinct transcripts is at least $`h^{s-8^p}`$, since all $`2^{np}`$ first inputs occur. In particular

```math
     a+b\ \ge\ 2p(s-8^p).
```

A prefix-free binary tree has the same lower bound on depth. Two freely delimited strings of total length at most $D$ give at most $`(D+1)2^{D+1}`$ transcripts, so only a logarithmic loss occurs at linear budgets.

Take $`p=\lfloor(\log_2 n)/3-\log_2\log_2 n\rfloor`$ and $`s=\lfloor n/3\rfloor`$ for sufficiently large $n$. Then $`8^p=o(n)`$ and $`m_0=(5/3+o(1))n`$. Taking, for instance, $`n=\lfloor3(m-4m^{2/3})/5\rfloor`$ and zero padding works for all large $m$. With $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ we obtain

```math
      a+b\ \ge\ (1/30-o(1))N.
```

[The coded letters](tradeoff.md) give a different family with a finer reply bound as a function of $a$.
