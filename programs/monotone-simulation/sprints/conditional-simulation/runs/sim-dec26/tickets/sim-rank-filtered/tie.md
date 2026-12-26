# A paid test that decreases with the filtered count at fixed old data

Here $W$ denotes a local sum for the price argument only. Observe labels $i,j$ and write $U$ for the union of their open rows after removing $i,j$. Take the following Boolean wires on the whole graph.

```math
z_* = x_{ij},\qquad
z_{uw}=(x_{iu}\lor x_{ju})\land x_{uw}
\quad (u\notin\{i,j\},\ w\ne u),\qquad
W=\sum_e z_e=x_{ij}+\sum_{u\in U}\deg_X(u).
\qquad (24)
```

The wires increase with the graph. The sum $W$ is determined by the old profile. The wires together determine every new observation. They give both row memberships at each third vertex, its degree when observed and every edge internal to the observed union. In particular, **comparable graphs at equal $W$ have identical profiles**, since no wire can have changed.

## The two graphs

Observe $0,1$ on seven vertices. In both graphs use all six links from the observed pair to $`2,3,4`$. Use only the following additional edges.

| Graph | Further edges | Common degrees in label order | Induced count | Filtered at four |
| --- | --- | --- | ---: | ---: |
| $X$ | $`23,35,45,46`$ | $`3,4,4`$ | 1 | 0 |
| $Y$ | $`34,25,35,46`$ | $`3,4,4`$ | 1 | 1 |

Here $`uv`$ denotes the edge between labels $u$ and $v$. In both graphs the central bit is zero, there are no exclusive neighbors and $`W=11`$. All [the filtered counts (18)](price.md) other than $`J_4`$ agree. Consider the pair map

```math
[W\gt11]\lor\big([W=11]\land[J_4=0]\big).
\qquad (25)
```

It is graph-monotone by (24). Yet it is one on $X$ and zero on $Y$. Even access to **all** old profile functions at this pair and all positive threshold bits on the $`J_t`$ cannot express it by positive postprocessing of those features alone. The old values are identical and every new feature changes only upwards. Isolated labels extend the example to every larger order. It concerns a restriction on the inputs used for computing this pair map. The underlying raw edge bits permit a positive circuit, given next. [Enumeration](checks.md#the-price-test) through six vertices shows that seven is the smallest order where any $`J_t`$ varies at fixed old profile.

## Pricing a whole class of such cuts

Let $`m=1+(v-2)(v-1)`$ count the wires in (24), with multiplicities. Fix any $`0\le k\le m`$. Suppose an ordinary circuit on these $m$ inputs of size $s$ gives a desired Boolean function $g$ of the allowed profile on the tie $`W=k`$. Require no other correctness of this circuit. A wide class of graph-monotone pair cuts has the form

```math
[W\gt k]\lor\big([W=k]\land g\big).
\qquad (26)
```

All $z$ wires and the full and single-omission prefix tables cost at most

```math
v+m+2m^2+2m(m-1)^2
\qquad (27)
```

positive gates per pair, shared for every $k$ and every comparison. On the tie the threshold for $k$ ones omitting wire $z_e$ equals its complement. Use both signs of each ordinary gate by De Morgan duality, swapping wires at NOT gates. OR $`[W\gt k]`$ with the result AND $`[W\ge k]`$. This implements (26) in at most $`2s+2`$ further positive gates. In (25), for example, the ordinary code tests each common edge and the two row degrees directly from (24). It uses polynomial size. No assumption on ordinary HALF-CLIQUE enters that code.

This price extends to integer-valued pair maps. Let an ordinary circuit of size $s$ output $r$ bits coding an allowed local profile function $g$ with values from zero to $`2^r-1`$. At each $k$ apply (26) to each output bit using one shared dual circuit. Give bit $j$ weight $`2^j`$, starting at zero. Summing over $k$ gives exactly

```math
(2^r-1)W+g .
\qquad (28)
```

Indeed the lower indices all return the full value, the equal index gives $g$ and higher indices give zero. The extra positive cost per pair map is at most $`(m+1)(2s+2r)`$, supplying $`(m+1)r`$ weighted features. Use [the weighted threshold price](price.md#paid-combinations) for their sum across pairs. Thus a fixed polynomial degree for the ordinary local codes, their output lengths and the pool suffices. This construction pays for a specified family of increasing maps. The term in $W$ in (28) cannot simply be removed from the score.
