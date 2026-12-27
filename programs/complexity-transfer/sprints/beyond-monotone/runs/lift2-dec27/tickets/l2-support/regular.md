# Four-regular hosts with no embedding loss

A family for the [forcing criterion](proof.md). This is a hand argument from the same fixed-alphabet leaf premise. It avoids the large-minor theorem on hosts we may construct. The assertion for every host retains its logarithmic loss.

**Quantifiers.** For every sufficiently large multiple of six $t$ and every $`k\ge0`$ there is a simple four-regular graph with expansion bounded below by one absolute positive constant, a single charged vertex, $`v=\Theta(2^kt)`$ vertices and $P=16v$ ports. Every separator of the two closed images with at most $k$ NOTs has size $`2^{\Omega(v/2^k)}`$. In particular one arbitrary NOT still costs $`2^{\Omega(P)}`$ along the family for $k=1$. These graphs may depend on $k$ and $t$. The exponent constant and expansion bound do not.

## Completion

Take the subcubic guest with $`L=2^{k+1}-1`$ leaves in the projection proof. For each of its $n$ vertices $w$ make $`4-d_w`$ requests for attachments. Their total $r$ is even and satisfies $`n\le r\le 3n`$. Take a disjoint simple cubic graph on $r$ vertices of edge expansion at least $`\delta=1/4096`$ as justified below. Match its vertices bijectively to the requests by new edges. This makes every degree four. Leave the single charge at the source. The original graph is still a subgraph and its new incident edges can all have constant address and table zero.

Take a cut with smaller side of size $s$. Choose the side with at most half the cubic vertices, even when this side has more than half the total order. Write $u$ for its order and $a$ for its number of cubic vertices. The boundary contains at least $`\delta a`$ cubic edges. Its $u-a$ guest vertices request at least $u-a$ links, at most $a$ of which can end inside. Consequently the boundary is at least

```math
\max\{\delta a,u-2a\}\ \ge\ \frac{\delta u}{2+\delta}
\ \ge\ \frac{\delta s}{2+\delta}.
```

The number of tuple centers is $Lm$ with $`m=tq^3+q^2`$ and $q$ fixed. Thus $`Lm\le n\le L(7m+1)`$ and $`v=n+r=\Theta(2^kt)`$. Apply the first-NOT argument directly with this guest to get size at least $`M\ge 2^{\Omega(t)}`$. This also gives a growing example. Take $`t=6\lceil k\log_2 k/6\rceil`$ as $k$ tends to infinity. The bound is then superpolynomial in $P$, and

```math
k=\log_2 P-\log_2\log_2 P-\log_2\log_2\log_2 P+O(1).
```

## Cubic graph at the required order

Here is a version of the [earlier cycle and matching count](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) for **all** shore sizes, so no density-of-orders premise is needed. Fix a perfect matching on $r$ vertices and add a uniform Hamilton cycle. For $`1\le s\le r/2`$ put

```math
B_s=\sum_{j\le\delta s}\binom rj
\le (er/(\delta s))^{\delta s}.
```

For the inequality weight by $`(\delta s/r)^j`$ and bound the binomial expansion by $`\exp(\delta s)`$. The number of sets of size $s$ splitting at most $`\delta s`$ matching edges is at most $`B_s\sqrt{\binom rs}`$. For $j$ split edges there are $`2^j\binom{r/2}j\le\binom rj`$ ways to choose their included endpoints. For the remaining whole edges the count is zero for a parity mismatch and otherwise at most

```math
\binom{r/2}{(s-j)/2}\le\sqrt{\binom r{s-j}}\le\sqrt{\binom rs}.
```

The squared count embeds in the choices of $s-j$ positions in two equal halves. For each fixed set, at most $2B_s$ circular membership strings have at most $`\delta s`$ transitions, by specifying the first bit and the changes. All $`\binom rs`$ strings of weight $s$ are equiprobable in a random cyclic ordering with a marked start. Hence the probability of a bad shore of this order is at most

```math
\frac{2B_s^2}{\sqrt{\binom rs}}
\le 2\left[(e/\delta)^{2\delta}(s/r)^{1/2-2\delta}\right]^s .
```

Here $`\binom rs\ge(r/s)^s`$. The bracket is below $3/4$ uniformly and tends to zero for each fixed $s$. Summing gives $o(1)$ by a geometric tail and a fixed finite prefix. Meanwhile the probability that no cycle edge repeats a matching edge is at least

```math
\sum_{j=0}^3(-1)^j\binom{r/2}j 2^j\frac{(r-j-1)!}{(r-1)!}
\ \longrightarrow\ 1-1+\frac12-\frac16=\frac13
```

by inclusion-exclusion truncated at three and contraction of the specified disjoint edges. Therefore simplicity and expansion hold together for all sufficiently large even orders. For the original leaf, expansion $`\delta`$ alone would give middle boundary $`\delta t/3`$ before subdivision, also sufficient with changed constants.


## Port replay

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/ports.py`. The [replay](ports.py) uses a subdivided $`K_4`$ with two addresses per edge at each leaf and subdivides every fifth guest edge once before completion. The finite core uses a cycle and opposite pairs. These tests concern the projection alone. They do not use a lower bound on the core expansion or leaf complexity.

| Levels | Leaves | Host vertices | Literal ports | Column identities |
|---|---|---|---|---|
| 0 | 1 | 729 | 36 | 3,258 |
| 1 | 3 | 2,177 | 108 | 19,524 |
| 2 | 7 | 5,079 | 252 | 136,728 |

Each row covers three charge choices, one at the source, one at an unused core vertex and a three-vertex charge pattern. The code enumerates all active subtrees of each sign. For a fixed positive subtree, the reached tuple at any one vertex depends on at most one active leaf's address assignment. This locality is asserted before using the same 128-bit set of address assignments for each leaf. At every designated port its set of reaching assignments must equal the corresponding positive literal. Other reachable ports become constant one.

For each negative subtree, store the incident parity error at every reached port as a constant plus a linear form with distinct variables for the entries in each leaf table. At constant-one ports require the zero form. At designated ports require the source error form, zero when the leaf is inactive. Equality of forms covers the full product of Bob inputs. Unreached ports wired to zero impose no condition. Omitting the charge correction violates a constant-one check. Falsely activating the data of an idle Bob leaf violates a designated-port check at both positive depths.
