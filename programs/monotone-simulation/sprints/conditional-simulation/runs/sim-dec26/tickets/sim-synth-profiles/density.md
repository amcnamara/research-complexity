# Uniform completions and the reverse placement

Keep [the matching model and parameters (1)–(8)](menu.md). A near-perfect fraction of winners on a labelled degree profile can still miss the graphs that matter. This note gives a sufficient error bound, a sharp comparison of the two sampling laws and a separate test on actual signed circuits.

## Which average suffices?

For $B$ a set of entries and $d$ a labelled degree vector, let $`\alpha(B,d)`$ be the fraction of **uniform low true labelled graphs of degree vector $d$** having no winner in $B$. This is a fraction of graphs, without weighting by the number of placements, cliques or proofs. Use the histogram below and its uniform labelling law $`\mu_a`$ for each true-containing old weight $a$. For any fixed $`\tau\gt0`$ take $`0\lt\epsilon\le\min(\delta/4,\tau/2)`$ in (4). In place of (2) it suffices to have

```math
 \Pr_{B,\ d\sim\mu_a}\left[
 \alpha(B,d)\le \exp(-P N^\tau)\right]\ge N^{-F},
 \qquad P=\max_{B}\sum_{j\in B}(1+t_j).
\qquad (9)
```

Again $B$ and $d$ are independent, and $P$ uses the support of the law on $B$. All gates and the exact NOT count are as in (8). The loss comparing a uniform graph to the reference law can be bounded by $`\exp(O(H\log V))`$, where $`H=(r+1)b=O((r+1)N^\epsilon P)`$. It is possible to use the more precise bound (13) below. In particular (9) is meaningful even when the number of true graphs on each profile is exponential in $V$.

## Choosing the histogram

Use the core in [the menu proof](menu.md#one-common-histogram), with **linear** size and bounded fan-out for the ordinary verification. Sum $b$ bits by a balanced binary tree of adders, padding to the next power of two. At level $i$ use $`O(b/2^i)`$ additions with $`O(i+1)`$ gates per addition by propagating carries. The total is $`O(b)`$. Use the same method for the membership count. The pair checks and their conjunction take $`O(r)`$ gates. Replace multiple uses of any wire by a tree of copies with at most two children, charged to the original uses. At the record level each part has bounded size and only a bounded number of other parts can share any wire with it. Missing edges within parts, inconsistencies and the $H$ slot links when low thus give a total of $`M_0=O(H)`$ missing core edges with **all** slots low. The core order is $`p=K+O(H)`$.

At old weight $a$ put $`M=M_0-rb/2-a`$ for the final number missing and $`X=w-\binom p2+M`$ for the number of cross edges. Use $`\lfloor V/32\rfloor`$ ordinary padding rows as private rows missing all spares. Let $`A=p-\lfloor V/32\rfloor`$ be the other core row count. In this note $A$ denotes that count. The spares remain independent. They will have degrees at most $`A\le K-3`$ eventually, whereas all core degrees are at least $`p-1`$. This separates the two sets by degree, on every completion.

Use $f$ full spare columns joined to all $A$ nonprivate rows and three further partial columns, with

```math
 f=\left\lfloor\frac{X-2M_0}{A}\right\rfloor-1,\quad
 R=X-2M_0-fA,\quad A\le R\lt 2A,\quad D_i=p-1+f+i .
\qquad (10)
```

There is a linear number of both full and unused columns. In fact $`X/(A(V-p))`$ lies between $`(1/6)(16/15)+o(1)`$ and $`(5/6)(16/15)+o(1)`$. On the remaining spare columns give each nonprivate row as many extra links as it has missing core edges with all slots low. This takes exactly $`2M_0`$ links. Use any fixed placement without repeated edges. Each row needs only a bounded number. Every nonprivate row now has base degree $`D_0`$ when all slots are low. A slot endpoint has degree $`D_1`$ when its slot is high.

Let $`l=A-O(H)`$ be the number of ordinary nonprivate padding rows, excluding all anchors and record roles. Only these rows use the partial columns. Give $`l_i`$ of them exactly $i$ links there for $`0\le i\le3`$. All four counts can be linear. Set $`l_2=\lfloor l/8\rfloor`$, write $`R-3l_2=3l_3+s`$ with $`0\le s\le2`$, put $`l_1=l_2+s`$ and let $`l_0`$ be the remainder. The bounds on $R$ give $`l_i\ge l/10`$ eventually for all four classes. Fix these row sets. Among all assignments of this many links per row to the three columns choose a most frequent ordered triple of column totals. Its number $Q$ of realizations satisfies

```math
 Q\ge 3^{l_1+l_2}/(l+1)^3 .
\qquad (11)
```

Indeed each row with one or two links has three choices and at most $`(l+1)^3`$ triples occur. Use a uniform realization of the chosen triple as part of both reference and actual sampling. This preserves all role degrees for each fill and is independent of all other choices. Thus [the complete inverse count (6)–(7)](menu.md#reverse-a-specified-placement) applies unchanged. There are five linear-sized core degree classes, the private class and the four $`D_i`$ classes. Every permutation of the final histogram has at least $Q$ low true completions when the old layer contains a true word, by fixing any true fill and role assignment and varying just the partial columns.

## Counting all completions

Fix any such $d$. Let $C$ be the $p$ core labels identified by degree and $Z$ the remaining labels. In an arbitrary realization, let $U$ count missing edges inside $C$ and $W$ present edges inside $Z$. Cancellation of the cross edges gives

```math
 \sum_{i\in C} d_i-\sum_{i\in Z}d_i
 =2\binom p2-2U-2W,\qquad U+W=M .
\qquad (12)
```

This is the case without higher-degree outside vertices of [Barrus, Lemma 3.5](https://arxiv.org/pdf/1508.00045#page=6). The equality with $M$ follows by comparing with the original filling. Encode the two exceptional internal edge lists with at most $`V^{O(H)}`$ choices. Identify the three partial columns, allowing $`V^3`$ possibilities. The full columns are exactly those of degree $A$ since each partial column misses at least $`l_0`$ rows and the remaining columns have total degree $`2M_0=o(V)`$.

* Private rows have degree $`p-1`$. Their cross links number at most $`2U`$, by summing their internal deficiencies.
* A full column misses as many nonprivate rows as its number of private and spare neighbors combined, since its total degree is $A$. At most $`2U+2W`$ holes in the full block need recording.
* Outside the full and partial columns, at most $`2M_0`$ cross links occur.

All three lists therefore cost $`V^{O(H)}`$ choices. The remaining row sums in the partial columns are determined. Apart from $`O(H)`$ rows touching exceptional edges or holes, a nonprivate row of degree $`D_i`$ needs exactly $i$ links there. Only $`l_1+l_2+O(H)`$ rows can have one or two such links, counting all exceptional roles and changed rows. There are at most $`3^{l_1+l_2+O(H)}`$ assignments even ignoring column sums. By (11) there are at most $`Q V^{cH}`$ completions, with an absolute constant $c$ for the fixed verifier. This bound counts false graphs too.

Given $B,d$ and any true old $x$ of weight $a$, the conditional reference mass of each labelled graph is at most $`1/Q`$. Indeed fix the fill and role assignment first. The $Q$ partial matrices give distinct graphs, and averaging preserves the bound. Abort mass is left outside the graphs. Thus

```math
 \Pr_{\rm ref}[\text{a graph is drawn and has no winner in }B
       \mid B,d,x]\ \le\ V^{cH}\alpha(B,d).
\qquad (13)
```

On the event in (9) this is negligible since $`H\log V=o(P N^\tau)`$. The exceptional draws in (7), including insufficiency, have superpolynomially small total probability. After both losses, reference mass at least $`N^{-F}/2`$ remains good with a winner for each true $x$. This gives exactly the probability and charge in [the circuit calculation](menu.md#paying-the-circuit). More generally it suffices for $`V^{cH}\alpha`$ to be at most a constant below one on inverse-polynomial mass, with the number of draws multiplied by the corresponding constant.

## Sharp loss for these two laws

Consider a fixed menu of $k$ matchings whose **union is a matching**, with the law on $B$ concentrated there. Take $`\sum_j m_j\le V/2`$. Fix any labelled vector of this histogram, and permute a true completion uniformly within each degree class. For any specified $s=o(V)$ vertex-disjoint pairs, the chance all are missing edges inside $C$ is at most

```math
 (c' M/V^2)^s .
\qquad (14)
```

A pair with a spare endpoint gives zero. Expose the images of the remaining pairs successively. The two classes for the next pair, possibly identical, each still have linearly many available vertices. Among $`\Omega(V^2)`$ ordered choices at most $`2M`$ are missing, by (12). Averaging over an initially uniform true completion gives the same bound for that uniform law because the permutations preserve truth and the vector.

On every good reference draw the number of missing core edges in the joint matching is at least $`(r+1)\sum_j b_j/3\ge H/6`$ eventually, by the low slots in all the blocks and (4). Under uniform completion the chance of this graph event is at most

```math
 \binom{\lfloor V/2\rfloor}{s}(c'M/V^2)^s
 \le (c''M/V)^s=\exp(-\Omega(H\log V)),
 \qquad s=\lfloor H/6\rfloor .
\qquad (15)
```

Here $`H=O(V N^{-\delta+\epsilon+\epsilon/16})`$. In particular (13) has the right order in the logarithm for **arbitrary graph events**, even on typical profiles. For each old true word, on all but negligible profile mass the conditional reference probability of this event is at least half, by the total bad-draw bound and Markov's inequality. This does not assert that every such event is the failure set of a small signed circuit.

## An actual signed witness at the request scale

Assume only eventual ordinary polynomial size. Use the same disjoint menu, at all large lengths where the sizes fit. For example take $`m_j=\lceil N^\beta\rceil`$ and $`k=\lfloor N^\lambda\rfloor`$ with $`\beta+\lambda\lt1/2`$ and $`\lambda\lt\min(\beta,\gamma)`$. For each $j$ form the set $`S_j`$ of vertices of degree at least $`K-2`$ **after ignoring** $`E_j`$. Every $K$-clique is contained in $`S_j`$ because a vertex loses at most one incident edge. On all completions of the chosen profile, $`S_j=C`$ by the degree gap.

Compute both signs of these membership bits using paired thresholds on the outside rails. Evaluate the ordinary HC circuit on the graph induced on $`S_j`$, with other vertices isolated, using paired simulation. For an edge $`e=uv`$ use the positive input $`1_{u\in S_j}1_{v\in S_j}x_e`$ and negative input $`1_{u\notin S_j}\lor 1_{v\notin S_j}\lor z_e`$, where $`z_e`$ is the negative rail. In addition require for each $`e\in E_j`$

```math
 1_{u\notin S_j}\lor 1_{v\notin S_j}\lor x_e\lor z_e .
\qquad (16)
```

Each entry is exact on **the whole cube**. The paired ordinary simulation costs at most twice its ordinary size, and thresholds, edge pairs and guards cost $`O(N^2)`$ gates per entry including negative input gates. On a genuine true word the least number of requests on $`E_j`$ is exactly the number of its missing pairs inside $`S_j`$. Each is necessary by (16), and those negative rails suffice to supply all true rails of the induced graph. All selection logic uses outside labels.

For the uniform law on **each** labelled profile of this histogram, failure of the entire menu implies at least $`u_j=t_j+1`$ missing core pairs per entry. These give $P$ distinct vertex-disjoint pairs. By (14) and the union bound,

```math
 \alpha(B,d)\le
 \left(\prod_{j\in B}\binom{m_j}{u_j}\right)(c'M/V^2)^P
 \le (c'M/V)^P=\exp(-\Omega(P\log V)).
\qquad (17)
```

Yet the reference draw has **no** winner whenever it produces a graph. Already the $`b_j\gt t_j`$ reserve positions are missing core edges for each $j$. Even allowing expensive proofs, **every actual wired copy is zero**. Outside its own matching all rails are genuine. Each suppressed reserve edge has both endpoints in $`S_j`$ and both rails zero, so (16) fails. This remains true for every old input. The construction works for every low start in the given range and for all the histograms above with this support. It makes no uniform-completion claim on unrelated degree vectors.

Equations (9) and (17) locate the threshold up to arbitrarily small fixed powers of $N$ for this placement rule and these histograms. When $`P=N^{\rho+o(1)}`$, an error bound $`\exp(-N^{\rho+\zeta})`$ for any fixed $`\zeta\gt0`$ suffices by choosing the enlargement accordingly. An error bound $`\exp(-N^\rho)`$ can already hold in a failing presentation for $`P=\Theta(N^\rho)`$. This is distinct from the sharper comparison (15) for arbitrary events at a **fixed** enlargement. Neither obstruction excludes removing the guards or designing a new witness with only the small upper rejection promise.

## Verification

[Density.lean](Density.lean) checks the cancellation in (12), the bound on holes in full columns from the two edge counts, the comparison from the atom bound in (13) and the degree filter. The [trust-zero setup](menu.md#verification) with `Density.lean` reported only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B density.py` for [the finite checks](density.py). They cover 36 choices of partial row counts, 868 realizations of one small degree vector with a specified core, 378 two-class permutation tests and 546 rounding margins. The test vector is for the counting identity only. The asymptotic histogram, relative probability estimates, circuit proof and scope comparisons are hand arguments.
