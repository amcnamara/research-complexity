# Varying the size of the groups

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · stronger author bound.** In the notation of [the binary construction](retention.md), for every sufficiently large $u$ there is a generating set $`F\subset V`$ with $`\mathcal H\subseteq V`$ and $`|F|\le u^3`$ such that

```math
 \begin{aligned}
 B(V,F)&=\Omega(u^\beta), & \beta&\gt 37/100,\\[0pt]
 B(V,I)&=O(\log u) &&\text{for every independent list }I\text{ in }V,\\[0pt]
 B(V,F')&=o(\sqrt u) &&\text{uniformly for all finite }F'\subset V.
 \end{aligned} \qquad (1)
```

The second line uses the scalar estimate for every independent list $I$ in this space. The last line leaves the requested square-root estimate open. I also give a limitation of a class of arguments that would try to exceed that estimate using local rank inequalities.

## Use larger tables while there are fewer paths

Let $`n=2880^h`$. At an arity $a$ combine $a$ consecutive signals per group. Starting at the individual sign inputs, use these successive phases. The number of projections per group is $`b=104a`$, and $`d=7a-6`$.

| Arity $a$ | Levels | Projections $b$ | Repeat cutoff $d$ | Retention $`\rho_a`$ |
| ---: | ---: | ---: | ---: | ---: |
| 5 | $h$ | 520 | 29 | $`463/520`$ |
| 4 | $`2h`$ | 416 | 22 | $`373/416`$ |
| 3 | $`2h`$ | 312 | 15 | $`283/312`$ |
| 2 | $`2h`$ | 208 | 8 | $`193/208`$ |

Indeed $`5\cdot 4^2\cdot3^2\cdot2^2=2880`$. Take $q$ equal to 1024 times the smallest power of two at least $`n^{7/6}`$. For each arity choose $b$ maps $`[q]^a\to[q]`$ with strictly fewer than $`d|T|`$ total repeats on every nonempty set $T$ of at most $n$ cells. In the earlier random table argument the failure bound for size $s$ is now

```math
 \binom{q^a}{s}\binom{bs}{ds}(s/q)^{ds}
 \le \big(e(eb/d)^d s^{d-1}q^{a-d}\big)^s.
```

Here $`6(d-1)=7(d-a)`$ and $`3(3b/d)^d/1024^{d-a}\lt1/2`$ for each row of the table. This suffices to fix each collection separately. The strict bound gives some cell sharing its value with another remaining cell in **at most** $`2d-1`$ maps, since the average is strictly below $`2d`$. Thus [the capped rank lemma](retention.md) applies with $`\rho_a=1-(2d-1)/b`$ by using the threshold interval from $`2d-1`$ to $`b-1`$. The proof only uses the specified order of the nonzero cells. It allows signed real images and unrelated minimizing sets after projection.

Make the joint tables and terminal tables, add a basis of $`\mathcal H`$, and merge equal functions just as before. Every joint table now has $`q^a`$ possible cells. A map sends each of those cells to one color. At level $i$ starting with zero, let $`a_i`$ be its arity and use cap $`\prod_{j\lt i} a_j`$ on each incoming signal, then $`\prod_{j\le i}a_j`$ on each joint table. Included groups always recover the included child marginals by addition. The new cap times the number of groups per path is still $n$, so the same estimate for tables with more than $n$ hits gives

```math
 R_0=n,\qquad R_{i+1}\ge\rho_{a_i}(R_i-M_i),\qquad R_{7h}\le M_{7h}.
```

As before $`R_i`$ is the mean capped rank, $`M_i`$ the mean number of hits per joint table and $`M_{7h}`$ the terminal mean. Divide $`w_i=\prod_{i\le j\lt7h}\rho_{a_j}`$ equally among tables of the corresponding kind, assigning that share to every entry. Use zero weight on the added linear basis. The total weighted activity is below 16 since every retention factor is below $`15/16`$. The hit weight for every retraction is at least

```math
 \sum_{i=0}^{7h} w_i M_i \ \ge\ n w_0=G^h,
 \qquad G=\frac{463\cdot373^2\cdot283^2\cdot193^2}{104^7}.
```

## Full resource count

At the start of level $i$ there are $`n\,104^i`$ signals across all paths, so its cost before merging is $`n\,104^i q^{a_i}/a_i`$. The terminal cost is $`n\,104^{7h} q`$. Since $`104^{12}\lt2880^7`$, we have $`q\ge104^{2h}`$. Each phase multiplies the number of signals by at most that factor after the first phase. Summing geometrically within phases, the cost apart from the linear basis is below

```math
          10 n\,104^h q^5\le 10\cdot2048^5 D^h,\qquad
          D=104\cdot2880^{41/6}.
```

Take the largest $h$ with $`20\cdot2048^5 D^h\le u^3`$. The basis fits in the other half. The exponent $`\beta=3\log G/\log D`$ exceeds $`37/100`$ by the exact comparison $`G^{1800}\gt(D^6)^{37}`$. Also $`2880^6\lt D`$, so $`n=o(\sqrt u)`$. This proves (1) by the same scalar counting and $`n+2`$ layer bounds. They still hold after every invertible change of measurement basis. The sign blocks and both checked grid controls from [the preceding note](retention.md) are unchanged. The logarithmic upper bound here uses the restriction of all nonlinear terms to one output. BUILD allows nonlinear terms in many outputs.

## Where this proof method stops

Consider any sequence of arities $`a_i\ge2`$ with product $n$, a single alphabet size $`q\ge2`$, and $`b_i`$ maps from $`[q]^{a_i}`$ to $`[q]`$ at each level. Suppose the proof uses a local factor $`\rho_i\in[0,1]`$ that must retain that fraction of rank **on average over the maps for every single table of at most $n$ nonzero real vector rows**, with arbitrary row dimension. This single-table condition is necessary for a capped rank lemma universal in the caps, by taking the cap at least $n$. Charge all possible cells separately including all paths. Let $N$ be their number, excluding the final added linear basis.

**Limitation.** The initial rank times the product of these factors satisfies

```math
                K=n\prod_i \rho_i=O(N^{1/6}). \qquad (2)
```

In particular a lower bound obtained just by this propagation and division by the weight sum, which includes terminal weight one, cannot force unbounded loss over $`\sqrt u`$ under $`N\le u^3`$. The hypothesis tests arbitrary sparse rows, even those that a genuine retraction could never produce. The count precedes merging or exploiting dependencies. This statement places no such restriction on a different proof using the actual retraction identities, a different charge for storage, or on $`B(V,F)`$ itself.

### Local obstruction

Write $`a,b,\rho`$ for one level. Any $a$ of its maps kill a common nonzero signed vector on at most four cells. Their joint tuple either repeats, giving a difference of two cells, or bijects onto $`[q]^a`$. In the latter case use the inverse images of a two-by-two rectangle in the first two coordinates, with the others fixed. The alternating signs sum to zero in every individual fiber. If there are fewer than $a$ maps one can repeat maps. Hence for $`n\ge4`$ and positive $K$ every $`b\gt a`$ and $`\rho\le1-a/b`$.

We can assume $n$ sufficiently large, since $`K\le n`$. If $`q^a\lt n`$ at every level, use independent vectors on all cells in each local test. This gives $`a\rho\le a/q^{a-1}\le1`$ everywhere and $`K\le1`$. Otherwise independent vectors on $n$ cells at a level with $`q^a\ge n`$ give $`K\le q`$. Each level alone costs

```math
      N\ \ge\ \frac{n}{a_i}q^{a_i}\prod_{j\lt i} y_j,\qquad
      y_j=b_j/a_j\gt1. \qquad (3)
```

If any arity is at least five then $`N\ge nq^5/5\ge K^6/5`$, since $`q^a/a`$ increases. Thus all remaining arities can be taken at most four. If $`q\lt n/4`$, even the levels with $`q^a\ge n`$ have $`a\rho\le aq/n\lt1`$, again sufficient.

When $`n/4\le q\le n^{4/3}`$, **any $`2a`$ maps** kill a common vector supported on at most $n$ cells. For each map choose independently a uniform subset of $`t=\lfloor (n-1)/(2a)\rfloor`$ colors. The expected number of cells hitting all the subsets is

```math
                 q^a(t/q)^{2a}=(t^2/q)^a\ge(n^{2/3}/256)^a\gt n
```

for sufficiently large $n$ since $`2\le a\le4`$. Select $n$ such cells for a successful choice. Their fiber sums have fewer than $n$ available rows across the chosen maps, giving a nonzero real kernel vector. Thus $`\rho\le1-2a/b`$ in this range. If $`q\gt n^{4/3}`$, arity four already gives $`N\ge nq^4/4\ge n^6/4`$. Only arities two and three then need the four-cell test.

### Combining different arities

Use these rational parameters, with $`\lambda=9/20`$ throughout.

| Range | $c$ | $m$ | $`v_2`$ | $`v_3`$ | $`v_4`$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $`n/4\le q\le n^{4/3}`$ | 1 | 2 | $`1/10`$ | $`9/50`$ | $`6/25`$ |
| $`q\gt n^{4/3}`$ | $`4/3`$ | 1 | $`1/8`$ | $`1/4`$ | excluded |

The local obstructions give $`\rho_i\le1-m/y_i`$. For each entry and all $`y\gt m`$,

```math
                a(1-m/y)\le a^\lambda y^{v_a}.
```

Indeed the ratio is maximized at $`y=m(1+v_a)/v_a`$ by differentiation, and substitution proves each inequality by integer powers. Set $`X=4^5N`$. By (3) and $`q\ge n^c/4`$, a level of arity $a$ has preceding product of the $y_j$ at most $`X/n^{1+ac}`$. We may assume $`X\lt n^6`$ as the reverse suffices. Write $`H=\log_n X`$, so $`1+2c\le H\lt6`$.

For each arity omit its **last occurrence** from the product estimate, bounding its $`a\rho`$ by four. There are at most three omissions. For each threshold arity $a$, all remaining levels of arity at least $a$ precede the last original level of arity at least $a$, if such a level exists. Their combined $y$ product is therefore at most $`\max(1,X/n^{1+ac})`$. Use $`v_1=0`$ and the increasing sequence of $`v_a`$ in the applicable row. Multiplying the preceding inequalities gives

```math
       \log_n(K/4^3)
       \le\lambda+\sum_a(v_a-v_{a-1})(H-1-ac)_+ \le H/6 .
```

For the last inequality both sides are affine between consecutive breakpoints. In the first row the middle expression at $`H=3,4,5,6`$ equals $`9/20,11/20,73/100,97/100`$ respectively. In the second row at $`H=11/3,5,6`$ it equals $`9/20,37/60,13/15`$. This proves (2).

## Checks and scope

The comparison with lossless expansion and rank condensers, the source editions and the gaps in the priority search are given in [the binary note](retention.md). The variable arities and the separate limit (2) are deductions here. The same [Lean threshold lemma](Retention.lean) is parametric in the allowed pivot loss. [Cancellation.lean](Cancellation.lean) proves the simultaneous pairing of positive and negative cells for any $a$ projections, with only `propext`, `Classical.choice` and `Quot.sound` reported. The passage to signed cancellation, larger common kernels, rank propagation and envelope bounds are hand proofs.

[schedule.py](schedule.py) checks the strict union bounds, gains, exponent comparison, table counts at heights 1 through 30 and the maxima and endpoints for (2) exactly. It also tests all 256 pairs of binary projections of a two-by-two table, obtaining 24 rectangle cases and 232 collisions. No finite test instantiates the growing random family.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/schedule.py"
node graph/github_math.cjs "$D/schedule.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Cancellation.lean")
```
