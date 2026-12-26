# Wire the common law directly, including one fixed upper gap

Keep [the signed model (1)](threshold.md) at order $V$, and the **same** law $`\mu`$ with atoms at most $`1/m`$. Suppose $`R_H(\mu)\le\varepsilon`$, with signed size $s$. Require rejection on every genuine false input of weight $`w+g\le N`$. No promise is needed at intermediate weights. For an increasing target $f$ on $`r\ge1`$ old bits with the [transversal certificate](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#a-separate-pair-of-parts-for-each-input) of size $L$, assume

```math
V\ge\max(2048r,256L),\quad m\ge2^{27}r^2,\quad
0\le\varepsilon\le1/1600,\quad 0\le a\le r,\quad a+g\le m/800.
\qquad (11)
```

A positive circuit accepts every true input of weight $a$ and rejects every false input of weight at most $`a+g`$, with size at most

```math
S(a)=(s+1)\left\lceil 2(r+1)\exp(1600(a+g)\varepsilon)\right\rceil
  \sum_{j=0}^h\binom rj,\qquad
h=\min\{r,\lfloor2^{28}r^2\varepsilon\rfloor\}.
\qquad (12)
```

This uses the original mass in **both** charges. First passing to a uniform set can lose a factor of order $`\log(N/m)`$ even at half the support. In particular a condition $`g\varepsilon=O(\log N)`$ alone would then only give an $`O(\log^2 N)`$ estimate in the exponential by that argument. Equation (12) keeps the given gap.

## Find positions at several weight scales simultaneously

We need disjoint data sets $`U_1,\ldots,U_r`$ and a disjoint reserve pool $P$ with

```math
\mu(U_i)\ge 1/(2^{27}r^2),\qquad \mu(P)\ge1/400.
\qquad (13)
```

As in [the earlier unweighted split](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/endpoints.md#retain-both-kinds-of-edges), the fixed ones must number $`w-a`$. Setting one arbitrary link in each $`U_i`$ for $`i\in x`$ high must give HC value $`f(x)`$, for every choice of the reserve edges. All other data positions stay zero.

**Split the vertices.** Take a uniform subset of $`\lfloor V/4\rfloor`$ spare vertices and let $A$ be the rest. For distinct ordered edges, the first is internal to $A$ with probability at least half. Given this, the second crosses the split with probability at least $`1/5`$. For incident edges the last endpoint suffices, and for disjoint edges each of two orientations contributes at least $`(1/5)(2/3)`$. The expected product of the internal and crossing masses is therefore at least $`(1-\sum_e\mu_e^2)/10\ge1/12`$. Fix a split achieving this. The internal mass $W$ and crossing mass are each at least $`1/12`$.

**Pack data in the internal graph.** Let $`B=W/(2^{22}r^2)`$, which exceeds the first bound in (13) and dominates every atom. Use weighted degrees on the internal graph.

* If some degree is at least $`W/(16r)`$, keep the heaviest $`\lfloor V/256\rfloor`$ neighbors of that center, including zero weights if needed. They retain at least $`1/512`$ of its degree. Greedily form $r$ disjoint groups of leaves, stopping each when mass $B$ is reached. Each consumes at most $`2B`$, and $`2rB\le W/(16r\cdot512)`$. The single center and the leaves occupy at most $`V/128`$ vertices.
* Otherwise sort vertices by decreasing degree and deal cyclically into $`G=1024r`$ groups. Each group has degree sum at most $`W/(16r)+2W/G`$, since after the first round each degree is at most the preceding full round's average. Discarding up to $`2r`$ groups loses less than $`W/2`$. Thus some pair of remaining groups, possibly equal, carries at least $`W/(2G^2)`$. For an internal group cut it into two parts retaining at least half the mass by averaging. Keep the resulting bipartite set of mass at least $`W/(4G^2)=B`$ and discard its one or two groups. Repeat $r$ times. The data use at most $`2r\lceil V/G\rceil\le V/256`$ vertices.

For clarity, a certificate is a transversal clique in a fixed multipartite graph. For each input there are waiver alternatives, each compatible if the clique avoids a specified forbidden set. A transversal demands a bit precisely when none of its alternatives is compatible. Some transversal must demand only bits in $x$ exactly when $`f(x)=1`$. Count all certificate vertices and alternatives in $L$.

In the bipartite case give each selected pair two independent parts. Use just the selected bipartite positions between ordinary vertices of the two parts, fixing every unselected pair there to zero. For the star use one common right singleton and $r$ distinct left parts. In both layouts add the alternatives on the left, connected to the right and compatible with exactly the allowed certificate vertices. All unspecified links across different parts incident to these data parts are high. A demanded bit requires a live high link. A waived bit can use its alternative. These choices work simultaneously, even at the shared center.

**Keep enough reserve mass after fixing the weight.** There are at most $`V/64`$ vertices so far, all in $A$. Write $p$ for their part count and $e$ for their excess over the part count. Choose $`K-p`$ new fully joined singleton parts uniformly without replacement from the remaining vertices of $A$, marking two as excluded. This fits since $`K+e\le13V/25`$. All $`z=V-K-e`$ unused vertices are independent spares. Allow spare links to every nonspecial part, omitting both excluded singletons. Even with all such links high, a spare cannot belong to a clique of order $K$.

A crossing edge to an existing part is available. For any other crossing edge its endpoint in $A$ becomes a nonexcluded singleton with probability at least $`(K-p-2)/V\ge12/25`$. Fix the singletons retaining available crossing mass at least $`1/25`$ by averaging.

Let $c$ count fixed ones before adding spare links. For each spare keep one representative link per nonexcluded part for adjusting weight, giving $`Q=z(K-2)`$ such links. As in [the shift calculation (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously), $`c+r\le\binom{K+e}2\le N/3`$. Also

```math
c+\frac{15}{16}Q\ \ge
\binom{K-p}2+\frac{15}{16}z(K-2)\ \ge\ 2N/3.
```

Indeed $`K-p-1,z\ge12V/25`$ and $`K-2\ge49V/100`$ in (11). Set the lightest $`w-a-c`$ representative links high. This uses at most $`15/16`$ of their number and at most that fraction of their total mass. All still-zero allowed spare links, **including the nonrepresentatives**, form $P$. Since the representatives are a subset of all available links, at least a sixteenth of the total available mass remains. This proves (13).

## One list, safe on every false graph

Independently choose $`u_i`$ with law proportional to $`\mu`$ in $`U_i`$. Independently of the data choose $`a+g`$ reserve edges successively from $P$ without replacement, proportional to remaining mass. At each step pay for no decision gates. All choices become constants of the wiring. For one draw buy **every** mask $`J\subseteq[r]`$ with $`|J|\le h`$. Use [the two rails at every occurrence](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/slots.md#one-wired-copy).

| Position | Rails |
|---|---|
| Chosen data link with $`i\notin J`$ | $`(x_i,0)`$ |
| Other data, including masked links | $`(0,1)`$ |
| Drawn reserve | $`(0,0)`$ |
| Everything else | Fixed value and its complement |

On an old false input with $`|x|\le a+g`$ the positive graph remains false after deleting the masked bits. Raise $`a+g-|x\setminus J|`$ drawn reserve edges to reach exactly $`w+g`$. This is still false. Both wired rails are bounded by its genuine rails. Positivity of $H$ in those rails proves simultaneous rejection by every paid copy.

On a true old input of weight $a$, expose only $`(u_i:i\in x)`$. This determines the unmasked low graph $Y$ with reserve off, and hence a chosen proof of price at most $`\varepsilon`$. Take the proof to be fixed for each $Y$. Write $T$ for its requests. A present live position cannot be in $T$. Each absent position is still an independent draw within its own set since **the entire set is zero in the revealed graph**. The conditional expected number of conflicts is

```math
\sum_{i\notin x}\frac{\mu(U_i\cap T)}{\mu(U_i)}
   \le 2^{27}r^2\varepsilon. \qquad (14)
```

With probability at least half, the conflict indices form a paid mask by Markov's inequality and the choice of $h$. The reserve always has remaining mass at least $`1/400-(a+g)/m\ge1/800`$ up to the last draw. Even given every preceding miss, the chance of hitting $T$ next is at most $`800\varepsilon`$. Consequently the conditional probability of avoiding all its requests is at least

```math
(1-800\varepsilon)^{a+g}\ge\exp(-1600(a+g)\varepsilon).
\qquad (15)
```

The last estimate uses $`\log(1-z)\ge-2z`$ for $`0\le z\le1/2`$. [Lean checks](Reserve.lean) cover the sum inequality and the weighted recursion for the first bound in (15). The events for the hidden data and reserve are conditionally independent. On both successes take the conflict mask. It changes no high bit, keeps the entire positive input $Y$, and supplies every requested negative. This copy accepts.

The number of draws in (12) gives failure at most $`e^{-r-1}`$ per old low yes. Union over at most $`2^r`$ such inputs. Wire one successful list and pay a binary OR, as charged in (12). No proof selection, law description or computation of random real numbers is needed in the resulting circuit.

## Lengths, intervals and one degree

Assume eventual ordinary native HC size at most $`N^A`$. The **additional** hypothesis supplies one signed answer of size $`s\le N^C`$ and a common law with $`m\ge N^\beta`$, $`\varepsilon\le N^{-\gamma}`$ at every sufficiently large $V$ for fixed $`C,\beta,\gamma\gt0`$. Use $`0\lt\beta\le1`$. The low yes condition is as above. For soundness take one of the following.

* Genuine rejection on every false graph in $`[w,w+D(V)-1]`$ where $`D(V)\to\infty`$.
* Genuine rejection on every false graph at the **single specified** weight $`w+g(V)`$, where $`g\to\infty`$, $`g\le m/1024`$ and $`g\varepsilon\le B_0\log N`$ for a fixed constant $`B_0`$.

At old native order $v$ take $`r=\binom v2`$ and $`V=\lceil r^b\rceil`$ with $`b=2/\min(\beta,\gamma)`$. The [HC certificate](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#a-separate-pair-of-parts-for-each-input) uses $`L=\lceil v/2\rceil v+2r`$ vertices and alternatives. It lists one vertex in each clique part with distinct names and lets each old edge be waived by omitting one endpoint. Here $`N=\Theta(r^{2b})`$, $`m/r^2\to\infty`$ and $`r^2\varepsilon\to0`$, giving (11) and $`h=0`$ eventually.

In the interval case set $`d=\min(r,D(V))`$. Use no mask or reserve. On an old weight interval starting at $a$ with at most $d$ weights, the unmasked positive graph has weight in the promised interval. Both rails are dominated by its genuine rails. Equation (14) gives success at least half at $a$, and $`2(r+1)`$ draws suffice. For native HC ignore any initial part of the interval below the minimum clique weight, answering zero if nothing remains. With $a$ now the first remaining weight, use a positive threshold $`[|x|\ge a]`$ as an extra guard, costing at most $`2r^2+1`$ gates. Each true input in the remainder contains a true subset of size $a$ by preserving a clique. Positive monotonicity gives completeness across this block. Its size is at most $`2(r+1)(s+1)+2r^2+1`$.

In the single-gap case put $`d=\min(r,g(V)+1)`$ and keep the full reserve of (12), even if $`g(V)\gt r`$. Then $`(r+g)\varepsilon\le1+B_0\log N`$ eventually. For each old positive weight $a$ in a block of at most $d$ weights, use (12). OR within the block. Every no input in that block has weight at most $`a+g`$ for every such $a$, and every true input has its own term. This version works for **any** increasing target with $`L=\mathrm{poly}(r)`$ by enlarging $b$ to fit (11). The general ordinary-circuit records of the linked construction give $`L\le4s_0+3r+2`$ for ordinary size $`s_0`$ of that target. K3 can therefore use its own ordinary premise combined with this extra native HC hypothesis.

For $`M=\lceil r/d\rceil`$ consecutive blocks, $`q=\lceil\log_2 M\rceil`$, the total size including [the selector of (5)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#one-degree-for-a-growing-band) is at most

```math
\begin{cases}
M(2(r+1)(s+1)+2r^2+1)&\text{native interval},\\[0pt]
r(1+\max_{1\le a\le r}S(a))&\text{single gap}
\end{cases}
\quad +2r^2+4(2^q-1)+q+2M+1.
\qquad (16)
```

All answers are positive before selection. The weight thresholds and binary decisions need at most $q$ NOTs. For HC set nontriangular lengths to zero. For an increasing target true at zero use the constant one. This gives one polynomial at fixed parameters and a diverging saving over $`\lceil\log_2 r\rceil`$. The hypotheses must hold along the chosen lengths for every sufficiently large old order. Sparse hits alone need not suffice.

The conversion uses the signed promises themselves. Ordinary size neither yields them here nor controls the extra constants without a further argument. A positive HC band at every large order is already a witness with zero cost for every law. In the reverse direction (16) supplies growing positive blocks and hence a growing central subinterval. Intersect with the middle third, which is partitioned among at most $M$ blocks. One intersection has length at least $`(r/3-2)/M\to\infty`$. This is an equivalence allowing polynomial changes of degree and length and changes of the band, distinct from an exact-parameter conversion on one given graph order.
