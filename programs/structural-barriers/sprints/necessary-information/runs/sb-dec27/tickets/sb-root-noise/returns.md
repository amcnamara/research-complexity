# Returning to a pair with constant reverse communication

**Candidate lemma for the [chain obligation](../../../../../../OBLIGATIONS.md).** The supplier can pay for polynomially small directional tails in the forward messages alone. The reverse messages need only a constant tail bound. To see why, we preserve a common set of edges on which every relevant return can be made **two steps at a time**.

The [power bound](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/proof.md#choosing-the-exponent-before-the-walk) charges the full table of supplier responses to possible reverse strings. Its [path test](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#returning-on-good-paths) compares a small probability of return at the end of a walk to the sum of directional failure probabilities along the walk. At that comparison a constant failure allowance in even one reverse message can swamp a rare return. We change the order of choosing the edges. We never require a likely end-to-end return.

## A finite deletion lemma

Let $`p(u,v)`$ be any finite joint law with positive marginals $`p_U,p_V`$ on their supports. Some edges are good, of total probability at least $`1-b`$. Let $`\mathcal A`$ be a family of at most $N$ subsets of the first support. Fix $`0\lt\lambda\le1`$.

There are a set $D$ of first vertices and a subgraph $J$ of positive good edges such that

```math
\begin{aligned}
p_U(D^c)&\le 2(b+N\lambda),\\[0pt]
u\in D&\ \Longrightarrow\space
\sum_{v:(u,v)\in J}p(u,v)\ge p_U(u)/2,\\[0pt]
(u,v)\in J,\quad u\in A\in\mathcal A
&\ \Longrightarrow\space
\sum_{u'\in A:(u',v)\in J}p(u',v)\ge\lambda p_V(v).
\end{aligned}
\qquad (1)
```

All first endpoints of $J$ lie in $D$. All weights and thresholds use the **original** law.

Start with all first vertices and the positive good edges. Repeat either operation whenever possible.

* If a retained first vertex has less than half its original mass remaining, discard the vertex and all its remaining edges.
* For a column $v$ and set $A$ with positive remaining mass below $`\lambda p_V(v)`$ in that column, delete all remaining edges from $A$ to $v$.

Each operation removes a vertex or a positive edge. A given $`(v,A)`$ can incur the second charge only once, since no edges are added back. All such charges sum to at most $`N\lambda`$. At the time a first vertex is discarded more than half its original mass is already missing. That missing mass came from initially bad edges or the column deletions, since discarding another first vertex deletes no edge of this vertex. Sum over the discarded rows. This proves (1) at termination, including for overlapping events and arbitrary tie breaking.

## Different precisions in the two directions

Let $`X,Y`$ have a finite joint law. Let $`f(X)`$ have norm at most one in a finite dimensional real Hilbert space. At deterministic transcript $C$ put $`U=(X,C)`$, $`V=(Y,C)`$. Define $`F_0=f(X)`$ and $`F_{j+1}`$ to be the mean of $`F_j`$ given the opposite side. Thus even indices are on the supplier and odd indices on the observer. Use $`K=10^{10}`$, $`\tau=10^{-14}`$. We will take $`N=n^2`$ for $`n\ge1`$ tiles. Set

```math
\theta_F=10^{-10}/n^2,\qquad
\lambda=4\theta_F,\qquad
\theta_R=1/8.
\qquad (2)
```

Use one designated forward block of $`O(\log(n+1))`$ bits per stage, chosen at the current law. There is a stopping transcript of total forward length $`O(\log(n+1))`$ and reverse length $`O(1)`$ for which the following hold.

1. Giving the observer the designated block of this stage increases the squared projection norm of $f$ by at most $`10^{-100}`$.
2. There is one set of good edges of $`U,V`$ with bad mass below $`10^{-24}`$. For each $`0\le j\lt 2K`$ and each unit direction $e$,

```math
\begin{aligned}
\Pr[\text{good},\ |\langle F_j-F_{j+1},e\rangle|\gt\tau\mid V=v]
 &\le\theta_F &&(j\text{ even}),\\[0pt]
\Pr[\text{good},\ |\langle F_j-F_{j+1},e\rangle|\gt\tau\mid U=u]
 &\le\theta_R &&(j\text{ odd}).
\end{aligned}
\qquad (3)
```

Both inequalities hold for every conditioning value on its support. The subscripts denote the **direction of communication** of the sketch. The walk starting at the supplier uses the second inequality first.

Here are the details of the modification to the [direction lists](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#lists-and-sketches). At each index and conditioning value separately, repeatedly remove the part of a directional deviation event above $`\tau`$ still present if its conditional mass exceeds $`\theta_j`$, where $`\theta_j`$ is the applicable bound in (3). List each chosen direction. The list length is at most $`1/\theta_j`$ by disjoint charging. Start each list from the full conditional distribution. Good edges avoid every removal. Thus (3) holds, also for directions outside the lists.

Send from the side holding the old $`F_j`$ the signs of

```math
\left\lceil8\pi^2\tau^{-2}\ln\!\left(\frac{2}{10^{-60}\theta_j}\right)\right\rceil
```

independent random hyperplanes on its lift to a unit vector with one extra coordinate. The opposite side knows its list and pads directions by zero. Disagreement occurs with probability angle divided by $`\pi`$, by rotation. The cosine of $`\pi`$ times the observed fraction estimates the scalar product. The bounded independent sample estimate and a union bound on the given list allow fixing the probes with simultaneous error at most $`\tau/4`$ outside input mass $`\beta=10^{-60}`$ for that index. All sketches use the old variables and no list is transmitted.

For a proposed extension by all sketches and the designated block, let $`a_j`$ be the mean squared change from $`F_{j+1}`$ to the conditional mean of the **old** $`F_j`$ on the extended opposite side. If $`m_j`$ is the mass removed for index $j$, then

```math
(\tau/4)(m_j-\beta)-2\beta\le\sqrt{a_j}.
```

Indeed the extended opposite side chooses the first listed direction whose estimated deviation from the old mean exceeds $`\tau/2`$ in magnitude, oriented to make it positive, using zero on no selection. Accurate estimates force selection on every removed edge and give deviation at least $`\tau/4`$ on every selection. The lower bound follows since the worst deviation is $-2$. Conditioning on the extended side and using Cauchy–Schwarz gives the upper bound.

The [bounded stage argument](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#a-bounded-number-of-stages) applies to arbitrary nested transcript extensions. It gives a stage with $`\sum_{j\lt2K}a_j\le10^{-100}`$ after an absolute number of stages. It makes no assumption of equal list lengths or equal precision. Retain the transcript **before** that extension. Part 1 follows by nested projection and the bound on $`a_0`$. Each $`m_j\lt5\cdot10^{-36}`$, giving part 2 by summation. The only sketches sent from the observer have odd index, hence absolute constant length. This proves both cost claims.

## Returning through the same set at every step

Use (1) for the good edges in (3) and at most $`n^2`$ events on $U$. By (2),

```math
p_U(D^c)\le2(10^{-24}+4\cdot10^{-10})\lt10^{-9}.
```

For **every** $`u\in D\cap A`$, $`A\in\mathcal A`$, two unit directions $`e,e'`$ and $`1\le k\le K`$, there is a single $`u_*\in D\cap A`$ with

```math
\big|\langle F_{2k}(u)-F_0(u_*),a\rangle\big|\le2k\tau
\qquad (a=e,e').
\qquad (4)
```

Start at $u$ and descend through indices $`2k,2k-1,\ldots,0`$. At a current even index $`2l\gt0`$ and first vertex $`u_0\in D\cap A`$ do the following.

* Choose $v$ with $`(u_0,v)\in J`$ so that the change to $`F_{2l-1}(v)`$ is at most $`\tau`$ in both projections. Under the original law given $`u_0`$ the available mass is at least $`1/2-2\theta_R=1/4`$, by (1) and the odd bound in (3).
* At this $v$ the edge just used witnesses that $A$ still meets the column. Choose $`u_1\in A`$ with $`(u_1,v)\in J`$ so that the change to $`F_{2l-2}(u_1)`$ is at most $`\tau`$ in both projections. Under the original law given $v$ the available mass is at least $`\lambda-2\theta_F=2\theta_F\gt0`$, by (1) and the even bound in (3).

Now $`u_1\in D\cap A`$ and the same two steps apply again. Summing changes proves (4). Each choice requires positive mass only. None of the forecasts are recomputed on $J$. The endpoint can depend on the directions, set, start and index. The retained rows are common to **all** these choices. The construction transmits no edge, direction or endpoint.
