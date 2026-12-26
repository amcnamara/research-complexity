# A fixed all-relevant target for middle intervals

**Strengthening for `host`.** At each length $N$ there is a logspace-generated bipartite host of maximum degree three with exactly $N$ edges. Give each edge one independent input bit. For either of the two languages in [the prefix construction](prefix.md), PM or EVEN, **every bit is essential**. The generator and the language are fixed before choosing a width, a size exponent or a circuit. The hosts here are allowed to change with length.

Let $N=4n$ and $`1\le D\le n`$. Consider one-output Boolean DAGs with binary AND and OR, constants, sharing and every NOT charged. Assume a finite distribution independent of the input. Each circuit uses at most $s$ gates and at most $q$ NOTs. On **each** input of weight in $[2n,2n+D-1]$, require probability at least $2/3$ of the correct answer, with arbitrary behavior elsewhere.

* For zero NOTs, $`s\ge 2^{cD}`$ for one $`c\gt0`$ and every sufficiently large $D$, uniformly in $n$.
* For every fixed $A$ there is a constant $`C_A`$ such that for all sufficiently large $n$ and **every** allowed $D$, $`s\le N^A`$ implies

```math
D\le C_A\,2^q\log_2 N.
```

In particular this tests widths on a single family in P, or separately on a single family in logspace with a binary monotone span program of $N$ vectors. It applies to any extension off the band. It strengthens the application of the [reviewed ceiling](https://github.com/amcnamara/research-complexity/blob/6daf13496888901b8adc74453c460763d0e28755/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check/review.md#does-a-sparse-sequence-of-wide-bands-escape-the-bound) in three respects. The target does not depend on $D$, has no ignored input bits, and the lower bound survives pointwise randomization. The zero-NOT ceiling also follows directly from the [audited CF seed](audit.md) for a universal simulator. No upper bound for a growing interval is obtained.

## The exact-edge family

From the [infinite graph](prefix.md#an-infinite-layout) take the first $`R=\lfloor N/24\rfloor`$ pairs of vertices. Keep every whole block contained there. Replace any truncated block by isolated diagonal edges on its retained pairs. This **core** has $`R\le E\le3R\le N/8`$ edges. With $N-E=9a+d$ and $`0\le d\lt9`$, append $a$ separate copies of $`K_{3,3}`$ and $d$ isolated edges. Order the resulting $N$ edges lexicographically by endpoints. The generator needs only the vertex lookup from the prefix construction plus logarithmic counters for block boundaries, edge counts and padding. Even the finite tables used by that lookup are fixed once.

To see why every edge matters, first work before right renumbering. Fix any port number $c$ in a split block and match all ports $c$ externally according to $`\sigma_c`$. On both shores pair each link $j$ with port $j$ if $`j\lt c`$, otherwise with port $j+1$. This uses all other ports exactly once. Varying $c$ covers all external edges and both choices for each link. The argument survives renumbering. The extra diagonal pairs and all edges of $`K_{3,3}`$ are also covered by perfect matchings. Thus every variable belongs to some perfect matching of the whole host. Set exactly this matching high and delete that bit. Both predicates change from yes to no, since its two endpoints become isolated.

## Exact placement

Take any collection of complete core blocks whose slot counts sum to at most $D-1$. Give them free inputs in the three-slot convention. Each actual edge reads its own bit and no bit is read twice. The other core rows get only diagonal ones. If $w$ of these rows remain, start the padding at a perfect matching in each component. The number of fixed ones is initially

```math
w+3a+d\le N/24+N/3+16/3=3N/8+16/3.
```

For all large $N$ this is at most $N/2$. Setting every padding edge high instead gives $`w+N-E\ge7N/8`$. Each of the $6a$ optional edges can be added individually without spoiling acceptance. Stop at exactly $2n$ ones. Now the entire free cube maps into the promised interval. All other components accept, so the restricted output is the AND of the chosen block predicates.

For **one** free block take the large block of the last complete interval on $`R_D=\lfloor(D-1)/6\rfloor`$ rows. This exists for all sufficiently large $D$. It is a complete block of the core since $`R_D\le R`$. Its size $B$ satisfies $`3B\le D-1`$ and $`B\gt(D-1)/192`$ by the factor-four rounding in [the layout](prefix.md#restrict-a-complete-interval). This proves the exponential conclusion at zero NOTs. Specifically, apply [`bound_in_band`](AndTransfer.lean) with one block. A correct mixture implies $`3B+V(3B,s+2,0)\gt2^{2B/P}`$ by the [block cost](prefix.md#the-block-and-its-specified-matching), where $P$ is the fixed rounded kind count. Since the vote cost is $`O(B(s+2)+B^3)`$, the claim follows. Sampling **after** restricting to the small cube keeps $N$ out of the overhead even for very slowly growing $D$.

## Allowing NOTs

Assume $`q\le L=\lfloor\log_2 N\rfloor`$, since otherwise the inequality already holds. For the last complete interval on $R$ rows write its index as $j$, so $`2^{j+1}\le R\lt2^{j+2}`$ and $`N\lt96\cdot2^j`$. Fix $i$ so $`2^{i+1}/P\gt\max(A+2,6)`$. In that interval the group for $i$ eventually consists of $b$ identical blocks of size $B$ with

```math
2^i(j+1)\le B\lt4\cdot2^i(j+1),\qquad
b=\frac{2^{j-2-i}}{B}\gt\frac{N}{1536\cdot4^i(j+1)}.
```

Choose $`b'=\min(b,\lfloor(D-1)/(3B)\rfloor)`$ free blocks. Use the placement above. At $`b'\gt0`$ the projection has $`M=3Bb'\lt D`$ free inputs. On these inputs `bound_in_band` charges two shared constants and the same $q$. Its vote cost satisfies

```math
3B+V(M,s+2,q)=O(N^{A+2}+N^6)\le 2^{2B/P}
```

eventually, since $`\log_2 N\lt j+7`$ and the exponent coefficient was chosen strictly larger. Thus $`b'\le6(2^q-1)`$ by the block cost and the checked AND transfer. This bound also holds trivially if $b'=0$.

If $b'=b$, use $`D\le N/4\lt384\cdot4^i(j+1)b'`$. Otherwise $`D\le3B(b'+1)`$. In either case $`D\le2304\cdot4^i(j+1)2^q`$, proving the claim. Setting $D=n$ gives the near-logarithmic lower bound even for agreement only on these middle layers. The total function consequently satisfies it too.

**Coverage.** The [Lean interface](build.md) checks the finite implication with an arbitrary projection landing in the promised band. The host layout, existence of that projection and asymptotics are proved here by hand. [Controls](check_layout.py) verify edge coverage by the port matchings on the toy blocks, the rounding of free copies and 87,678 endpoint counts for the fixed ones. No claim of independent review or priority.
