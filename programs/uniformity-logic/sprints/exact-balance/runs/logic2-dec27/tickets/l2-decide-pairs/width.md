# Boolean width of the actual mixed cells

DECIDE · [Mixed test](protocol.md#one-residual-layout-with-an-average-over-maps) · [Polynomial maps](maps.md) · [Lean checks](Width.lean) · candidate for review

**The distinction survives exceptions.** On the explicit maps and residual cells, implementing even just the two forced implications of (12) by fixed Boolean answers requires positive certificates of width $`\Theta(h)`$. This includes the option of getting all answers wrong at $E$ arbitrarily chosen positions per support, with different choices for different supports. Each accepting alternative of the [CLOCK procedure](clock.md#one-word-for-all-alternatives) uses at most two labels on a word. Taking a gap bit of the population changes the meaning of width.

The following lower bound concerns reproducing the forced **replies of this experiment** on arbitrary exact supports. It allows the same positive Boolean row to have different successful certificates on different inputs. It rules out a direct conversion of these particular reports to fixed Boolean pair rows. It leaves other layouts, decoders that only aim at the final support, adaptive choices and semantic shortcuts on machine descriptions open.

## Statement

Use (15)–(17) and choose $v$ in (16) also satisfying $`v\gt1-\gamma+a`$. This is possible since $`La\gt\chi`$ and $`(L+1)a\lt\sigma+\gamma`$ imply $`a\lt\sigma+\gamma-\chi=\chi+\gamma-1`$. The whole example (18) works with this choice. Use the $`M=m/2`$ residual tables. For each cell fix a Boolean function on labels. At any support on which it answers one, require a certificate of at most $k$ present labels whose joint presence forces one. This includes arbitrary ORs of positive conjunctions of size at most $k$. On **each** support $S$ of size at most $d$ allow at most $E$ positions containing any cell violating the requirement

```math
 V(P)=h\ \Longrightarrow\ 1,\qquad 4V(P)\le h\ \Longrightarrow\ 0 . \qquad (30)
```

Here $P$ is that cell's fixed pool and $`V(P)`$ uses $S$ in (2)–(3). The width necessary and sufficient in this model satisfies, eventually,

```math
 \frac{h}{16r}\lt k_{\min}\le 2(\lfloor h/2\rfloor+1)\le 2h . \qquad (31)
```

For the upper bound return one exactly at $`V(P)\gt h/2`$. A witness lists a pair for each of $`\lfloor h/2\rfloor+1`$ different map indices. This even respects the forced endpoints of every fraction within $`1/12`$ of $`V(P)/h`$. Free replies of the actual procedure need not choose this particular completion.

## Few heavy buckets at most labels

Write $X$ for the label universe. Call a map bucket **heavy** if it contains more than $`F_0=256N/d`$ labels of $X$, counting all labels independently of any support. Each map has at most $`d/256`$ heavy buckets. Partition $X$ arbitrarily into $`\lceil N/d\rceil`$ chunks of at most $d$ labels. Within each chunk, an incidence between a label and a heavy bucket either contributes a collider or is the lone incidence of its bucket. The sum of collider counts is at most $`2\Delta N`$ by (20) applied separately to each chunk. The number of lone incidences is at most one per heavy bucket per chunk. Thus

```math
 \sum_{i\in X}|\{g:g(i)\text{ is a heavy bucket}\}|
 \le 2\Delta N+h(d/256)\lceil N/d\rceil\le hN/64 . \qquad (32)
```

In the set notation maps are counted by index. The last inequality uses $`\Delta/h=o(1)`$ and $`d\le N`$. At most $`N/8`$ labels belong to heavy buckets on more than $`h/8`$ maps. This gives enough possible centers without assuming that buckets are balanced.

## Accumulating incompatible positive replies

Suppose $`16rk\le h`$. We will force one violation on each of $`E+1`$ distinct common positions for a **single** support. We have the estimates

```math
 (E+1)h=o(\min(d,q)),\qquad hB=o(N),\qquad E+1=o(w). \qquad (33)
```

Indeed $`1-\gamma+a\lt\min(\kappa,v)`$, $`(L+1)a\lt\sigma+\gamma\lt1`$ and the number $w$ of trials exceeds the error scale by a growing power. Every residual pool has size at most $`\lceil N/q\rceil`$ since in a consecutive block of $q$ labels starting at a multiple of $q$ the constant digit runs through the field. Moreover distinct labels agree on at most $`r-1`$ maps by the first component of (19).

At step $`j=0,\ldots,E`$ we have already chosen $j$ centers, each with a pool at a distinct position and a positive certificate. Let $U$ be the union of these earlier certificates, so $`|U|\le jk`$. Construct the next choice as follows.

1. Forbid as new labels the previous pools, $U$, and all light buckets of earlier centers, where light means size at most $`F_0`$. The total forbidden is at most

```math
 j\lceil N/q\rceil+jk+jhF_0=o(N).
```

Also exclude every label that has a light bucket meeting $U$ on more than $`h/16`$ maps. For any fixed map at most $`|U|F_0`$ labels are in such buckets. Summing over maps shows this additional exclusion costs at most $`16|U|F_0=o(N)`$. Finally exclude the at most $`N/8`$ labels from (32) with too many heavy buckets.

2. There are more than $`hB`$ labels left by (33). For every map mark the lone labels in its buckets restricted to this remaining set. Across all maps at most $`hB`$ labels are marked. Choose an unmarked center $i$. For each map choose one **other remaining** label in its bucket through $i$. Let $S_i$ consist of the center and these partners. It has size at most $`h+1\le d`$. Every residual pool through $i$ on this support has $`V(P)=h`$.
3. Choose an incident trial of $i$ whose pool contains no member of $`U\cup(S_i\setminus\{i\})`$. Each such other label spoils at most $`DR`$ trials by (6). This excludes at most $`D(jk+h)R=o(w)`$. Exclude also the $j$ previous positions and all positions at which the proposed Boolean answers violate (30) on $S_i$. These exclude at most $`j+E=o(w)`$ additional trials because the incident positions are distinct. A trial remains. Its Boolean answer on $S_i$ must be one. Record that pool and position, and one of its positive certificates $`W_i\subseteq S_i`$, of size at most $k$.

Now take $`T=\bigcup_i W_i`$ over the $`E+1`$ steps. It has size at most $`(E+1)k\le d`$ by (33). Every chosen Boolean answer is still one. But at any chosen pool the only possible member of $T$ inside the pool is its center. Earlier witnesses were avoided in step 3, all its own partners were avoided there too, and later witnesses avoid this pool by step 1. A supporting pair in (3) therefore requires a partner of this center in $T$. Charge the map indices where this could happen.

* Heavy buckets account for at most $`h/8`$ indices.
* On light buckets earlier witnesses account for at most $`h/16`$ indices by the choice of center. Later witnesses meet none by the exclusions in step 1.
* The center's own certificate contributes at most $`k(r-1)\le h/16`$ by pair agreement, ignoring the center itself.

So $`4V(P)\le h`$ at every chosen pool on $T$. All $`E+1`$ positions must violate (30), a contradiction. This proves (31).

[Width.lean](Width.lean) checks the two orders of counting, the chunk charge, the bound on frequent memberships, the final three-part estimate for a pool, and the contradiction on the bounded union of certificates. Choosing the centers and positions, and the growth inequalities ensuring they exist, remain hand arguments. No assumption is made that the intermediate supports used to test a Boolean simulator are all generated by short sources.
