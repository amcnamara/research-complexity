# From uniform choices to one raw identity

Continue [the contradiction after (10)](levels.md#eliminate-a-register-locally). Work on the one raw restriction already fixed. The $o(G)$ exceptional batches include the initial and comparison batches. All others have one successful setting per selecting profile. On every batch select the same way as in (5), without reference to any new readings below.

## Repair the exceptions

On a nonexceptional batch print, for each selecting $y$, the terms of $`F_{a(B,y)}`$ with the additional guard $`Y_B=y`$. On the exceptional batches proceed as follows.

Put $`b'=2^k\le K`$. Split the at most $`\ell`$ directions of a switch batch into at most two successive parts of at most $k$ directions each. In each part vary $k$ of the parent label bits including those directions, giving $`b/b'`$ smaller batches per part. Divide the comparisons into consecutive aligned groups of $`b'`$. Each new change is the sum of its local changes, so their parities are affine. The number of new readings is at most

```math
o(G)\cdot 2b/b'=o(S/(Kk)).
\qquad (11)
```

For a selected exceptional parent, choose its first odd smaller batch by literals on these readings. Such a batch exists since the parent is odd. In that smaller batch take steps in row order and within each row in fixed order. Write $`p_i`$ for the zero or one parity of the sum of changes after the first $i$ steps. Start at $`p_0=0`$. Print the successive differences $`p_i-p_{i-1}`$, guarded by the first odd choice and the parent profile. Their sum is one on the chosen batch.

For clarity, those prefix bits need no affine readings. The initial word and the current frontier of $`b'`$ positions give the prefix change by cancellation, even halfway through a row. Include the local step bits as well. On at most $`2b'+4`$ raw bits print one conjunction per nonzero difference in this truth table, using coefficient one or minus one. A nonzero difference fixes an odd local failure and includes the complete raw pattern. Comparisons use the corresponding targets on the frontier. Repeated raw sites are fixed only once. This gives an explicit ordinary expansion of each difference.

The resulting raw identity has no unrestricted register. It is exact on all raw assignments. Each term fixes a complete raw failure in some link, its ordinary width is at most $`w=16K`$ for large $K$, and by (11) the joint affine rank $`r'`$ is $o(S/(Kk))$. Its absolute mass $`A'`$ satisfies

```math
\log_2(1+A')\le K^{O(1)}.
\qquad (12)
```

Indeed at each of $G$ parents there are at most $`2^{K^{O(1)}}`$ profiles. Each successful setting costs at most the original mass. At exceptional parents the truth tables cost at most $`2^{2K+4}`$ per step and profile. This intermediate identity is used only for the contradiction. Its much larger print and mass are charged in (12).

## Short frequencies on the raw cube

We give the needed version of [the short-word argument (6)](../bit-even-violations/linear.md#local-criterion-for-arbitrary-affine-readings), using [the fold (10)](../bit-even-violations/fold.md) and [activity estimate (7)](../bit-even-violations/activities.md), all at `b769f6445c7f50a804bccb5646451211723359c2`. The latter two are candidate inputs. We use only their raw statements.

Choose $N$ the least power of two at least $`K^c`$ with a fixed $`c\ge3`$ so large that $`\log_2(1+A')=o(N)`$. Then $`4096N\le n`$ eventually. Set

```math
D_0=\lfloor N/(64\cdot4097)\rfloor,\quad
q=\lfloor D_0/8\rfloor,\quad \eta=2^{-90D_0},\quad
W=\lfloor m/(\log_2 N+14)\rfloor M/(16384N).
\qquad (13)
```

There are $`W=\Theta(S/(Nk))`$ choices of a disjoint window in each of the first $N+1$ physical links. Use the same index across the links, making $W$ disjoint unions of windows. For each choice the fold gives a normalized signed functional $`\rho`$ supported on assignments with correct logical switches. Outside the windows raw sites become constants or logical activities, up to complementation. Inside, individual logical wires may appear as well. On the support only the row just after a chosen window can fail. Inverting the fixed exit permutation on the two prescribed outputs of a full failed pattern fixes at least one actual and intended logical comparison bit that disagree, including for a change of two. All later physical links are correct.

Consequently any product of at most $w$ raw literals including a complete failure, times a raw sign whose mask uses at most $q-w$ sites in the chosen windows together, has absolute moment at most $`4\eta`$. Indeed there are at most $q$ observations per logical link counting activity literals, with arbitrary additional activity parity handled by (7). A contradiction among literals gives zero. This guarantee is why an arbitrary concentration of ordinary terms in later links does not affect the argument.

Let $V$ be the span of the words of weight at most $2w$ in the raw identity's affine space $`U_*`$. Its support has size at most $`2wr'`$ by a basis from those generators. Some choice in (13) meets that support in at most

```math
2wr'/W=o(N)\le q-w
```

sites for large $K$. Use its $`\rho`$. Define a linear functional on the raw Walsh basis by retaining the moments of $`\rho`$ at distance at most $w$ from $V$ and setting every other moment to zero. It still sends one to one.

Expand the affine conjunction of a term in characters. Its absolute coefficient sum is at most one by multiplying the literal half-sums. For any resulting mask $`u_*\in U_*`$ the ordinary cube adds masks of weight at most $w$. If $`u_*\in V`$, every frequency is retained, so the original signed estimate applies to the whole cube times that sign. Otherwise every frequency is discarded. A retained frequency would place $`u_*`$ within $2w$ of a word of $V$, putting their difference and hence $`u_*`$ in $V$. Thus every term has absolute functional value at most $`4\eta`$.

Applying the functional gives $`1\le4\eta A'=o(1)`$ by (12) and (13). This contradicts the assumed subsequence and proves the positive fraction assertion in [the claim](levels.md#claim).

No product of distinct or repeated settings was used. The exterior frequency calculation handles all occurrences in a **single** frozen sum at once. Substituting a different setting separately at each input of one level would remove the common zeros in (9). That is the remaining limitation.
