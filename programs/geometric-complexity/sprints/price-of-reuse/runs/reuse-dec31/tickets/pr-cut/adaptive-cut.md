# A cost certificate for the adaptive cut

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author result.** Use the single on-path switches of [DESIGN](../pr-design/adaptive.md) at `42d91187e36a` with a stronger exception test below. Each source may use a different end. Measure the cost of reconstructing each mask difference from the **mixed slack differences** there. Charge its squared coefficients against the variation at that position over all incident steps. Even the best signed reconstructions, with coordinate errors up to one quarter, must be expensive if a cut fails. The lower bound on that cost uses only the recipient side of the failed cut. With mean cost $C$ the graph supports a constant fraction of the requested edges at cap $`O(1+C)`$.

There is no unconditional upper bound on $C$ here. The test gives a precise remaining requirement on the choice of presentations and witnesses. The payments it retains are real nonnegative payments with exponential amounts. Signed coefficients only test the graph.

## 1. The same path and physical positions

Use exactly the dimensions, terminal averages including pairs and unit payloads, positive translations, retained orders, actual prices and paid change $`Q^*=Q+\lambda R,\ R^*=(1+\lambda)R`$ of DESIGN Section 1, with $`\lambda=n^9`$. Work with the full real model and $`a_*+b_*\le 2n^3`$. The product and scaling cost at most $`a+2b`$. The adaptive calculation is an author input. The [historical review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` covers the earlier register claims only.

Take $`I=tm`$, $`k=\lfloor d/(256\log_2 n)\rfloor`$, $`L=\lfloor k/2\rfloor`$, $`G=\lfloor 2^{d/32}\rfloor`$. Index sources by $`p=(h,j)`$ for stage $h$ and payload step $j$. For a path and one legal forward comparison per source, let $`A_h`$ be the path mask at the start. Let $`V_p`$ denote its chosen end leaf, equal to the path except at stage $h$, where it has mask $`v_p`$. Put $`x_p=A_h-v_p`$ in indicator coordinates. Use the actual negative multiplier $`\beta_{p\ell}`$ and slack at the end average $`\bar z_\ell^{V_p}`$. Take the graph with

```math
 E_p=\{\ell:\beta_{p\ell}\bar z_\ell^{V_p}\ge1\}.
```

Let $`D_{p\ell}\in\mathbb R^d`$ be the mixed difference of the individual component slacks of this position, with entry $i$ given by the signs $`+,-,-,+`$ on $`(\{i\},e_j),(\{i\},0),(\varnothing,e_j),(\varnothing,0)`$ at that end. These are **unnormalized**. With $N$ components, $`\|D_{p\ell}\|_\infty\le N\bar z_\ell^{V_p}`$. Equation (3) of DESIGN gives

```math
                   \sum_\ell\beta_{p\ell} D_{p\ell}=-\lambda x_p .
```

Indeed the old term is constant across the components and the coefficient on the new payload is one. Keep the other payments in the original table. For this readout alone we may omit positions outside $`E_p`$ after dividing by $`\lambda`$, with maximum error at most $`a_*N/\lambda\lt1/4`$ eventually.

Define

```math
 R_\ell^2=\sum_{p:\ell\in E_p}\|D_{p\ell}\|_2^2,\qquad
 C=\frac1{Id}\min_\eta\sum_p\sum_{\ell\in E_p}\eta_{p\ell}^2 R_\ell^2, \qquad (26)
```

where $`R_\ell`$ is nonnegative and for each source require

```math
 \left\|x_p-\sum_{\ell\in E_p}\eta_{p\ell} D_{p\ell}\right\|_\infty\le1/4 .
```

The coefficients $`-\beta_{p\ell}/\lambda`$ are feasible. They can be replaced for (26) by arbitrary signed coefficients. Zero weights have no effect, and the remaining quadratic minimum is attained by compact sublevels. Positive rescaling of each physical inequality preserves (26) by reciprocal rescaling of its coefficients. A raw row with zero variation still remains in the graph. The $`E_p`$ are disjoint **between stages** because the later end wins the earlier start. It matters here that the slack is positive on an actual earlier chosen end. Multiplier support alone need not be disjoint.

## 2. Robust exception test at a fixed end

Fix a stage, all the other masks, a particular end $V$ with mask $v$, and any one current payload step. In this paragraph use $`D_\ell`$ for the mixed vectors at that end and step. Call a mask $A$ exceptional if for some such step and at most $k$ positions $S$, the Euclidean distance from $`x=A-v`$ to

```math
             \mathrm{span}\{D_\ell:\ell\in S\}+[-1/4,1/4]^d
```

is less than $`\sqrt d/256`$. This includes DESIGN's exceptional masks, since normalizing each nonzero column by the average slack preserves its span.

There are fewer than $G$ exceptional masks. The span component of a witnessing approximation has norm at most $`2\sqrt d`$. Cover that ball in its subspace by a $`\sqrt d/256`$ net of size at most $`1025^k`$ using disjoint balls of half the radius around a maximal separated set. This includes the zero subspace. For the selected net point $y$, round $`y+v`$ at one half to recover $A$. After allowing for the cube error, each wrong bit costs at least $`1/4`$ in a residual of norm at most $`\sqrt d/128`$. At most $`d/1024`$ bits are wrong. Thus the count is at most

```math
 m(a_*+1)^k 1025^k\sum_{i\le d/1024}\binom di
 \le 2^{(3/256+\log_2(1024e)/1024+o(1))d}\lt G,                  \qquad (27)
```

using $`\binom di\le(ed/i)^i`$ and the polynomial number of summands. Here $e$ in the count is Euler's number.

Use (27) in DESIGN Sections 2–4. To specify the dependence, color the disjoint cells by the actual positive payer and the prefix count of disjoint switches having a raw entry at least one outside its neighborhood at threshold $`T'=2^{d/128}`$. There are at most $`b_*(1+2a_*b_*T')`$ colors. Such an offending switch strictly increases the prefix count. Within each color of bad cells, oriented mutual hits therefore have only exceptional predecessors at each end, fewer than $G$. The bound $`(2G+1)\sqrt2(5/6)^{d/2}`$ per color from DESIGN still gives exponentially small total bad mass. Fixing the other masks first and then taking a union bound shows that paths of probability $`1-2^{-\Omega(d)}`$ admit the simultaneous choices above with all starts nonexceptional and every $`E_p`$ contained in the corresponding neighborhood at $`T'`$. This does not pick all ends before the path. The same improved exception count works in the separate common-end test, which is unnecessary below.

## 3. The cost inside a cut

For any source subset $X$ and set $H$ of physical recipients put

```math
 \Phi=L(I-|X|)+B|H|+\sum_{p\in X}|E_p\setminus H|,\qquad
 P=\{p\in X:|E_p\setminus H|\le L\}.
```

For **every** feasible array in (26),

```math
 \frac{|P|^2 d k}{2^{33}}
 \le |H|\sum_{p\in P}\sum_{\ell\in E_p\cap H}\eta_{p\ell}^2 R_\ell^2. \qquad (28)
```

To prove this, fix $`p\in P`$ and abbreviate $`x=x_p`$. Start with $`S=E_p\setminus H`$. Project $x$ onto the closed convex sum of the current span and the cube in Section 2. Let $r$ be the residual. By the projection inequality it is orthogonal to every vector in the span, and

```math
     r\cdot(x-e)\ge\|r\|_2^2\quad\text{for every }\|e\|_\infty\le1/4 .
```

Whenever $`|r\cdot D_{p\ell}|\gt\sqrt{2d/k}\|D_{p\ell}\|_2`$, add that position to $S$ and project again. Keeping the old approximant and adding just the best multiple of this column decreases squared error by more than $`2d/k`$. The initial squared error is at most $d$. Hence fewer than $`k/2`$ additions occur and $`|S|\le k`$. Nonexceptionality gives $`\|r\|_2^2\ge d/2^{16}`$ at termination.

Use the error of any feasible reconstruction as $e$. All terms outside $H$ disappear by orthogonality. By Cauchy–Schwarz,

```math
 \frac{d^2}{2^{32}}
 \le \left(\sum_{\ell\in E_p\cap H}\eta_{p\ell}r\cdot D_{p\ell}\right)^2
 \le \left(\sum_{\ell\in E_p\cap H}\eta_{p\ell}^2R_\ell^2\right)
       \frac{2d}{k}\sum_{\ell\in E_p\cap H}\frac{\|D_{p\ell}\|_2^2}{R_\ell^2}.
```

Use zero for a ratio with zero denominator. Sum square roots over $P$ and apply Cauchy–Schwarz again. The ratios sum to at most one per position in $H$. This proves (28) without adding ranks.

If $`\Phi\lt IL/2`$, the costs of omitted sources and excess neighbors imply $`|P|\gt I/2`$. In particular $`|H|\gt0`$. For a minimizer of (26), (28) gives

```math
                  C\gt \frac{Ik}{2^{35}|H|}\gt \frac{B}{2^{33}}.
```

Consequently at any integer cap $`B\ge\max(1,2^{33} C)`$ the exact [flow minimum](cut.md) retains at least $`IL/2`$ edges. These are distinct physical pairs. The disjoint interval reselection in [DESIGN Section 4](../pr-design/adaptive.md) gives every selected edge at least $`T'/k-1\gt2^{d/256}`$ in a single legal split using the same positive witnesses and original table. Only the identification of the positions needs on-path starts. Completion payments may recur between stages. In particular the chosen presentations and witnesses satisfy

```math
                 a_*\ge\Omega\!\left(\frac{n^3}{(1+C)\log^2 n}\right).
```

For a family of choices at constant-factor presentation cost, $`C=o(n/\log^3 n)`$ would win. At benchmark width $`O(D\log D)`$, (28) with all sources and recipients forces $`C=\Omega(n/\log^3 n)`$. Such a lower bound is compatible with the benchmark.


## 4. A separated linear test with arbitrarily high cost

At one stage set $`x=\mathbf1`$, corresponding to full start and empty end. Use $`d-1+m`$ vectors $`z_\ell`$ in $`x^\perp`$, each of norm at least one and every $`d-1`$ independent. For instance take distinct positive integer nodes, the powers from zero through $`d-2`$, and append the negative sum of the powers. For a small common $`\epsilon\gt0`$ put

```math
       D_{j\ell}=z_\ell+\epsilon[\ell=d-1+j]x \qquad(1\le j\le m).
```

Take all positions incident at each step. At zero perturbation every span of at most $k$ columns is orthogonal to $x$. Each such list stays independent and the distance to its span varies continuously for small perturbations, by the inverse Gram matrix. Take a single positive perturbation so these distances all exceed $`\sqrt d/2`$. The cube allowance leaves distance at least $`\sqrt d/4`$. Thus the robust nonexception test passes.

Every payload direction can be decoded exactly, jointly with zero on all the other payloads. Take coefficient $`1/\epsilon`$ on its special position and cancel the common $z$ part on the first $`d-1`$ columns. Any nonzero combination of these decoders has at least $d$ entries by independence of every $`d-1`$ of the $z$ vectors. Even the **separate** approximate reconstructions of (26) need coefficient of magnitude at least $`3/(4\epsilon)`$ on each step's special position, by taking the inner product with $x$. As $`R_\ell^2\ge m`$, we get $`C\ge 9m/(16d\epsilon^2)`$. Disjoint copies give stage separation. Duplicating each column with opposite sign also allows nonnegative combinations, without defeating this conclusion up to a factor of two.

This is an obstruction to a bound on (26) from the robust exception, joint linear identities, deletion ranks and stage separation alone. It supplies neither the other masks in the fixed dictionary nor a nonnegative slack presentation of both bodies. It is compatible with the prescribed-path limitations of the earlier examples. No conclusion for every adaptive path follows.

## 5. Comparisons and verification

[JOINT](../pr-joint/many.md) at `44c1da91880b`, (14)–(18), tests a single list and polynomial menu fixed before a mask. Here the ends may depend on the path and differ step by step. The normalization uses the actual edges after this choice. [ENERGY](../pr-energy/marks.md) at `964edf491e81` analyzes subpayments on a fixed end. The signed arrays above change no payments. As in [the box test](box.md), an inherited raw position is still available after common addition. A change of its relative fraction does not prove a bound on (26). No supplies from these comparisons are added.

I checked matrix-vector queries and linear data structures in the program, semantic and [academic indexes](cut.md#5-checks-and-attribution) and checked the preprint and publication identifiers [1910.11921](https://arxiv.org/abs/1910.11921) and [ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.35). [Ramamoorthy and Rashtchian, v1, Theorem 1](https://arxiv.org/pdf/1910.11921v1#page=4) concerns systematic storage over the binary field. Our positions are arbitrary real lift inequalities and our cost uses squared real coefficients. I used no rigidity lower bound. One broad abstract search ran out of temporary space after returning the exact paper. The preprint citation slice returned results, the S2AG reference slice was empty and the publication DOI did not resolve to a corpus ID. No claim of priority.

[AdaptiveCut.lean](AdaptiveCut.lean) verifies the energy decrease, two finite Cauchy estimates and surviving-source arithmetic. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](adaptive_cut.py) checks 336 sparse projections and the joint decoding in the example, plus 21,952 scalar cut restrictions. Projection geometry, counting, transfer of the adaptive input and the rate are hand proofs. There is no independent verdict on this extension.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/adaptive_cut.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/AdaptiveCut.lean")
node graph/github_math.cjs "$d/adaptive-cut.md"
```
