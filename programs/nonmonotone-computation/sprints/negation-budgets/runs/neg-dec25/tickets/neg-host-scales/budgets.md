# One family for every budget

**Tradeoff.** Fix any integer $`r\ge1`$, write $`\eta=2^{-r}`$, $`Q=2^q`$ and $`L=\lfloor\log_2 N\rfloor`$. For all admissible lengths $N=3m$ with $`m\ge3`$, take one logspace-generated connected simple cubic bipartite host, with uniform edge expansion and every bit essential. The same family works for perfect matching and, separately, for EVEN (all components of even order). It depends on $r$ alone. Both functions are total.

Use one-output Boolean DAGs with unrestricted depth and sharing, constants, binary AND and OR and charged unary NOTs. Each outcome of a finite input-independent distribution has at most $s$ gates and $q$ NOTs. Require success at least $2/3$ on each input in any $D$ consecutive layers through either rounding of $N/2$. Allow arbitrary answers elsewhere. For all sufficiently large $N$,

```math
\min\{D,N/L^\eta\}=O_r\big(Q\log_2(s+2)\big). \qquad (1)
```

In the following regimes the sharper conclusion holds, for some $`c_r\gt0`$ independent of $N,D,s,q$.

```math
D=O_r\big(Q\log_2(s+2)\big)
\quad\text{if}\quad
q\le c_r L^{1-\eta}
\quad\text{or}\quad
\log_2(s+2)\le L\,2^{c_r(\log_2 L)^{1-\eta}}. \qquad (2)
```

Thus all budgets receive the desired estimate on bands up to $`N/L^\eta`$ layers. The exponent of the loss on the whole cube can be made arbitrarily small and positive by fixing $r$ in advance. In particular, fixing $r$ gives the sharp form on **all bands** at every fixed polynomial size and at zero NOTs. For polynomial size of exponent $A$ and full agreement, $`q\ge L-\lfloor\log_2 L\rfloor-O_{r,A}(1)`$. These results refine the [former square-root tradeoff](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/result.md#an-estimate-at-every-budget-on-the-same-family) by changing the host. They do not give a common constant for unbounded $r$.

## Stock of copies

Use [the shared products](slices.md). Write $`R=2^r`$, $`p_0=4r\,2^R`$ and call the graph with $`4^p`$ points a product at $p$. This uses $`K4^p`$ pairs of vertices before degree reduction, with maximum degree $C$. For $`p\ge p_0`$ its available exponents $h$ for a copy of $`4^h`$ points are

```math
p-W(p)+1\le h\le p,\qquad (p/p_0)^{1-\eta}\le W(p)=\Theta_r(p^{1-\eta}).
```

The lower estimate follows by maximality of the base $B$ there. The arithmetic is valid from $`p_0`$, and the separation theorem needs a fixed additional lower threshold on $`4^h`$. For any $`p\le u`$, putting $`4^{u-p}`$ disjoint identical products at $p$ in the host uses $`4^u`$ points. At every available $h$ it supplies $`4^{u-h}`$ identical independent copies, using that same stock of points.

For a given $`M\ge p_0`$ start at $p=M$ and repeatedly replace $p$ by $p-W(p)$ until $`p\lt p_0`$. For each visited $`p\ge p_0`$ put in the products just described at $u=M$. This covers every integer $`p_0\le h\le M`$. Each step decreases the potential $`p^\eta`$ by at least

```math
\eta p^{\eta-1}W(p)\ge\frac{1}{R p_0}
```

by concavity. Hence at most $`A(M)=R p_0\lceil M^{1/R}\rceil`$ stocks suffice.

For the final host put $`a=\lfloor\sqrt{m/17}\rfloor^2`$ as in the [embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md), and $`\Lambda=(2C-1)K`$. Choose $P$ maximal with $`3\Lambda4^P\le a`$, then $M$ maximal with $`A(M)4^M\le4^P`$. For all large $N$,

```math
4^P=\Theta_r(N),\qquad
P-M=O_r(\log L),\qquad
4^M=\Theta_r(N/L^\eta).
```

Indeed maximality bounds $`4^{P-M}`$ between $A(M)$ and $4A(M+1)$. Use three portions of the host.

1. The preceding covering through $M$ uses at most $`4^P`$ points.
2. One full product at $p=u=P$ gives full density near the largest copy sizes.
3. Put $`\ell=\lfloor\log_4 L\rfloor`$, $`p_*=\ell+\lfloor W(\ell)/2\rfloor`$. Use products at $`p=p_*`$ with $u=P$. Since $W$ is nondecreasing, this covers all $h$ from $`\ell`$ through $`p_*`$. These stocks have full density near logarithmic copy sizes.

All the stated indices are valid eventually. When they are unavailable take the initial or empty-source cases of the embedding. The finite exceptional lengths play no role. Integer roots and the radix sizes use integer comparisons. Determine the applicable product and its local coordinates by scans. Counters up to polynomial in $N$ and the [local word computation](slices.md#choosing-the-coordinates) suffice for a single logspace generator, with fixed finite constants depending on $r$.

## Paying for all paths and the center

The disjoint union just built has $`U\le3K4^P`$ pairs of vertices. For each vertex use a path of $2C-1$ vertices, with the $C$ positions of the majority shore on its original side. Assign the incident edges in order to distinct majority positions. This makes a simple subcubic bipartite graph $G$ with $`u_0=(2C-1)U\le a`$ pairs. When internal path edges are high, the imbalance requires exactly one external perfect matching edge per path. Each such choice leaves even paths and extends uniquely. Components are inflated by the odd factor $2C-1$, so EVEN is also preserved. This is the path argument of [MM, Proposition 4.9](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#sources-and-versions), with a uniform path length so unused ports are allowed. It charges every port and internal edge. The final [cycle embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md) takes this $G$ into the advertised host on $N$ independent physical edges.

Put $b=6(Q-1)+1$. From one stock take just $b$ copies at a chosen exponent $h$ and write $`v=4^h`$. Sufficient conditions are

```math
bv\le4^u,\qquad CKbv\le D-1. \qquad (3)
```

On these copies use their actual edge lists independently, with $`e\le CKv`$ variables each. On the other points keep only the diagonal of the unsplit graph. Each selected copy is a union of whole point labels including both bits and all clones, so every other label still has its twin. Force every other unsplit edge low. The interpretation of the AND now holds on the whole $M'=be$ bit cube. Its fixed weight in $G$ is

```math
h_0=2(2C-2)U+(U-bKv).
```

Indeed this counts the path edges and the remaining diagonals. There is one physical edge for each free edge and $`h_0+M'\le |E(G)|`$.

Let $w$ be the promised center and $l$ the first weight. Take $`j=\min(w-l,M')`$. In the [cycle embedding](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md#restricting-the-bits) center the source layer $`h_0+j`$. The number of additional optional neutral edges set high is exactly

```math
z=w-(h_0+j)-m-3a-(a-u_0),\qquad 0\le z\le m-7a.
```

The cube lands at weights $[w-j,w-j+M']$ inside the promised interval by (3). This is a single coordinate restriction. There is no cost for path logic inside the circuit. All path variables are fixed inputs, and two shared constant gates suffice for the entire projection.

## Consequence of a successful mixture

First $`N\le12s+6`$ by the [same-layer swap](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/result.md#an-estimate-at-every-budget-on-the-same-family). This uses only the three perfect matchings of the final host. In particular $`\log_2(s+2)=\Omega(L)`$.

For every available $h$ satisfying (3),

```math
v=O_r(\log_2(s+2)). \qquad (4)
```

Below the fixed separation threshold this is immediate. Otherwise the seed accepts all ones and exact monotone test size $x$ requires $`e+x+2\gt2^{2v}`$ by [separation](slices.md#one-ambient-edge-list). Use [`bound_in_band`](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean) with the projection above and the [finite vote cost](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#what-randomization-changes). If a monotone test of the charged size did not exist, the conclusion would be $`b\le6(Q-1)`$, contradicting the choice of $b$. Hence

```math
2^{2v}\lt e+2+J(s+2+q+1)+40(J+1)^3+6,\qquad J=1024(M'+1)Q.
```

The outcome budgets, pointwise success and input-independent distribution are unchanged apart from the two shared constants. Since $`Q\le b\le M'\le N`$, the right side is $`O((s+2)^6)`$. This proves (4). It does not require a wire that preserves every lift of EVEN.

**Selecting a scale.** For a stock of $`4^u`$ points, take

```math
y_u=\frac{\min(D-1,4^u)}{CKb}.
```

Any available $`4^h\le y_u`$ satisfies (3).

* For $u=M$ choose $`h=\lfloor\log_4 y_M\rfloor`$ if $`y_M\ge4^{p_0}`$. Then $`v\gt y_M/4`$. Smaller $`y_M`$ is bounded by a fixed constant. As $`Q\le b\le6Q`$, (4) proves (1), including $D=1$.
* For the top product assume $`D-1\gt4^M`$, since otherwise the same calculation at $M$ already gives the sharp form. Then $`P-\lfloor\log_4 y_P\rfloor\le P-M+\log_4(CKb)+1=O_r(\log L)+q/2`$. This is strictly less than $W(P)$ whenever $`q\le c_r L^{1-\eta}`$ with sufficiently small $`c_r`$ and large $N$. Thus (4) yields $`D/Q=O_r(\log_2(s+2))`$ as $`4^P=\Theta_r(N)`$.
* For the low product, if $`y_P\lt4^\ell`$ use $`D/Q=O_r(L)`$ and the swap bound. Otherwise take $`h=\min(\lfloor\log_4 y_P\rfloor,p_*)`$. From (4) we obtain $`\min(D/Q,4^{p_*})=O_r(\log_2(s+2))`$. But $`4^{p_*}\ge L\,2^{c'_r(\log_2 L)^{1-\eta}}`$ eventually for some $`c'_r\gt0`$. For $`0\lt c_r\lt c'_r`$ the second size regime of (2) makes $`\log_2(s+2)=o(4^{p_*})`$. Thus the minimum forces the claimed estimate.

## Coverage

This is a hand combination of the checked [common hardness interface](Slices.lean), [earlier cut and centering calculation](https://github.com/amcnamara/research-complexity/blob/11e739389fd41dc6bd529553d76822ec671cf823/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/Expansion.lean) and [finite randomized transfer](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean). The concrete product gap, selected edge lists, row budgets and asymptotics require the arguments here and in [the construction](slices.md). The host has one independent input for every edge. The copies are disjoint on the logical graphs at one scale and use disjoint path gadgets at that scale. Across scales the same paths and edges may take different roles.

Run `python3 check.py`. The [controls](check.py) passed for 1,048,576 labelled transitions across 256 permutation choices and masks on two small tori with 256 auxiliary labels, including 64 tensor rows checked with exact multiplicities. They verify the common two-option rotation, reversal, frozen fields and equality of the projected maps across slices. Additional integer controls covered 9,958 windows in 20 layouts, 39,704 digit freezes and 257 budgets. These tests use small factors and identities, without materializing the large constants of the separation theorem.
