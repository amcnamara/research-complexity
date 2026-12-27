# The optimum order of decoded rank tests for the positive product

**Candidate.** Use the [positive product game](scan.md) $`w_v=a_v b_v`$ on the bare pyramid with $`N=n(n+1)/2`$ sites, $`J=N-n`$ internal. Let $T$ have arbitrary finite matrix blocks $`Q(w)`$ over any field $K$. Its rows index Alice inputs with auxiliary row indices and its columns Bob inputs with auxiliary column indices. Let $H$ be its largest rank on a legal labelled rectangle, retaining all auxiliary indices. Then

```math
L_n=2+4J+n+4\sum_{k=1}^{n-1}\lfloor k/2\rfloor+\lfloor n/2\rfloor \ \le\ \sup_{T\ne0}\frac{\mathrm{rank}_K T}{H}\ \le\ C(N+1) \qquad (1)
```

for an absolute constant $C$. Thus this entire family of tests gives order $N$. In particular the actual number of terms is at least $`L_n`$ over every field. The upper bound in (1) applies **only to the test**. It gives no upper bound on the true number of terms. A test depending separately on the private inputs can have additional power, as happened for the [bare XOR game](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/result.md).

## From monomials to configurations

Write

```math
Q(w)=\sum_{S\subseteq V}(-1)^{|S|} C_S\prod_{v\in S}w_v,\qquad r(S)=\mathrm{rank}_K C_S.
```

By the [two monomial bases](scan.md#strongest-single-rectangle-for-either-polarity) the rank is $`\sum_S r(S)`$. At an apex condition failure the rank is $`\sum_{S:o\notin S} r(S)`$ where $o$ is the apex. At a generation label $v$ including a bottom label the maximum legal rank is

```math
H_v=\sum_{S:v\notin S,\ S\cap\mathrm{ch}(v)=\varnothing} \mathrm{rank}_K(C_S-C_{S\cup\{v\}}). \qquad (2)
```

Indeed the children are set to zero and $v$ to one. This removes all monomials using a child and combines the two choices at $v$. Fixing only one private zero at each child suffices to attain this rank. Each rank in (2) bounds $`|r(S)-r(S\cup\{v\})|`$. Multiplication of a block by each term of an exact field partition just scales rows and columns on that term's support. Rank subadditivity gives the claimed inference to the number of terms.

Call the undirected edges in (2) legal toggles. They change one bit of the configuration $S$ when both children are empty, or unconditionally at a leaf.

## A test charging more than the number of necessary sinks

Use diagonal blocks by direct sums of scalar coefficient families. Write $`U=2^N`$. Use two copies of $`C_S=1`$ for all $S$, charging $U$ at the apex condition alone and contributing $`2U`$ to global rank.

In each row pair adjacent sites disjointly from the left, with one singleton if necessary. For a group $G$ of size $`b=1`$ or $2$, take a path $P$ from the apex ending at a common parent, including that parent. For a singleton use either parent, or $`P=\varnothing`$ at the apex. Write $`d=2`$ in an internal row and $`d=0`$ on the bottom. Use

```math
C_S=1[P\subseteq S,\ S\cap G\ne\varnothing] \quad\text{with multiplicity}\quad 2^{|P|+b+d}.
```

These coefficients vanish without the apex. An edge toggling a path site makes no change in the coefficient. If the site is needed, some immediate successor on the path or in the group is already occupied. At a site in $G$ a legal toggle contributes exactly when all of $P$ is occupied, all other group bits are zero, and the children are empty. There are $`2^{N-|P|-b-d}`$ such edges for that site, hence its rank charge is $U$. No other site is charged. The global rank contribution is $`(2^b-1)2^d U`$. This proves the lower bound in (1) with maximum charge $U$. Pairing gains $`2^d U`$ per pair over treating the two sites separately.

At $`n=2`$ this gives nine terms. Reading the root and descending left first gives two apex-condition exits, a left success, two right successes and four double failures. Thus **nine is exact**. The minimum covering DAG has sixteen nodes. A fifteen-node DAG would need eight sinks by [the sink lower bound](scan.md), and would be a binary tree. Any such rectangle cover tree can be made disjoint with no extra leaves. At each node intersect both children with the incoming rectangle. If neither child already covers the whole rectangle, both cover its entire row set or both cover its entire column set, by taking the cross of two missing coordinates. Split on the other side. This would give an eight-term identity. The sixteen-node upper bound is in the scan comparison.

## The uniform cut estimate

Under the uniform law on configurations the legal-toggle dynamics are the **North-East model** up to a change of coordinates and a free boundary at the bottom. The relevant general result is [Cancrini, Martinelli, Roberto and Toninelli, section 6.4, Theorem 6.15](https://arxiv.org/pdf/math/0610106#page=30) on a positive spectral gap above the critical vacancy density. See also [Chleboun and Martinelli, Remark 2.4](https://arxiv.org/pdf/1212.5425#page=5) on uniform finite-box gaps. Here is a direct finite argument at density one half, so the estimate requires no external threshold, mixing or boundary assumption.

Order vertices from top to bottom and consider a real function $f$ on configurations. Put $`S^i=S\mathbin{\triangle}\{i\}`$ and let $`c_i(S)`$ be the indicator of a legal toggle. We prove an absolute bound

```math
\mathrm{Var}(f)\le C_0\sum_i\mathbb E\, c_i(S)(f(S)-f(S^i))^2. \qquad (3)
```

Take $`h=256`$, $`D=h(h+1)/2`$. A bad event $`b_i`$ is the existence of a path of $h$ steps from $i$ on which every site **after** the initial site belongs to $S$. Its indicator does not depend on bit $i$. From one starting site the expected number of reachable sites two levels later is at most $`1/4+3/8+1/4=7/8`$. Both outside positions require two specific sites, and the middle one requires itself and either predecessor. By revealing two fresh layers at a time and using a union bound over the seeds,

```math
\Pr[b_i]\le\epsilon=(7/8)^{128},\qquad 4(D+h+1)\epsilon\lt1.
```

Let $`B_i`$ be the forward cone including $i$ through distance $h$. Its size and the number of cones containing any fixed site are at most $`D+h+1`$. This second bound follows by counting possible ancestors at each distance.

Let $`D_i f`$ be the difference of the conditional expectations through bit $i$ and through the preceding bit. These orthogonal differences sum to $`f-\mathbb E f`$. For $`g_i=1-b_i`$, averaging over all later bits gives

```math
\lVert D_i(g_i f)\rVert_2^2 \le \tfrac14\mathbb E\,g_i(S)(f(S)-f(S^i))^2.
```

Indeed subtracting the average over bit $i$ at fixed other bits gives half the toggle difference and commutes with averaging later bits. For the bad term,

```math
D_i(b_i f)=D_i\left(b_i\sum_{j\in B_i}D_j f\right),\qquad \lVert D_i(b_i f)\rVert_2^2\le\epsilon\sum_{j\in B_i}\lVert D_jf\rVert_2^2.
```

Earlier differences and constants drop out since the conditional mean of $`b_i`$ is independent of the revealed bits through $i$. For a later difference outside the cone, integrate its own bit first. The bad indicator does not use that bit. For the inequality take conditional expectation through $i$, apply Cauchy–Schwarz with conditional bad probability at most $`\epsilon`$, and use that subtracting the earlier conditional mean is an orthogonal projection. Orthogonality handles the sum inside the cone.

Use $`(x+y)^2\le 2x^2+2y^2`$ and sum over $i$. The bad terms contribute less than half the variance, so

```math
\mathrm{Var}(f)\le\sum_i\mathbb E\,g_i(S)(f(S)-f(S^i))^2.
```

On a good configuration clear every occupied strict descendant reachable by an occupied path from $i$, without testing $i$ itself. Work from the deepest such site up. This is legal since a still-occupied child would have been reachable too. Toggle $i$ and undo in reverse order. These are legal moves since no descendant depends on $i$. The path changes only sites in $`B_i`$ and uses at most $`2|B_i|`$ toggles. Cauchy–Schwarz along the path and counting possible starting configurations prove (3). Explicitly, with $`A=D+h+1`$, each directed legal move can be charged from at most $A$ cones, at most $`2^A`$ starting configurations per cone by agreement outside, and at most $`2A`$ occurrences per path. The path inequality adds at most $`2A`$ more as a factor. Thus $`C_0=A(2A)^2 2^A`$ suffices.

## From cuts to ranks

Apply (3) to a zero-one function $f$. If $`\mathbb E f\le 3/4`$ then $`\mathbb E f\le4\mathrm{Var}(f)`$. Otherwise $`\Pr[f=1,o\notin S]\gt1/4`$. Multiplying by $U$ and counting each undirected edge twice gives

```math
\sum_S f(S)\le 4\sum_{S:o\notin S}f(S) +8C_0\sum_{\{S,T\}\ {\rm legal}} |f(S)-f(T)|.
```

Apply this to $`f_t(S)=1[r(S)>t]`$ for integer thresholds from zero through the largest rank minus one. Each vertex contributes its rank in total and each edge contributes the absolute rank difference. Use (2) and the apex rank formula. This proves the upper bound in (1), for instance with $`C=8C_0`$. The probabilities and variances are real even when all matrices have positive characteristic.

[Lean](Levels.lean) proves the finite threshold summation under a cut inequality and edge difference bounds. [The replay](toggles.py) checks the two-step calculation and constants, the complete legal clearing paths and the block contributions through side five. The variance, graph identification and application to general matrices are written arguments. No assertion of independent verification or priority is intended.
