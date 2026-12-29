# Raw complements on a hidden failing piece

**Confirmed under the three stated premises.** Fix any real $`a\ge4`$. At every sufficiently large order there is one pair of laws on $X,Y$ with the requested $t$, port prices and logarithmic total drift. For $`w=\lfloor c_*\ell\rfloor`$ the pair satisfies

```math
 \mathbb E_\mu F-\mathbb E_\nu F
 \le \frac{\sum_{j\in S} d_j}{w}+O(P^{-3/8}\sqrt{\ell})
```

simultaneously for every allowed set $S$ and circuit $F$. The constant $`c_*\gt0`$ and the error bound depend only on the exponent and fixed family. In particular constant positive advantage requires $`\Omega(P)`$ distinct complemented raw inputs.

I checked [the raw statement (5)](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/hidden.md#statement) of `l3-mean-gap` and its [edit lemma](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/edits.md) at `42a097028f6d120fb27a2a6c2731abac35c61d17`. The default pin includes twelve files and the [result](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-mean-gap.json). This verdict covers only the assigned distributional assertion. The variants with extra factors, computed complements, other weight regimes and an exact decision on the full promise are outside it.

Before the freeze I knew the earlier projection, score, control, mean and two-law reviews, related reports and historical matches. I recorded tests of singleton signs, negative drift, detecting the exceptional piece and using the full support. The independent checks below use explicit table transport, a direct recurrence for one Boolean threshold, and a comparison of two edit choices on the underlying product space.

## One physical restriction for both laws

Keep the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) fixed before any circuit, including the constants, labels, link trees, requests, matching and charge at the first core vertex. Write $P=16v$, $`\ell=\log_2 P`$, $`q=2^{32784}`$. The [three premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) are simultaneous induced packing, Index lifting at this alphabet and connected rational Tseitin degree.

There are $`n=\Theta(P)`$ owners with degree bound $`\Delta`$ and expansion $h$ at the full scale. Use the [socket graph](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) with cycles of length $`L=\Delta+1`$. At scale $`T=\lceil C_0\ell\rceil`$, with a sufficiently large fixed $`C_0`$, take $`m=\Theta(P/\ell)`$ disjoint expanding owner sets of size $T$. Within each induced socket graph a **row** chooses exactly one tuple at every socket using common edge labels. A **column** uses unrestricted binary tables of length $q$ on its edges. It enables precisely the tuples whose addressed entries sum modulo two to $`[u=o_i]`$ at socket $u$, for a reserved socket $`o_i`$ of the piece.

Use the [direct permission map](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) on the whole connected socket graph. Pad every omitted link label by zero at both ends, including links between pieces. Outside the pieces permit just the zero tuple. Keep every cell tree, including both halves and the joining edge for a split link. Choose a single reserved socket $o$ globally. Each tuple vertex allows the zero star. Its permission enables one further star with all incident cell edges high and the unit edge high at $o$ when present. Each inner permission is one distinct raw port. Impose even parity at cell and selected unit tree interiors. There are $`T\le n_i\le C\ell`$ variable ports in piece $i$ for a fixed $C$. All others are constants.

Use [the core path](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#what-each-permission-word-means) with one anchor. Start depth-first search at the core neighbor of an existing request of that anchor. When a third of the core has finished, every edge leaving the finished set goes to the stack. Cubic degree and core expansion force a linear stack, a simple path from that neighbor. At the anchor equate the selected unit edge to the request. Continue equality to the far end of the path, called the source, which forces one. Set unused incidences to zero.

* **Positive words.** For a row in every piece, with arbitrary extra permissions, choose the row tuples and the exterior zero tuples. Each addressed cell tree has two chosen leaves. Connect them within the tree. Connect the selected tuple at $o$ to the anchor in the unit tree and put ones through the request and path. This coherent address puts the word in the upward closure $U$.
* **One failed column.** Extend its logical tables by zero on all other edges. On each edge of a simple socket path from $`o_i`$ to $o$, complement **every entry** of that table. Each enabled tuple changes its parity once per incident path edge. Interior changes cancel, leaving parity $`[u=o]`$ everywhere, even with arbitrary extra permissions in the other pieces. The path may be empty. Give every physical edge of a cell tree the resulting table entry for that cell as slope. Give slope one to the selected unit tree, request and core path, and zero elsewhere. The slope dot product on every allowed star vanishes except at the source, where it is one. The unit incidence cancels the bit at $o$. Take offsets one along any physical path from source to the originally charged vertex and zero elsewhere. The two entries $`p_e+s_e b`$ for addresses $`b=0,1`$ with these offsets and slopes now give a common covering column, proving membership in the downward closure $V$.
* **Residual.** For each logarithmic region choose an interior path vertex outside it. Break equality there, with ones up to it from the source and zeros beyond. This gives enabled stars in the region with free boundary. Conversely, an internal response at the source must send a one along its path edge. Directions of the equality hulls propagate that one to the first missing vertex, contradicting zero boundary. Every possible word therefore has $`F_+=1`$ and $`F_-=0`$ for the [specified regional tests](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). No empty list is needed.

This verifies the required supports directly. Equivalently, in the pinned affine description equal cell marginals propagate odd total from $o$ throughout the connected graph. Each padded edge then has marginal one on label zero and zero elsewhere. Piece solutions glue along precisely these marginals.

## Choosing laws before seeing the classifier

In a piece a middle-third socket cut of boundary $b$ splits at most $b/2$ cycles. Rounding each cycle to one representative leaves at least $`T/3-b/2`$ owners on either side with at most $`b+\Delta b/2`$ crossing links. Thus $`b\ge\lambda T`$ for $`\lambda=h/(3(1+(\Delta+h)/2))`$. Each piece is connected, simple, of order at least four and has odd local charge.

A positive separator of size $g$ on the piece gives a full-root rectangle DAG. Take at each gate the rows accepted times the columns rejected. OR gives the cover on rows, AND on columns, and constants have empty rectangles. A nonempty input sink identifies a selected tuple of wrong parity. The connected cone has at most $`2g+1`$ nodes including sinks since it has at most $2g$ wires. The two degree premises give $`\lambda T\le768\lceil\log_2(4g+2)\rceil`$. Choose $`C_0\ge1`$ with $`\lambda C_0\gt768(a+10)`$. Then $`g\gt P^{a+9}`$ eventually on every piece.

Put $`\epsilon=P^{-2}`$. There exist laws $`\alpha_i,\beta_i`$ on the local rows and columns with $`\mathbb E_{\alpha_i}B-\mathbb E_{\beta_i}B\le\epsilon`$ for **every** positive test of size at most $`P^{a+3}`$. Otherwise finite minimax on pairs of words versus tests supplies a mixture with gap strictly above $`\epsilon`$ for every pair. The payoff depends only on the word marginals. Compactness gives the strict gap. Using $`M=\lceil16(n_i+1)/\epsilon^2\rceil`$ independent draws, Hoeffding and a union bound over at most $`2^{n_i}`$ words give simultaneous error at most $`\epsilon/4`$ with positive probability. A single count threshold now separates. Updating the threshold for at least $k$ hits by OR of its old value and the AND of the new hit with the old threshold for $k-1$ costs at most $`M(M+1)`$ gates for the table. Together with copies the cost is $`O(\ell P^{a+7}+\ell^2P^8)\lt P^{a+9}`$. This is the local version of the [finite game argument](https://github.com/amcnamara/research-complexity/blob/119d84b3d4884baf5e026ed37327314de457c0c2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-law/review.md#independent-law-argument).

Let $`\mathcal A_i`$ contain every subset of the $`n_i`$ ports of size below $w$, including the empty set. Choose $`0\lt c_*\lt\min(C/2,C_0)`$ so that $`c_*\log_2(2eC/c_*)\lt1/4`$. For $`w=\lfloor c_*\ell\rfloor`$, eventually $`1\le w\le T`$ and

```math
 R_i=|\mathcal A_i|\le\sum_{j=0}^{w-1}2^j\binom{n_i}j
 \le w(2eC\ell/w)^w\le P^{1/4}.
```

Indeed $`(2eC\ell/u)^u`$ increases up to $w$, and the strict exponent absorbs the prefactor. Set $`R=\max_i R_i`$. Independently in each piece draw a row $`x_i\sim\alpha_i`$ and a uniform edit $`A_i\in\mathcal A_i`$. Setting those ports high gives $`z_i=x_i\vee A_i`$ of law $`\zeta_i`$. The reference law is $`\zeta=\prod_i\zeta_i`$.

Choose one index uniformly. Keep every other piece at its independent reference law and replace this one by the **unedited** row law on the positive side or the column law on the negative side. These are $`\mu,\nu`$ on $`X=U\cap Z`$ and $`Y=V\cap Z`$. Neither the index nor the edits are supplied. Conditioning on the index and all other pieces gives $`0\le t\le\epsilon`$ at the requested positive budget $`P^{a+1}`$, with zero available from constants. The larger local budget is used separately below.

For $j$ in piece $i$, $`d_j=(\mathbb E_{\beta_i}x_j-\mathbb E_{\alpha_i}x_j)/m`$. Fixed ports give zero. Thus $`0\le c_j=t+d_j\le\epsilon+1/m=O(\ell/P)`$, where the lower bound tests the raw port itself. Also $`\sum_j d_j\le C\ell`$.

For the other direction, test by a positive circuit of size $`O(n_i)`$ whether **every** socket has a permitted tuple. All rows pass, so at least $`1-\epsilon`$ of the column law passes. A nonempty column list at a socket of degree $r\ge2$ has at least $`q^{r-1}`$ entries. If one table takes both values, every choice at the other incidences can be completed. If all tables are constant, the entire list is present whenever nonempty. Consequently the mean column weight exceeds the row weight by at least $`LT(2(1-\epsilon)-1)`$ in every piece. Averaging proves $`\sum_j d_j=\Theta(\ell)`$ independently of any exact classifier.

## Charging a local signed threshold

For a test $H$ with $s$ signed variables let $x$ be their set of ones. Keep all other inputs positive. For each cut $k$ build a positive test for the predicate

```math
 k\le |x|+w\quad\text{and}\quad H(y)=1
 \text{ for every }y\supseteq x\text{ with }|y|\lt k .
```

Here $y$ changes only signed positions. My recurrence in [Extensions.lean](Extensions.lean) uses a live set $J$ and $`j=s-|J|`$. Write $`b=|x\cap J|`$. The state asserts $`k\le b+w`$ and acceptance of every $`y\supseteq x\cap J`$ with $`|y\cap J|+j\lt k`$. Outside $J$ all signed positions can vary freely.

At $j=w$ use just the cap. Earlier, accept if $`k\le b+j`$. Otherwise require the cap and all $`2^j`$ copies of $H$ pinned outside $J$ on the signed set. Each live positive literal reads its original input. Each live negative literal at $i$ reads the child with $i$ removed. This is a positive circuit by using the lower count test OR the conjunction of the cap and the copies.

* If a cheaper rejecting $y$ exists, take the copy matching it off $J$. Its live positive rails are at most those of $y$. Every live $`i\in y`$ has a low child because the **same** $y$ is cheaper there, losing one in count and gaining one in offset. Thus the negative rails too are bounded by the genuine rails of $y$. Monotonicity in the independent rails forces rejection.
* Conversely, above the lower count test, each pinned copy with the actual live bits must accept if the state assertion holds. For live $`i\notin x`$ the cap stays the same in the child and any cheaper child extension is also cheaper in the parent. The child is high. All necessary rails therefore remain high. This argument places no correctness promise on $H$.

One shared state suffices per deleted subset for this cut. Including count tables even for the terminal children, the cost for a test of size $B$ is

```math
 O\left((B+(s+1)^3+1)\sum_{j=0}^{\min(s,w-1)}2^j\binom sj\right).
```

Let $K$ count how many cuts $`1,\ldots,s+w`$ pass at the root. Then $`0\le K-|x|\le w`$. The difference is zero on a rejection, and is $w$ if no addition of fewer than $w$ signed variables causes rejection. If each cut fits the local positive budget, summing its expectation inequality gives, with $`\Delta_i=\mathbb E_{\beta_i}|x|-\mathbb E_{\alpha_i}|x|`$ on those signed bits,

```math
 \Pr_{\beta_i}[H=0]\le
 \Pr_{\alpha_i}[\text{some such addition rejects}]
 +\frac{\Delta_i+(s+w)\epsilon}{w}. \qquad (1)
```

In fact the difference of the two expectations of $`K-|x|`$ is at most $`(s+w)\epsilon+\Delta_i`$. This keeps the sign even for negative drift. The cuts are tested separately.

## Comparing edits without exposing the location

Fix any deterministic nonuniform $F$ of size at most $`P^a`$ and set $S$. Only raw inputs in $S$ may be complemented. Count each of the $`|S|`$ NOTs, including unused ones, and each binary AND or OR once. Inputs, constants, wires, fan-out and depth are free. Set $`G=1-F`$ for analysis alone. Write $`S_i`$ for the signed positions inside piece $i$ and $`s_i=|S_i|`$. Under independent exterior reference draws put

```math
 f_i(u)=\mathbb E_{z_{-i}}G(u,z_{-i}),\qquad
 \delta=\sqrt{(C+2)\ell/P}.
```

For each $i$ choose $N=P$ exterior samples whose empirical rejection frequencies $`\widehat f_i`$ approximate $`f_i`$ everywhere to within $`\delta`$. The failure probability is at most $`2^{n_i+1}\exp(-2P\delta^2)\lt1`$. The list can depend on $F,i$. It is fixed across **all** local inputs, thresholds and edits.

For $`1\le h\le N`$, the event $`\widehat f_i\lt h/N`$ is computed by counting at least $`N-h+1`$ acceptances of the pinned copies of $F$. This needs at most $`N(P^a+P)+N(N+1)`$ gates, retaining shared producers inside each copy. Only the $`s_i`$ local raw variables need signed rails. Each cut in (1) therefore costs $`O((P^{a+1}+P^2+\ell^3)P^{1/4})\le P^{a+3}`$ eventually. No complement of a computed wire is used.

Average (1) over $h$. At fixed local input the fraction with a rejecting addition is the **maximum** empirical rejection frequency of those additions, since their rejecting thresholds are nested initial segments. Enlarge the additions to $`\mathcal A_i`$, then use both uniform approximations. With $`\Delta_i`$ for $`S_i`$ this gives

```math
 \mathbb E_{\beta_i} f_i-\mathbb E_{\alpha_i} f_i
 \le
 \mathbb E_{\alpha_i}\left[\max_{A\in\mathcal A_i}f_i(x_i\vee A)-f_i(x_i)\right]
 +2\delta+\frac{\Delta_i+(s_i+w)\epsilon}{w}. \qquad (2)
```

Choose a maximizing edit $`a_i(x_i)`$ for the true conditional mean, breaking ties deterministically. This choice depends on the base row and the fixed classifier. It cannot depend on the realized exterior. On the independent row and edit pairs defining the reference, put

```math
 D_i=R_i\big([A_i=a_i(x_i)]-[A_i=\varnothing]\big).
```

Both events have conditional probability $`1/R_i`$ given the row. Even when they coincide, $`\mathbb E D_i=0`$ and $`\mathbb E D_i^2\le2R_i`$. Weighting $`G(z)`$ by the two indicators times $`R_i`$ selects the two conditional means in (2) exactly. Independence across pieces eliminates all cross terms. Hence the average of the edit gains in (2) is

```math
 \frac1m\mathbb E\left[(G(z)-1/2)\sum_i D_i\right]
 \le \frac{\sqrt{2\sum_i R_i}}{2m}
 \le \sqrt{\frac{R}{2m}}.
```

Only the auxiliary law uses this product calculation. Averaging the left side of (2) gives $`\mathbb E_\nu G-\mathbb E_\mu G=\mathbb E_\mu F-\mathbb E_\nu F`$. The average of the $`\Delta_i`$ is exactly $`d(S)=\sum_{j\in S}d_j`$, including any unused or constant positions. Thus an explicit error uniform in $S,F$ is

```math
 2\sqrt{(C+2)\ell/P}+\frac{(C\ell+w)P^{-2}}w+
 \sqrt{\frac{R}{2m}}=O(P^{-3/8}\sqrt{\ell}).
```

This checks the [pinned conditional variance argument](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/hidden.md#why-even-dispersed-actual-prices-work) by a different calculation. Its projection identity also follows by conditioning on each piece under $`\zeta`$. Centered conditional means are mutually orthogonal there and their inner products with the centered test equal their own squared norms. Its empirical maximum estimate sums squared deviations across **all** edits before averaging. Neither step asserts independence under $`\mu`$ or $`\nu`$.

**Adverse cases.** A single complement on $j$ has advantage $`d_j\le1/m`$. Even the sum of all negative drifts is at least $`-Pt\ge-P^{-1}`$. The error absorbs this after division by $w$. Reading a signed bit in every piece, or choosing how to use the signed bits after arbitrary positive computations, is covered by the same global $G$. For $`|S|=o(P)`$ the upper bound tends to zero since $`d(S)\le |S|/m`$. With full support a classifier can check all local affine systems by binary elimination and AND the answers. There are $`O(\ell)`$ variables and equations per piece, including unit and matching constraints with disabled coefficients set to zero. A row supplies a solution. Weighting a column's local equations by a putative solution would cancel every edge yet leave odd charge. A fixed elimination schedule with pivot selection and row updates costs $`O(\ell^3)`$ Boolean gates per piece. Computing both polarities gate by gate uses only raw complements and a constant factor more binary gates. Even charging all $P$ NOTs this fits $`P^4`$. Advantage one is consistent with the direct lower estimate on total drift.

## Reproduction and prior work

Run `python3 -B verify.py` from this ticket directory. [The driver](verify.py) extracts the pinned checks into a temporary directory and verifies all thirteen SHA-256 digests when the result is present. It uses the checkout's Lean 4.19.0 with `--trust=0`, warnings fatal, and the sibling Mathlib installation checked at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

* [Extensions.lean](Extensions.lean) proves the exact cut at every live set and at the root for a function increasing in the independent rails. [Contrast.lean](Contrast.lean) proves the two local moments from equal event masses, derives cancellation on finite products and bounds the squared centered sum by $`\sum_i R_i/2`$. All five declarations and the three [pinned declarations](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/Hidden.lean) report only `propext`, `Classical.choice` and `Quot.sound`. Application to the circuits, physical graph, three premises, choice of laws, identification of expectations, costs and asymptotics are hand arguments.
* [The independent enumeration](check.py) tested all 65,536 four-bit classifier tables on two unequal laws and all 101,324 admissible classifier and support pairs. Exactly 400 pairs had negative signed sum. It used exact common exterior lists and checked the local edit comparison, the centered change of law and the signed accounting. On two linked triangles it checked 256 placements of binary table data and marks, covering 4,608 enabled tuples. These small controls have no hardness guarantee.
* The pinned [edit audit](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/edits.py) passed 6,654 tables, 1,422,192 states and 1,053,762 monotonicity edges. The [hidden-index audit](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mean-gap/hidden.py) passed 256 classifiers, 768 pairs of conditional means, 24,576 empirical thresholds and 256 connected restrictions.

[Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) clips a monotone target to an interval of weights. Here an arbitrary erroneous classifier must be checked on all cheaper extensions, with arbitrary pins on deleted bits. [O'Donnell, Theorem 8.35](https://arxiv.org/pdf/2105.10386#page=218) gives the product decomposition behind the pinned variance argument. [Koroth and Sarma v2, Theorem 1](https://arxiv.org/pdf/1404.7443v2#page=3) and the [journal record](https://doi.org/10.3233/FI-2017-1515) concern orientation and depth for CLIQUE. [Jukna and Lingas, Definition 1.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=3) and the [journal record](https://doi.org/10.1016/j.jcss.2022.05.003) concern terms witnessing prime implicants. The present resource is a fixed raw support shared across an entire unrestricted-depth classifier, measured by the actual signed marginals of the same pair of laws.

I compared the program and historical semantic indexes, including the [earlier term-width comparison](https://github.com/amcnamara/research-complexity/blob/42a097028f6d120fb27a2a6c2731abac35c61d17/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance/checks.md), with primary statements and external searches for limited negations and sparse orientation. I checked references and citations under the preprint and publication identifiers for orientation and Boolean analysis, the two width records and the clipping preprint. The offline graph included S2AG CS v2 through 10 November 2026 with citation coverage starting in 2020, Crossref to arXiv through July, arXiv metadata through 25 December and selected OpenAlex additions through 26 December. The local index flagged stale entries, the clipping preprint lacked an S2AG match and I did not verify every journal revision or subsequent citation. **Priority remains open.**
