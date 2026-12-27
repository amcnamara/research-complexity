# One source cannot produce many supported answers

**SCALE · candidate.** Use [the guarded source](https://github.com/amcnamara/research-complexity/blob/5c7b66a1619ec5eb7a5687129f8af64e00191fdf/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-guards/guards.md#parameters-and-exact-core) and [the two sufficient low tests](https://github.com/amcnamara/research-complexity/blob/5b4e906bb830ada9bc929f925a77de702f2cfeea/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-guarded/price.md#where-a-single-ordinary-graph-can-contribute-many-answers). A source here means one primary input or one gate output of the circuit. For any polarity, if **any** subset of uses of one source can give a supported answer, that source has only logarithmically many uses. This holds pointwise for every minimum circuit of the specified core, including unbounded fan-out at primary inputs. Two groups on the same source forced to the same value count as one.

## Setting

All logs are binary. Fix rational $`0\lt\mu\lt1/8`$ and fixed $`0\lt\epsilon\lt1/2`$. Use the prescribed growing lengths and thresholds

```math
 N=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad
 B=SL,\quad k=\lfloor L/16\rfloor,\quad c=S-2k-3 .
```

Use the original $`m=\lfloor(1-\epsilon)B\rfloor`$, $`a=\lceil\log m\rceil`$, $`d=n-a-4k-6`$ and $`q=2^{\lfloor(\log(\epsilon B/8))/2\rfloor}`$. The core $G$ has fields $`(Z,y,r_1,r_2,p)`$ of widths $`(d,1,1,1,a)`$. Use either fixed experiment $`\beta`$ or the fair mixture. For each, take $`q^2`$ independent fair seed bits and independently the uniform $m$-bit payload. Use the first strict crossing with the same lexicographic subset order, restarts, increasing points, scratch substitutions and high-to-low literals as the parent. Use its immediate predecessor including any unfinished point. Then $`C(G)=c`$ and the late paired choices are independent of the core. Nothing below selects a different representative. In the full table the input $z$ selects the unmasked or masked half. It is absent from $G$.

The terminal slice $T$ has $y=1$ and last $Z$. On it $`G=E_\beta(p)`$, one except for the value $`\beta`$ at final $p$. At $y=1$ the other entries are zero. Let $`G_0=G|_{y=0}`$ and $`\Delta=c-C(G_0)`$. The marker at $y=0$ and $Z$ beginning with $110$ is one. Thus $y$ is essential. Conversely use a multiplexer on $y$ with the final $Z$ test and $`E_\beta`$ to obtain

```math
 1\le\Delta\le d+a+4=O_\mu(L). \qquad (1)
```

Take **one** minimum graph for $G$, with binary AND and OR, unary NOT, free fan-out, inputs and output designation. Constant gates can be free or cost one. Simplify constants, repeated arguments and dead gates. None of these can hide an extra positive-cost gate in a minimum circuit for a nonconstant function. With free constants, unused constant wires have no effect. In particular each use of a wire feeds a distinct reader, apart from the output designation.

A clamp sets a chosen subset of the pins using a wire to a specified constant, recomputing all gates in order. All choices refer to the original graph. A result is **supported** when it is zero everywhere off $T$. Count different tables on the $`4\cdot2^a`$ addresses in $T$. Forcing the output pin itself gives at most the all-zero supported table. We can ignore this case when bounding nonzero answers.

## Rebuilding the original function

For a wire $w$ with $f_w$ gate readers and a value $b$, let $W$ be the Boolean function originally on that wire. Write $`D_b=G_0\land[W|_{y=0}=b]`$ and use free constants when pricing a constant table. We have the two bounds

```math
\begin{aligned}
 D_b=0 &\ \Longrightarrow\quad f_w\le\Delta+1+b,\\[0pt]
 f_w &\ \le\Delta+2+b+C(D_b).
 \qquad (2)
\end{aligned}
```

Indeed set $y=0$. Keep the computation of $W$ available but replace **all** uses of the wire in the original graph by $`1-b`$. Each reader is removed by propagation. There is no second copy of any ancestor. The resulting output $H$ agrees with $`G_0`$ wherever $`W=1-b`$, by forward evaluation. Therefore

```math
 G_0=([W=1-b]\land H)\lor D_b .
```

The mask uses at most one AND and $b$ NOTs. If $`D_b=0`$ the last OR is unnecessary. This proves (2) by minimality, with all base signals including $W$ evaluated at $y=0$. A wire with no readers satisfies the bounds directly. More generally replace $`\Delta`$ by $`\Delta+j`$ in the count of reader gates if starting from a circuit of size $`c+j`$.

Now **any** partial clamp of $w$ to $b$ leaves the old computation unchanged at every address with $W=b$. Support therefore forces $`D_b=0`$. By (2), even allowing all sources and both polarities, the number of distinct supported answers from one group on a fixed minimum graph is at most

```math
 1+2(c+n)2^{\Delta+2}=S^{O_\mu(1)} . \qquad (3)
```

This inference about all uses from a single successful partial change is stronger than charging the pins actually changed. If $W$ also avoids $b$ on the positive terminal entries, the same argument on the full domain gives $`f_w\le1+b`$.

## A quantitative obstruction for two sources

Let $u,v$ be distinct wires forced on some pins to $`b_u,b_v`$, respectively. Let $U,V$ denote their original values. Support requires

```math
 G_0\land[U=b_u]\land[V=b_v]=0. \qquad (4)
```

This uses only addresses at which neither intervention changes its pin. It also applies when the first wire feeds ancestors of the second.

For each $`i\in\{u,v\}`$ let $`E_i`$ denote the original positive set at $y=0$ on which wire $i$ already has its clamped value. The sets are disjoint by (4). On $`E_i`$ the other wire is the only one initially capable of making a change. A source with many readers thus forces a **complex disjoint part of the original positive set**, irrespective of whether the co-clamp uses many pins. In particular

```math
 C(1_{E_i})\ge f_i-\Delta-3,\qquad
 |E_i|\ge \frac{\max(0,f_i-\Delta-3)}{2n+1}. \qquad (5)
```

Use (2), then a disjunction of full address tests. Thus if both parts have complexity $`O_\mu(L)`$, the number of answers from the pair is polynomial even with no initial fan-out restriction. The same holds over all such pairs with a common constant, because there are at most $`(c+n)^2`$ ordered pairs. For superpolynomial variation with a fixed pair along a sequence, at least one of these parts must cost $`\omega(L)`$ after taking the larger at each length. One large part alone does not establish many answers.

[The primary-input test](primary.md) exploits (4) in the actual distribution. No part of (1)–(5) uses typicality.
