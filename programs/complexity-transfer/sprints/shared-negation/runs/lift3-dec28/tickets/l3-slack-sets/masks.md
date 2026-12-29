# The cost of naming slack groups

Use the [actual raw intervals, coloring and circuit model](branches.md). Consider a proposed program of tests for **every live color**. It can discard tests by a positive wire in an acceptance OR. There must remain some test at the true set. How many different guesses must remain possible? The answer depends on how guesses are discarded. These are restrictions on the program of tests. They do not apply to a general decision.

## Ordered cubes of actual negatives

There exist $`N=\Omega(P/g)`$ successive intervals in the Boolean lattice of raw inputs, each with one free port in **every** group. All words are in $`V\cap Z^\dagger`$. The top of each cube is below the bottom of the next. All weights are interior, say between $`P/4`$ and $`P/2`$. In each cube the bottom has weight $`ru`$ for a suitable $r$. Set $`c=m`$ there. Raising the ports in any subset $I$ of at most $`u-1`$ groups keeps this vector live at the same color, with $`S_c=I`$. The color and vector may change between cubes.

**Construction.** In [the host placement](host.md#disagreement-and-padding) use a fixed inconsistent equation $`0=t`$, written with three copies of $t$. There is no variable permission. Keep the one-leg source, the links and their routing of size $`O(\ell^3)`$. Use a tree of size equal to the component cutoff plus three, so $`O(P/\ell)`$ sites suffice. The unit and component tests still fail. At all other vertices keep one mandatory row obtained by independent fair edge bits on edges between them, and zero on edges to the active network and the tree. Every other port there is independently optional. The same defective assignment joined with that row proves $`B_*=1`$ throughout. The contradictory sum and fixed charge offsets ignore all the optional ports, so this whole cube is negative.

Shrink the allowed constant in $`u\le c_C\ell`$ if needed. Even if all ports of the active and tree sites and their neighbors fall in one group, they take up less than a tenth of that group at large orders. At every remaining site a specified star is mandatory with probability $`1/16`$. In each group the variance of the number of mandatory stars at such sites is $`O(n_i)`$, since stars at distinct nonadjacent vertices use disjoint edge sets and each site has only sixteen ports. By Chebyshev and a union bound, $`O(g^2/P)=o(1)`$ bounds the chance of having fewer than $`3n_i/4`$ optional ports in any group. Fix a good row.

Reserve $`\lfloor P/(16g)\rfloor`$ of these per group. Raise other optional ports to the first multiple of $u$ at least $`P/4`$. This is possible since the mandatory weight is $`v+o(P)`$ and the unreserved capacity exceeds $`P/4`$. Raise one reserved port per group in successive blocks. Each block raises the total by $`g=Cu`$, preserving the alignment. The assertion about $c$ follows directly from (5).

## A menu fixed by the record

Order the $k$ NOT gates topologically and let the record be their outputs in that order. Along increasing inputs the record decreases lexicographically whenever it changes. At the first difference all preceding NOT outputs agree and the producer is positive in them and the raw inputs. This holds for arbitrary shared circuits, regardless of size or redesign.

Suppose at every required negative, **for each live color**, a menu of at most $B$ sets of size at most $`u-1`$ contains some superset of $`S_c`$. First assume this menu is determined by the current NOT record, rank $r$, color and actual vector $c$. Even the total weight, number of loose groups and unordered slack multiset can be given here. Then with $`D=\binom{g}{u-1}`$,

```math
 2^k\ \ge\ 1+N(\lceil D/B\rceil-1).                              \qquad (8)
```

Indeed take all subsets of size $`u-1`$ in each cube. Each needs itself as a guess. The extra data are identical, so their records take at least $`\lceil D/B\rceil`$ values in that cube. Their ordered range consumes at least that many values minus one between its endpoints. Sum over the ordered cubes. In particular the target $`k\le\ell-\log_2 u+O(1)`$ already requires $`B=\Omega(D)`$. If $`B=2^{o(u)}`$ then $`k\ge\ell+\Omega_C(u)`$, even beyond the rival lower target. Trying all sets of size $`u-1`$ suffices for the **superset coverage** condition alone. Requiring the exact set in the menu uses at most a constant or polynomial factor more by trying all smaller sizes too.

The menu need not be explicitly output in (8), but it must depend only on the indicated data. For example, it cannot additionally look at the individual slack membership bits. These are available by positive gates. We next allow raw gates to remove guesses.

## Positive disqualification

For each color and each guess $T$, take an actual output that when high disqualifies that guess. Equivalently we may use any rule under which the remaining menu can only shrink on increasing inputs of the same record with the same live vector and rank. Paid positive outputs after arbitrary NOTs have this property. On every required negative and for each live color suppose the menu has at most $B$ distinct guesses and includes **the exact** $`S_c`$. Tests for the same $T$ count as one guess here. For every integer $`1\le d\le\lfloor u/2\rfloor`$,

```math
 2^k\ \ge\ 1+N\left\lfloor\frac{u-1}{d}\right\rfloor
 \left(1-\frac{B}{\binom{g-u+1+d}{d}}\right).                     \qquad (9)
```

Raise groups in a uniform random order within each cube. Look at consecutive segments of $d$ steps up to size $`u-1`$. Condition on the starting subset of size $s$. All $`\binom{g-s}{d}`$ extensions are equally likely. An unchanged record implies that the exact new set was already among the at most $B$ guesses. At most $B$ extensions qualify. Hence the expected number of strict drops is at least the term after one in (9), since $`s\le u-1-d`$. Complete each chain and concatenate. Every resulting chain has at most $`2^k-1`$ drops. This argument uses no assumption about supports or depth of NOT inputs.

If instead flags **add** guesses at fixed record, use a reversed segment, conditioning on its final size-$`s+d`$ subset. The starting subset is uniform among $`\binom{s+d}{d}`$ possibilities and must occur in the end menu on no change. Using segments only in the upper half gives the same order bound with $`\binom{\lceil u/2\rceil}{d}`$ in place of the denominator and $`d\le u/4`$.

For disqualifications with only a **superset** required, at most $`\binom{u-1-s}{d}`$ extensions per guess are covered, so the no-change probability is at most $`B C^{-d}`$. Taking $`d=\lceil\log_C(2B)\rceil\le u/2`$ gives $`k\ge\ell-\log_2(1+\log_2 B)-O_C(1)`$. Do not apply the sharper exact-set estimate to this relaxation.

## Matching active list scale for exact sets

At any $`1\le b\le u`$ subdivide each interval of $u$ weights into consecutive blocks of at most $b$ weights. Include that single finer raw rank in the joint selector in place of $r$, recovering $r$ by OR of its flags. The range is $`O(P/b)`$. On the chosen block let $`[a,h]`$ be the range of the total slack, $`h-a\le b-1`$. For each live color disqualify $T$ on either of the following positive tests

```math
 \exists i\notin T:\sigma_i\ge1,
 \qquad
 \sum_i\max(\sigma_i,{\bf1}_{i\in T})\gt h .                     \qquad (10)
```

Here $h$ is a known flag choice. Thresholds of $`\sigma_i`$ use the group choice flags and ordinary group thresholds. Unary sums of the truncated values up to $u$ suffice. On a live color the exact set survives, and the survivors are exactly the supersets $T$ of $`S_c`$ with $`|T\setminus S_c|\le h-\sum_i\sigma_i`$. Hence at most

```math
 B_b=\sum_{j=0}^{b-1}\binom gj
```

sets remain. Equivalently each survivor is realizable by additions to the current word **in count space** up to the block ceiling, except for groups with no missing port to raise. Those can also be checked from $c$ when tight. This assertion does not guarantee the sign after any addition.

For adding flags one may instead mark $T$ when $`T\subseteq S_c`$ and $`\sum_{i\in T}\sigma_i\ge a`$. Then at most $`b-1`$ loose groups are omitted and the same bound holds. Such flags do not directly serve as disqualifications. Both constructions work for every word, with $`\ell-\log_2 b+O_C(1)`$ NOTs and $`O_C(P^5)`$ physical gates in addition to the optional earlier tests. For instance use $`O(gP^2)`$ gates per color and guess for unary sums and comparisons, and choose $`c_C`$ small enough that $`J2^g\le P`$. This prices even the inactive guesses. The number of survivors need not bound the physical cost of the downstream branches.

For $`b=o(u)`$ this scale is necessary up to constants in the exponent. If $`k\le\ell-\log_2 b+K`$ with fixed $K$, use segments shorter than $b$ in (9). Take $`d=\lfloor\delta b\rfloor`$ with $`\delta\gt0`$ sufficiently small depending on $`C,K`$ and the cube density. For $`b\to\infty`$, if $B$ is less than half the denominator the lower bound exceeds $`2^K P/b`$. Thus

```math
 \log_2 B=\Omega_{C,K}(b\log_2(u/b)),\qquad
 \log_2 B_b=O_C(b\log_2(u/b)).
```

For $`b=\Theta(u)`$ the same argument with a sufficiently small fixed fraction gives $`\log_2 B=\Omega(u)`$, matched in order. In particular polynomially many active exact guesses in $u$ require $`k\ge\ell-O(1)`$ by taking a large enough **constant** $d$ in (9). At $`u=\Theta(\ell)`$, $`B=2^{O(\sqrt\ell\,L)}`$ requires $`k\ge\ell-L/2-O(1)`$, by taking $d$ a sufficiently large constant times $`\sqrt\ell`$. For $`B=2^{o(u)}`$ the excess above $`\ell-\log_2 u`$ is unbounded. Indeed otherwise a bounded excess on a subsequence would force $`\log_2 B=\Omega(u)`$ there. These lower bounds hold even with unlimited degree. The upper for the lists attains the stated scales at a fixed degree and supplies no decision by itself.
