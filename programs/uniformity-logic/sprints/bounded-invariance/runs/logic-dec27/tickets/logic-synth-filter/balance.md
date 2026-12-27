# Why an earlier graph cannot use a later acceptance

Use the [packing rules and notation](packing.md). The machine and all site rules are fixed. Take a nonnegative transition bound $V$. Define

```math
\begin{aligned}
 t &=\min\{u\ge t_0:R\mid u,\ 2^u\ge j(V)+1\}, & s&=2^t, & H&=Rs,\\[0pt]
 M&=2^{H-c}, & S&=S(V), & Y&=\lfloor M/S\rfloor,\qquad N=CM-HY .
\end{aligned}
```

We prove equivalence between acceptance through $V$ and a passing graph through $N$. Passing means at least $`\max(1,\lceil n/2\rceil-\lfloor n/L\rfloor)`$ starts of each sign on one graph, with $`L=\lceil\log_2(n+1)\rceil`$. Lowercase $m$ always denotes the actual checked site count, which can differ from $M$.

## Prices and realization

We have $`H^2\le S\le 2^{3s}`$ and $`M\ge2S^2`$. For the upper bounds use $`B\le H^2`$, $`j(V)\le s-1`$, $`c\le s`$ and $`H^2\le 2^{2s}`$ since $`s\ge c\ge 2^{40}R`$. For the lower bound on $S$ at $`t=t_0`$ use $B$. Otherwise $`j(V)\ge 2^{t-R}`$ by minimality. For $`t\ge 2R`$ we have $`2^{t-R}\ge60+t`$ since $`2^R\ge 60+2R`$ and the left side doubles with each increment of $t$. Thus $`4^{j(V)}\ge H^2`$. In particular

```math
 H\le S\le Y\le M/H^2,\qquad 2^{H-1}\le N\lt 2^H .
```

Use the [parent's exact realization](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/local.md#charging-fillers) with $`h=2^t-(c+t)/R\ge1`$, $`r=2^{Rh}`$, $`M=rs`$. It has $r$ terminals and a complete forest of height $t$ under each, also using $M$ sites. For any accepting time $`v\le V`$, place $Y$ copies of the same history with minimum height at distinct terminals. This fits because $`Y\le r`$ and $`YS(v)\le M`$. Give the bit exactly to the $s$ sites under each selected terminal including itself. In the independent computation field the other roles can use arbitrary distinct sites off the selected roots. The order of the $B$ sites of each run and their incoming links from the roots give a partial injection, as do the links from active cells to their extras. Fill unused permutation entries by arbitrary bijections on the remaining sets.

All checks pass. There are $`n=CM-RsY=N`$ vertices, $`L=H`$ and

```math
 b=n/2-Cr/R+Y=n/2-n/H .
```

Indeed $`n/H=Cr/R-Y`$ is integral and $n$ is even. This gives the required two counts, including the exact floor.

## Two upper bounds on actual sites

Suppose a graph passes through $N$ but there is no acceptance through $V$. It has $`m\ge1`$ since there is a true start. Let $`p=\log_2(Cm)`$. We have $`c-1\le L\le H`$ and $`L\ge\log_2 m`$ since $`n\ge(C-R)m\ge Cm/2`$. Let $r$ count time sites left after removing the sources of retained complete clouds as in the [parent's time bound](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/local.md#retaining-whole-clouds). That bound uses the [transition inequality on arbitrary subsets](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/entropy.md#statement-on-an-arbitrary-finite-set). The old tests are still required at all good sites, including the redundant neighboring cloud tests, so with $`K=64A`$ we have

```math
 a\le r\le a+d,\qquad Rm\le rp+KLd . \qquad (1)
```

Here and below a term multiplied by a zero count has the continuous value zero. We also need a second bound when $`r\gt0`$. Put $`x=Rm/r`$, $`w=x/H=m/(rs)`$. Then

```math
 Rm\le r(p+\psi(w))+KLd,\qquad \psi(w)=2(w-1)-\log_2 w . \qquad (2)
```

To see the difference, recall the [forest estimate](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/local.md#the-smaller-logarithm-from-a-binary-forest). Each terminal with all descendants good contributes $u$ marked tree nodes and takes $`2^u`$ sites. These disjoint trees number at most $r$. On powers of two we have

```math
 u\le t-2+2\cdot 2^u/s .
```

For $`u\le t-2`$ this is immediate, for $`u=t-1,t`$ it is equality, and above $t$ the right side grows by at least two per step. Thus these marked nodes total at most $`r(t-2)+2m/s`$. All other marked nodes together contribute at most $`(3(\lfloor\log_2 m\rfloor+1)+1)d`$ by the same damaged-chain count. It charges a nearest failed descendant by distance, and the remaining good segments by their first failed parent or damaged terminal. This count also covers parts without a dummy. Using this replacement in the parent's filler receipt bound and retaining the same $`32ALd`$ error for time sources gives

```math
 Rm\le r\log_2 r+cr+r(t-2)+2m/s+KLd .
```

Indeed the additional errors fit in $`cd+12Ld`$ with $`c\le2L`$. This is (2). The new bound detects ratios just below a power of two.

## What a false positive would cost

Every clean computation would have time $`v_i\gt V`$. Hence its dummy has $`u_i\ge t`$ by the level check and the definition of $t$. With $q$ clean roots and $z$ short sites define

```math
 Z=Rz\ge Hq,\qquad D=Z-Lq\ge0 .
```

In particular a root that merely advertises a short computation cannot count toward $q$. The [vote inequality](packing.md#vertices-and-votes) and $`L(n/2-b)\le n`$ imply

```math
\begin{aligned}
 Rm &\ge La+\frac{RL(C-R)}{2C}d
       +\frac{R}{C}(Z-Ly)+\frac{R}{C}(L/2-1)\xi\\[0pt]
    &\ge Lr+RLd/3+(R/C)D . \qquad (3)
\end{aligned}
```

For the second line use $`a\ge r-d`$, $`y\le q+2d`$, $`R\ge 24`$, $`C\ge 12(R+4)`$. Together (1) and (3) force $`r\gt0`$ since $`R/3\gt K`$ and $`m\gt0`$. They also give

```math
 r(p-L)\ge RLd/4+(R/C)D,\qquad
 L\le x\le L+2(p-L) . \qquad (4)
```

Indeed $`K\le R/12`$, so $`KLd\le r(p-L)`$. We now know $`e=Cm-2^L\ge0`$. Since $`n\lt2^L`$, $`e\lt Z`$. Using $`2^L\gt n\ge Cm/2`$ and $`\log_2(1+u)\le2u`$ for $`u\ge0`$ gives

```math
 0\le p-L\le4e/(Cm),\qquad D+CLd/4\le4e/L . \qquad (5)
```

The last step uses $`r\le Rm/L`$ in (4). Thus $`(L-4)Z\lt L^2 q`$. It follows that $`q\gt0`$ and

```math
 Hq\le Z\lt(L+5)q,\qquad
 p-L\lt\frac{4(L+5)}{CS}\le \frac{1}{64H} . \qquad (6)
```

Here $`L\gt 20`$, each clean history needs at least $S$ sites, $`S\ge H^2`$ and $`C\ge512`$. In particular the entire error permitted by excess vertices is small even when there are many roots.

## Excluding the last few smaller denominators

If $`L\lt H`$, (4) and (6) give $`H\lt L+5`$ and

```math
 99/100\le L/H\le w\le (L+1/2)/H\le 1-1/(2H).
```

On this interval $`\log_2 w\ge(5/3)(w-1)`$ by the derivative bound on $`[99/100,1]`$ using $`\ln 2\ge2/3`$ (integrate the tangent to $`1/x`$ at $`3/2`$ from one to two). Therefore $`\psi(w)\le-1/(6H)`$. Substituting (2) for (1) in the lower comparison (4) gives $`p-L+\psi(w)\ge0`$, impossible by (6). So $`L=H`$.

## Exact packing within a single denominator

Now $`e=C(m-M)`$. From $`n\le CM-HY`$ and (5),

```math
 e+HY\le Z=Hq+D,\qquad D\le 4e/H .
```

Thus $`q\ge Y`$ and $`e\le 2H(q-Y)`$. By strict increase, each clean later history needs at least $`S+1`$ sites. Since $`Y\ge S`$, even $Y$ such histories already exceed $M$ regardless of the remainder. More precisely

```math
 m\ge q(S+1)=(Y+1)S+(q-Y)S+q-S\gt M+(q-Y)S .
```

This gives $`e\gt CS(q-Y)\ge 2H(q-Y)`$, the contradiction. This step is why the capacity test allows a history to use only a small fraction of the available graph. An increase of one in its site cost must change the **integer** packing count.

The argument requires a lower bound on the first passing size for the proposed cut, without any claim that larger passing sizes are unique or have an intact encoding.
