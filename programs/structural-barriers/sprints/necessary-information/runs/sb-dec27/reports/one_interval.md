# One short interval fixes the report rate

[Reuse obligation](../../../../../OBLIGATIONS.md) · Supervisor supplement · 27 December 2026 · sb-dec27

**Candidate.** In the [four-direction task](https://github.com/amcnamara/research-complexity/blob/5562d775c9c241c2715de7c31a21c3ef533dabe3/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md), reading a single interval of $o(h)$ supplier bits forces the author's upper rate $`2^{-6/7}=0.552044\ldots`$. An interval of order $`h^{2/3}`$ suffices. This prices a restriction on access to a message that can encode the whole word jointly. The unrestricted optimum remains open.

## The claim

Fix $r\ge2$ distinct horizontal slopes over $`\mathbb F_D`$ as primes $D$ tend to infinity, keeping $r$ fixed. Write $h=D^3$. The rows are points in three dimensions. Requests are singletons, lines of direction $(1,j,0)$ for any selected slope $j$, and vertical lines. A word assigns an arbitrary letter in $[h]$ to each row. The supplier encodes the word into $h$ bits before the request. The observer has the request and an arbitrary binary table on the letters. The reader sees only the request, addressed letters and the observer's fixed $q$-bit report, including control. Work and descriptions are free. Public randomness is independent of the fixed inputs. Require all requested table bits correct except for at most $b=o(D)$ wrong rows on a line and none on a singleton, with joint probability at least $2/3$ for each input.

On each tape the observer may select **one interval** of at most $s=o(h)$ bits using the request and the entire table. Only those bits of the supplier message can affect the report. Any fixed reordering before the request is allowed. The encoder need not treat rows or intervals separately. Then

```math
\liminf\frac qh\ge 2^{-1/C_r},
\qquad C_r=\frac{4r-5}{3(r-1)}.
```

Equality in the limit is attainable with $b=0$ and $s=O(D^2)$. The lower bound holds for every sublinear interval cap. The construction need not fit a smaller prescribed cap. The constants give $1/2$ for two slopes and $`2^{-6/7}`$ for three. The successive limit as $r$ increases agrees with the [many-slope rate](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/proof.md).

## From intervals to records

Suppose along a subsequence $q\le Rh$ for some fixed $`0\lt R\lt1`$. Test the guarantee on **independent uniform letters** and an independent uniform table. Give the observer a field containing its interval. Cut the message periodically into disjoint fields of length

```math
L=\left\lceil\sqrt{h(s+1)}\right\rceil=o(h)
```

with a uniform random shift, clipping at the ends. An empty read may use the first field. A fixed nonempty interval crosses a boundary with probability at most $s/L=o(1)$. Discard crossing cases. We use these extra coins only to count successful lines.

Fix the original tape and shift. For each line draw an auxiliary field according to the distribution of the selected containing field on a uniform table, including discard. Drop choices of probability less than $`2^{-h/K}`$, where

```math
K=\left\lfloor\sqrt{D/(b+1)}\right\rfloor,\quad k=Kb,
\quad u=\lceil Rh+8h/K\rceil,\quad d=u/h .
```

This loses at most $`(h+1)2^{-h/K}=o(1)`$ per line. Here $`K\to\infty`$, $k=o(D)$ and eventually $0\lt d\lt1$. **Choose the field before testing any word.** Conditional on a retained choice there are at least $`2^{h-h/K}`$ equally likely tables. Given the field contents, every such table now determines a report, even when its actual interval varies within the field.

Adapt the [list extraction](https://github.com/amcnamara/research-complexity/blob/5562d775c9c241c2715de7c31a21c3ef533dabe3/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md#one-record-for-all-four-directions) separately for each line and possible content of its chosen field. Draw a report class by its conditional mass. Discard classes smaller than $`2^{h-q-4h/K}`$, losing at most $`2^{-3h/K}`$. Within a retained class draw $K$ independent tables. The probability that at least $u$ columns are constant across the draw is at most

```math
\binom hu 2^u 2^{K(q-u)+4h}\le 2^{-2h}.
```

Indeed, prescribe those columns and their values on all draws, then divide by the class size to the power $K$. Otherwise pad the constant columns to a list of size $u$ by a fixed rule. If all draws succeed for the same addressed tuple, at most $k$ rows miss the list. The common reader output must err at each row with a nonconstant letter on at least one draw. This counts rows even for repeated letters.

If conditional success on a fixed word is at least $1/K$, convexity gives probability at least $`(2K)^{-K}`$ of joint success with a retained class, before the constant-column discard. Apply convexity to class success probabilities with zero on discarded classes. Pre-generate $`M=(2K)^{2K}`$ independent trials using auxiliary coins. The probability of getting no list with at most $k$ misses is at most $`\exp(-(2K)^K/2)`$ eventually. Smaller conditional successes cost at most $1/K$ in an average. Take the first adequate list, marking its misses, or mark the line inactive. Thus in every direction the expected fraction of active lines is at least $`2/3-o(1)`$ after averaging over all tapes, field draws and words. Different lines need no common table realization for this expectation.

## Why each field must cover few rows

Fix the enlarged tape. For field $a$ the record consists of its bits and the trial index with missed rows, or inactivity, on each line assigned to it. If $n_a$ is its bit length and $N_a$ its assigned line count then the record uses at most

```math
B_a=n_a+N_a\left\lceil\log_2\left(1+M\sum_{i=0}^k\binom Di\right)\right\rceil
```

bits. Assignments were fixed without the word. Since $`K\log K=o(D)`$ and $k=o(D)$, the ceiling is $o(D)$. For the binomial sum use $`(k+1)(eD/k)^k`$ when $k\ge1$ and one otherwise. We have $`\sum_a N_a\le(r+1)D^2`$, $`\sum_a B_a\le h+o(h)`$ and $`\max_a B_a=o(h)`$ uniformly.

Let $S_a$ be the union of unmarked rows on active lines of field $a$, with $`m_a=|S_a|`$. A fixed field record prescribes at least one $u$-list constraint on every row of $S_a$. Its probability under the independent word is at most $`d^{m_a}`$. Write $`\lambda=\log_2(1/d)`$. The expected negative binary log probability of each record is at most its bit length. Sum these **separate** entropy bounds to obtain

```math
\lambda\,\mathbb E\sum_a m_a\le h+o(h).
\qquad (1)
```

No independence between field records is being assumed. Moreover at most $`2^{B_a}`$ records can occur for $a$. A union bound over at most $h$ fields gives $`\lambda m_a\le B_a+3\log_2 h`$ simultaneously with probability at least $`1-h^{-2}`$. Thus the largest $m_a$ is $o(h)$ with high probability. Always $`\sum_a m_a\le(r+1)h`$ by counting incidences.

## The extra incidence

The [parallel block argument](https://github.com/amcnamara/research-complexity/blob/4aad63129427e7dbc01a40262ff5ffe8be4db93d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/blocks.md) gives the same geometric charge for three slopes, including the projection estimate below. Count this step once. Its blocks are sets of rows. To apply that calculation to communication we needed (1) and the simultaneous small-set bound. Here the blocks arise from records that can depend on the word, with only average coverage guaranteed. The following point count also handles this dependence and every fixed number of slopes.

Call a point exceptional if its vertical line and at least two horizontal lines are active, unmarked there and assigned to the **same** field. In field $a$ there are at most $`m_a/(D-k)`$ active lines in each direction, since parallel lines are disjoint. In the basis of any two chosen horizontal directions and the vertical, the three coordinate projections of their common points have sizes bounded by these line counts. For three projection indicators $A,B,C$, Cauchy–Schwarz first in $z$ and then in $(x,y)$ gives

```math
\sum_{x,y,z} A(y,z)B(x,z)C(x,y)\le \|A\|_2\|B\|_2\|C\|_2
```

with counting norms. Hence the exceptional count is at most

```math
\binom r2\sum_a\left(\frac{m_a}{D-k}\right)^{3/2}
\le \binom r2\frac{\sqrt{\max_a m_a}}{(D-k)^{3/2}}\sum_a m_a .
```

Its expectation is $o(h)$ by the simultaneous bound and the trivial cap $h$ on the exceptional count.

At a point count $j$ active unmarked horizontal incidences, $v$ the vertical indicator, $m$ the number of different fields on those incidences and $e$ the exceptional indicator. Then

```math
j+(r-1)v\le1+(r-1)(m+e).
```

For $j\le1$ use $m\ge v$. For $j\ge2$ at least one field occurs. If also $v=1$, either two fields occur or $e=1$. A single large field could make every point exceptional. This is the step that prevents exporting the conclusion to arbitrary message access.

Average over points and take expectations. Each direction loses at most $k/D$ to marks. Since the sum of $m$ over points is exactly $`\sum_a m_a`$, we obtain

```math
\frac{2r}3+\frac{2(r-1)}3
\le 1+(r-1)\frac{\mathbb E\sum_a m_a}{h}+o(1).
```

Thus the ratio on the right before multiplication by $r-1$ is at least $`C_r-o(1)`$. Equation (1) gives $`C_r\log_2(1/R)\le1`$ in the limit. Any subsequence strictly below the claimed bound would admit a contradictory fixed $R$.

## Attaining the rate with one interval

Extend the [author's lottery for three slopes](https://github.com/amcnamara/research-complexity/blob/5562d775c9c241c2715de7c31a21c3ef533dabe3/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md#upper-bound-by-two-types-of-planes). Put

```math
t=\frac{r-2}{3(r-1)},\qquad x=\frac1{3(1-t)},\qquad a=\lceil tD\rceil+1.
```

Pick a uniform horizontal slope. Its lines and the verticals determine a partition into mixed planes parallel to their span. With probability $x$ use all horizontal layers plus $a$ uniform distinct mixed planes. Otherwise use all mixed planes plus $a$ uniform distinct layers. Every singleton is covered. At extra fraction $t$, vertical coverage is $`1-x+xt=2/3`$ and each horizontal coverage is $`x+(1-x)(1+(r-1)t)/r=2/3`$. The extra plane gives slack of order $1/D$ in both. One may approximate the finite lottery to total variation $o(1/D)$ using finitely many fair bits.

Select a distinct contiguous field of $`p=\lfloor h/(D+a)\rfloor`$ bits for each chosen plane, with unused bits padded. For $n=D^2$ rows per plane define

```math
\rho=\left(\frac{1+n\ln h}{2^p}\right)^{1/n},
\qquad \ell=n-1+\lceil h\rho\rceil .
```

Eventually $`\ell\le h`$ since $`p/n\to1/C_r`$ and $`\rho\to2^{-1/C_r}`$. Each uniform $\ell$-subset of letters contains the letters of a prescribed plane word with probability at least $`\rho^n`$, by multiplying at most $n$ factors each at least $`(\ell-n+1)/h`$. Repetitions help. Among $`2^p`$ independent lists the probability of missing any of the $h^n$ words is at most $`h^n\exp(-2^p\rho^n)=e^{-1}`$. Fix a successful dictionary. Each field names one covering list for its plane, even when the planes overlap.

For a covered request read just the first containing plane's field. The observer reports the name of a binary table agreeing with the input table on that list. As in the parent, $`q=\ell+\lceil\log_2(1+h\ln3)\rceil`$ bits suffice. Independent fair tables for each name fail to extend some partial assignment on at most $\ell$ letters with probability at most $`3^h\exp(-2^{q-\ell})\lt1`$. Fix a successful array and send a default name if uncovered. The reader needs only the name to answer all addressed letters. This works for every fixed word and table with zero mistakes on covered requests, and $`q/h\to2^{-1/C_r}`$.

## Verification and decision

[Lean](OneInterval.lean) checks five conditional arithmetic steps, including the point charge, projection scaling and lottery. [Finite replay](one_interval.py) tests 97,625 local assignments, 4,608 projection and marked-row cases, 18,480 interval choices under every shift, plane lists through alphabet size 40 and 1,086 conditional table classes. Run `python3 one_interval.py` beside this note. The extraction, probability bounds, projection argument and coding proof are hand steps. No independent review or priority finding.

Retain the three-slope upper rate once. The new conclusion is that any fixed improvement in it requires access beyond one sublinear interval, even with a table-dependent choice and arbitrary supplier encoding. The same proof without the shift handles one field of a public disjoint partition with maximum field length $o(h)$. With two reads a line can use two records jointly, and neither record alone need determine its list. The argument gives no lower bound of this strength there and no class consequence.
