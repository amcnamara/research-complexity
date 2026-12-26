# Simultaneous answers for induced hyperedge counts

Fix $`t\ge1`$, $`\sigma,A\gt0`$ and $`r\ge2`$ independently of length. Use the [fixed polynomial image seed](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/result.md#the-physical-model) $h$. Each observer $j$ returns an arbitrary increasing Boolean readout $`F_j`$ of at most $`m-\sigma k`$ slots. Each slot is constant or

```math
[e_H(x)\ge b], \qquad (14)
```

with its own simple hypergraph $H$ on the raw positions and integer quota $b$. Each edge has between two and $r$ vertices. In particular this includes arbitrary simple three-uniform hypergraphs. There is no common order or bound on overlaps across slots. Let the control $`g\le h`$ on all words be computed by at most $`n^A`$ positive binary gates. Only this control has a size bound for this comparison.

**Claim.** For every sufficiently large length there are words $`P,N`$ with

```math
h(P)=1,\qquad h(N)=g(P)=g(N)=0,\qquad
F_j(P)\le F_j(N)\quad (1\le j\le t). \qquad (15)
```

We prove this using the [core sequence](links.md#choosing-the-common-vertices) and [deletion rules](deletions.md) before assigning a common loser.

## Selecting possible holes

Fix $u$ sufficiently small for the [background minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) and [control bound](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons). Use [parameters (1)](links.md). Remove constant slots. For each observer let $`q_j(T)`$ count positions outside the protected first singletons in (10) at cutoff $T$. Each slot protects at most one, so

```math
q_j(T)\ge\sigma k,\qquad
\#\{\text{slots without protection in observer }j\}
\le q_j(T)-\sigma k. \qquad (16)
```

Suppose the claim fails on an infinite sequence of lengths. Fix $`T_0`$ sufficiently large for (11) and pass to subsequences successively for the fixed number of observers.

1. If some fixed $`T_j\ge T_0`$ has $`q_j(T_j)\ge\delta_j m`$ along a subsequence for a constant $`\delta_j\gt0`$, keep this subsequence and use local tests on **all** slots of observer $j$.
2. Otherwise $`q_j(T)=o(m)`$ for every fixed $`T\ge T_0`$. Set $`T_j=T_0`$, reserve the protected slots for (11) and use local tests on the rest.

Previous choices persist on further subsequences. Put $`q_j=q_j(T_j)`$ and take the corresponding $`q_j`$ positions as candidates. At most $`C_j q_j`$ slots are treated locally for a fixed $`C_j\ge1`$.

For each locally treated slot charge candidates occurring at rank $l$ in its **singleton list** an amount $`1/l^2`$. Larger cores carry no charge. Since the total is at most $`2C_j q_j`$, at least $`q_j/2`$ candidates have charge at most $`4C_j`$. Call them eligible. For each eligible $x$, let $`J_x`$ be the conjunction of the [local tests](deletions.md#local-tests-for-the-other-slots) for that observer. Every contributing occurrence costs at least a constant times $`D^{-2r}`$, since each singleton list has length $`O_r(D^r)`$. Thus each $`J_x`$ reads at most $`O_{j,u,r,T_j}(D^{3r})`$ bits and excludes $x$.

For product bits, increasing events have joint probability at least the product of their probabilities. For two events condition on the last bit and use induction, since both conditional probabilities are increasing with the bit. Iterate for any finite number. Thus the negative log bounds after (10) imply each eligible test passes with probability at least $`v=\min_j \exp(-4C_jB_{T_j})\gt0`$. This includes coincident bits in different tests.

Independently of the row experiment below draw disjoint lists $`H_j`$ of eligible positions of common length $`h_0=\lfloor\sigma k/(4t)\rfloor`$, choosing points uniformly among remaining eligible positions in observer order. At least $`q_j/4`$ choices per draw remain, so

```math
\Pr[x\in H_j]\le4h_0/q_j. \qquad (17)
```

For any fixed lists, each passing fraction has mean at least $v$, so reaches at least $`v/2`$ with probability at least $`v/2`$. By positive association of these events, all reach that fraction with probability at least $`(v/2)^t`$.

## Embedding on one background

Set $`a=(t-1)2^t+1`$. Sample a sufficiently large fixed number $L$ of independent images $`Y_i`$ of uniform polynomials of degree below $c$, with union $U$, independently of the product background $R$. With probability $`1-o(1)`$ the [overlap estimate](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [common minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md#one-common-minimization) and [background extension](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) give the following objects.

* There is a set $`R\subseteq X\subseteq R\cup U`$ with winning witnesses $`W_i\subseteq X`$ of size at most $k$.
* The private sets $`K_i\subseteq (Y_i\cap W_i)\setminus R`$ have size at least $`k/3`$ and avoid every other witness. Varying just their points inside $X$, acceptance is equivalent to keeping at least one entire private set.

Choose these objects using the original background and images alone, using empty sets on failure in the estimates. Apply one fresh uniform invertible affine map to all objects. Use primes for their images. This preserves the seed by postcomposition. The [embedding, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) applies by the passing fractions, $`h_0=\Theta(k)`$ and polylogarithmic supports. It permits every sufficiently large subset of each successful image, so the witness choices can precede the map. For any fixed lists, with probability at least a constant $`\kappa\gt0`$ one can retain $a$ rows with

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1\quad (1\le j\le t).
\qquad (18)
```

This uniform lower bound survives averaging over the lists. The [positive transfer for a fixed union](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) conditional on $`R'`$ gives, as in [the earlier estimate (13)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md#one-outcome-with-all-the-comparisons),

```math
\Pr[g(R'\cup U')=1]\le m^c(2u)^{\lceil k/2\rceil}+O(m^{-2})=o(1).
\qquad (19)
```

Indeed the images and background retain their original independent joint law. Use the transfer on $`z\mapsto g(R'\cup z)`$ for fixed $`L,u`$ with $`\log n=o(c)`$. On the union of two independent masks, use $`g\le h`$ and a union bound over the polynomials. The choice of $u$ is possible by $`c\log m=O(k)`$.

## Two hits and an independent list

All upper bounds here are **unconditional** on (18). The global events (7) and the lower tails for (8) have already been handled with error $`o(1)`$. Fix one of the locally treated slots, a row $i$ and its cores. A specified pair of distinct positions lies in $`W'_i`$ with probability at most $`k(k-1)/(m(m-1))=O(1/m)`$ by conditioning on the original sets. The two applications are as follows.

* A fixed core of size at least two is full on $`W'_i`$ with probability $`O(1/m)`$. Independently, its chance of meeting $`H_j`$ is at most $`4rh_0/q_j`$ by (17).
* A terminal hypergraph of size at most $`L_0`$ has an induced edge on $`W'_i`$ with probability $`O(L_0/m)`$, since every edge has at least two points. Independently its vertex union meets $`H_j`$ with probability at most $`4r L_0 h_0/q_j`$.

There are $`O_r(D^r)`$ cores per slot. Summing over the slots and rows bounds the probability that (12) fails for any listed hole by

```math
\sum_j L C_j q_j\cdot O_r\!\left(
 \frac{(D^r+L_0^2)h_0}{m q_j}\right)
=O\left(\frac{D^r+L_0^2}{k}\right)=o(1). \qquad (20)
```

The lists can be exposed first for (18) and last for (20) in the same product space. The factor $`q_j`$ cancels even when very few positions are available. No bound on the number of times a given pair occurs across different slots is used.

## Reserved slots

For the second class of observers, fix any larger constant $`T\ge T_0`$. Among their reserved slots, those losing protection at $T$ number at most $`q_j(T)=o(m)`$ per observer. Apply (11) at $`T_0`$ on that set for cost $`o(1)`$. For the rest apply (11) at $T$ on at most $m$ slots per observer. The limsup probability of any off-vertex pass on reserved slots across our fixed number of rows is therefore at most

```math
O_{u,r,t,L}(T^{-1/r}). \qquad (21)
```

The reserved slots were fixed at $`T_0`$, and the core lists and the hypergraphs avoiding the first singleton do not depend on $T$. In particular $L$ and $`\kappa`$ are already fixed. Sending $T$ to infinity gives error $`o(1)`$.

## One losing word for all answers

Fix an outcome in (18) outside the exceptions. Disable each unretained row by deleting its private set from $`X'`$. For any assignment $`f:[a]\to[t]`$ also delete $`x_{i,f(i)}`$ on each retained row. The resulting $`N_f`$ loses, contains $`R'`$ and retains $`W'_i\setminus\{x_{i,f(i)}\}`$ for every retained $i$. All these words and witnesses have $`g=0`$ by (19). For $`j=f(i)`$ the designated observer has every slot ordered from $`W'_i`$ to $`N_f`$ by (13), or by protection and (21). Thus

```math
F_{f(i)}(W'_i)\le F_{f(i)}(N_f). \qquad (22)
```

Color the witnesses by the vector of all $t$ answers. Some color has at least $t$ witnesses. Give a different witness of this color to each observer and complete $f$ arbitrarily. Any one of the same-color witnesses and this one $`N_f`$ give (15) by (22), contradicting the assumed subsequence. This last step is the [common color argument](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md). The order on all supplied data for a given observer may use a different witness from that used by another observer. The order of **answers** is simultaneous.
