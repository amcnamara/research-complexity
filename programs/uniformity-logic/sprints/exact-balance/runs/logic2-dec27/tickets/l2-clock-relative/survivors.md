# Many realized words avoid every trigger

CLOCK · [Weight comparison](switch.md) · [Columns](cuts.md) · [Integer checks](cycles.py)

The exponential bound on the total discarded by [the high-row test](switch.md) gives a safe selection rule. Even if an algorithm could tell exactly which multiplier words still have positive weight **after** that deletion, listing them would cost superpolynomial time. This holds on an infinite sequence of the actual clock widths. With the external irrationality estimate below it holds on every sufficiently large width, hence on any complete padded slice as well.

The earlier [returning block](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) chose between paths through six and one. The path through six is now discarded. Instead, put small shifts on either side of the wrap and interpolate slowly between them.

## Shifted slopes

Write $`\alpha=\log_6 2`$. Suppose a reduced fraction $r/h$ satisfies

```math
 1024\le h\le w/16,\qquad
 |\alpha-r/h|\le 1/(1024w).
 \qquad (1)
```

Index rows from zero. At every multiple of $h$ choose $`\delta_i`$ independently from $`\{-2,2\}`$ and interpolate linearly on the intervening integers. Include an extra multiple after the last row if necessary. Set

```math
 z_i=ir/h+\delta_i/w,\qquad x_i=6^{z_i-\lfloor z_i\rfloor}.
```

Each increment of $z$ differs from $`\alpha`$ by at most $`5/(1024w)`$ and lies between zero and one. Use $D$ for a step with unchanged floor, $N$ for a step increasing the floor. At a multiple of $h$ the outgoing letter is $D$ for the positive shift and $N$ for the negative one. The increment stays between one quarter and one half. Thus there are at least $`2^{\lfloor(w-1)/h\rfloor}`$ different words of length $w-1$.

The quantities $`z_i`$ are all at distance at least $`2/w`$ from an integer. At nonmultiples use coprimality and $`1/h-2/w\ge14/w`$. Consequently

```math
 1\le x_i\le 6^{1-2/w}\le 6-6/w .
```

The last inequality follows from $`1-e^{-u}\ge u/2`$ for $`0\le u\le1`$, with $`u=2\ln(6)/w`$. Write $`\eta=z_{i+1}-z_i-\alpha`$. On the chosen step $`q x_{i+1}=p x_i 6^\eta`$, so

```math
 |p x_i-q x_{i+1}|\le 12\cdot4|\eta|
 \le 240/(1024w)\lt 1/(3w).
```

Take horizontal prefixes $`P_i(k)=\lfloor kx_i+1/3\rfloor`$. Their differences are legal digits. The carries before shifting are $`pP_i(k)-qP_{i+1}(k)`$. The prefix rounding errors lie in $`(-2/3,1/3]`$. For $D$ their weighted difference lies strictly between $`-5/3`$ and $`4/3`$, and for $N$ strictly between $`-5/3`$ and $`7/3`$. The accumulated discrepancy is less than $1/3$, so these integer carries lie in $`\{-1,0,1,2\}`$. Neither endpoint was glued. The total of every row is at most $`6w-6`$. Thus every $D$ avoids (1) of the weight comparison, including at the last interface.

## Clock widths and multiplicities

There are arbitrarily large reduced denominators $h$ giving error at most $`1/h^2`$. Indeed among fractional parts of $`0,\alpha,\ldots,Q\alpha`$ two lie in one of $Q$ equal intervals. Subtract and reduce to obtain $`h\le Q`$ and error at most $`1/(hQ)`$. The denominators cannot stay bounded since $`\alpha`$ is irrational by prime factorization.

For each sufficiently large such $h$ choose the largest $j$ with $`w=T(j)+1=2j+4+(j+2)^d\le h^2/1024`$. Successive widths have ratio tending to one for fixed $d$. Therefore $`w\sim h^2/1024`$, satisfying (1). This gives $`2^{\Omega(\sqrt w)}`$ surviving words on these clock sides. The choice concerns the auxiliary count, including widths for which the encoded computation may reject.

**Optional uniform statement.** Use the estimate $`|\alpha-r/h|\ge h^{-9}`$ for all sufficiently large denominators from [Siefken, v2, Corollary 32](https://arxiv.org/pdf/1410.1572v2#page=27), attributed there to Rhin via Proposition 31. Take $`Q=\lceil1024w^{8/9}\rceil`$ above. Then $`h^8\ge Q`$, hence $`hQ\ge1024w`$ and (1) holds for all sufficiently large $w$. This gives $`2^{\Omega(w^{1/9})}`$ surviving words. This refinement takes the published preprint estimate as a premise. The clock subsequence and relative tail need no such estimate.

**Each surviving word has many fillings.** Within any array avoiding the trigger, divide the columns into disjoint triples and the nonterminal steps into disjoint groups of 15. In each resulting patch [fact 2](cuts.md) allows a unit change on one of the two internal seams. These independent changes preserve both external carries, every row total, the schedule and all terminal digits. Thus even a single surviving array gives at least

```math
 2^{\lfloor w/3\rfloor\lfloor(w-1)/15\rfloor}
```

fillings within that word before the terminal factor. This statement also holds separately for a triggering array without losing any of its trigger positions. A polynomial list of words could still have much larger individual weights. This lower bound gives no useful fraction of the whole without an upper comparison.

Run `python3 -B cycles.py` here. For $`r/h=665/1719`$ and $`w=27504`$ it checks the sufficient integer inequality $`1024w|2^h-6^r|\lt h\min(2^h,6^r)`$ for (1), using $`|\ln a-\ln b|\le |a-b|/\min(a,b)`$ and $`\ln6\gt1`$. It uses decimal powers only to propose rational slopes, then checks the needed digit-total deficits, compatibility of the four templates and all local error inequalities with integers. The result certifies at least 65,536 different words, each with at least 16,804,944 independent binary choices. This example illustrates the construction at an ordinary width. The clock subsequence is proved separately.
