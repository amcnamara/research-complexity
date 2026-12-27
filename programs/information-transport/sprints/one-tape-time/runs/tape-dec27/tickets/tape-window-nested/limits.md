# Why changing the individual digit tests has limited effect

This comparison concerns a particular sufficient condition and schedule in [the upper bound](route.md). It permits arbitrary digit functions and uneven splits. The conclusion concerns that design choice. It gives no lower bound on arbitrary timed assemblies.

## A covering pool made of actual columns

Take $M$ different columns. At level $j$ choose a radix $`D_j\ge2`$. The address at trial $`(t_1,\ldots,t_k)`$ has digits

```math
f_{x,1}(t_1),\ldots,f_{x,k}(t_k),
\qquad f_{x,j}\colon [D_j]\longrightarrow[D_j].
```

Here $`[D_j]=\{0,\ldots,D_j-1\}`$. The functions can depend on the entire catalogue and column $x$. Only the dependence on trial coordinates is restricted. Require for every target column and each pool of at most $r$ other columns some trial whose full address misses that pool. This is weaker than separating from all potential pairs, since it tests only $M$ actual columns. A catalogue can have $M$ different first batch pairs, for example by using distinct initial $`\lceil h\rceil`$ bits.

Put $`P=\prod_j D_j`$. For any integer $`t\ge1`$, the condition implies

```math
M\le P^{t+1}
\quad\text{or}\quad
r\lt G=\prod_j\left\lceil\frac{D_j}{t}\right\rceil . \qquad (1)
```

Partition each level into as few groups as possible, with at most $t$ trial digits per group. Their products partition the trial set into $G$ boxes. Fix one box. A column's entire restriction to the box is specified by the function values on the selected groups, at most $t$ digits per level. There are at most $`P^t`$ restrictions. Thus at most $`P^t`$ columns are unique in this box. Across all boxes at most $`G P^t\le P^{t+1}`$ columns are ever unique. If $`M\gt P^{t+1}`$, choose one column never unique and in each box choose one different actual column agreeing throughout that box. Their union gives at most $G$ references covering the target at every trial. This proves (1). Different boxes can use different columns.

## Time consumed by the public reservation rule

Use the lexicographic schedule with the entire suffix range reserved on each change of its first digit, counting the initial and final trips as in the full spatial version of (4). Its exact iteration count is

```math
C=P\left(2+\sum_j(D_j-1)\right).
```

Indeed level $j$ has $`(D_j-1)\prod_{i\lt j}D_i`$ such changes and each charges $`\prod_{i\ge j}D_i`$. This counts the padding, even for a family whose actual moves are shorter.

Let $`\rho=\log_2 r\ge1`$, $`h=\log_2 M\ge16\rho`$, $`t=\lfloor h/(4\rho)\rfloor`$, $`b_*=\log_2(t/2)\ge1`$. Then

```math
\log_2(C/r)\ge
\min\{\rho,2\sqrt{\rho b_*}\}. \qquad (2)
```

If $`\log_2 P\gt2\rho`$ the first term suffices. Otherwise $`(t+1)\log_2 P\le h/2+2\rho\lt h`$, so $`G\gt r`$. Write $`d_j=\log_2 D_j`$ and $`d=\max_j d_j`$. Some $`D_j\gt t`$ since $`G\gt1`$. For each level,

```math
\log_2\left\lceil D_j/t\right\rceil
\le d_j-\min(d_j,b_*)
\le d_j(1-b_*/d).
```

For $`D_j\le t`$ the left side vanishes. Otherwise round up by at most a factor two. Summing gives $`\log_2(P/r)\ge (\log_2 P)b_*/d\ge \rho b_*/d`$. Since $`C\ge P 2^d`$, adding $d$ proves (2).

For example take $`h=\lfloor\sqrt N\rfloor`$ and $`\rho=\lfloor h^\alpha\rfloor`$ for any fixed $`0\lt\alpha\lt1`$. Here $`s=\Theta(h)`$ and $`b_*=\Theta_\alpha(\log s)`$. Even with uneven levels, (2) forces a factor

```math
2^{\Omega_\alpha(\sqrt{\rho\log s})}
```

above $r$. This matches the form of the excess in the upper bound on this range, up to constants in the exponent. It rules out $`N\,\mathrm{poly}(s)\,r`$ for this particular separation requirement with this reservation rule. The proof allows arbitrary coordinate functions and unlimited setup. It does require a single product of independent digit tests, the separation requirement itself and the stated travel reservations. Covering an address alone need not cover a step record, and may leave the assembly harmless. A prefix-dependent digit can also invalidate the count of restrictions on one box.
