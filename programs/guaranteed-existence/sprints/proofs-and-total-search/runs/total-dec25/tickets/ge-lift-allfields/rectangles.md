# From local residuals to arbitrary labelled rectangles

Use the [binary relation (1)–(6)](balances.md) and the [logical test (7)](moments.md). Let $J$ denote the all-ones matrix. For **every** decomposition over the reals into rank-one terms $M_i$ supported on valid rectangles, with arbitrary choices of labels, one has

```math
 \sum_i M_i=J\quad\Longrightarrow\quad
 \sum_i\|M_i\|_{\max}\gt 2^{m/2},\qquad
 \|M\|_{\max}=\max_{x,y}|M(x,y)|.
\qquad (11)
```

In particular signed unit rectangles require more than $`2^{m/2}`$ copies, despite the polynomial **number** of terms over every field. A polynomial number of real terms needs at least one entry of magnitude $`2^{\Omega(m)}`$. This is a lower bound on magnitude. Its logarithm is compatible with the binary weights in (3).

## Testing a single rank-one term

Use independent uniform input strings $x,y$ only for the analysis. The decoded logical word $z=z(x,y)$ is uniform. Fix $T$ of size $t$. Its sign character on the product input satisfies

```math
 \left|\mathbb E_{x,y}\,M(x,y)\chi_T(z(x,y))\right|
 \le \|M\|_{\max}\,2^{-kt/2}
\qquad (12)
```

for any real rank-one $M$, even without a support assumption. To see this write $M(x,y)=u(x)v(y)$ and apply Cauchy–Schwarz in $y$. In the square of the inner average on $x$ take independent copies $x,x'$. Averaging the two signs over the tables gives exactly the indicator that $x,x'$ agree on the $kt$ involved addresses. Indeed one differing address leaves an independent fair sign in the product. Agreement has probability $`2^{-kt}`$. Thus the squared correlation is at most $`\|v\|_\infty^2\|u\|_\infty^2 2^{-kt}`$, proving (12). This is the character calculation underlying the pattern matrix method, compare [Sherstov, Theorem 4.3](https://arxiv.org/pdf/0906.4291v1#page=17). We use no extra flip bits and only need the estimate one character at a time.

Take the truncated Walsh polynomial

```math
 h(z)=\sum_{|S|\le D}Q(\chi_S)\chi_S(z).
```

Orthogonality gives $`\mathbb E h=1`$ and $`\mathbb E_z h(z)f(z)=Q(f)`$ for every polynomial $f$ of degree at most $D$. If $M$ has label with failure indicator $a$, then $`h(z)M(x,y)=(ha)(z)M(x,y)`$ everywhere. In particular we never require the rectangle to fix one local failing pattern. Write $b_T$ for the Walsh coefficient of $ha$ at $T$.

* If $`t+3\le D`$, then $`b_T=Q(a\chi_T)`$ is bounded by $`8N^{2(t+3)}\delta`$ in absolute value.
* Otherwise expand $a$ on its at most three coordinates. There are at most eight coefficients, each of magnitude at most one. Their translations in $h$ only use sets of size at most $t+3$, and coefficients above $D$ in $h$ are zero. Thus $`|b_T|\le8N^{2(t+3)}`$. Above $D+3$ the product coefficient itself vanishes.

There are at most $`B^t\le N^{5t}`$ sets of size $t$. With $`\rho=N^7 2^{-k/2}=N^{-13}`$, summing (12) using the two bounds yields

```math
 \left|\mathbb E_{x,y} h(z) M(x,y)\right|
 \le 8 N^6 \|M\|_{\max}
 \frac{\delta+\rho^{D-2}}{1-\rho}
 \lt 2^{-m/2}\|M\|_{\max}
\qquad (13)
```

for a nonzero labelled term. Indeed $`13(D-2)\ge N`$, so $`\rho^{D-2}\le N^{-N}=2^{-m}`$. The scalar multiplier is at most $`48N^6 2^{-m}\lt 2^{-m/2}`$ for $`N\ge32`$. Summing (13) against a decomposition of $J$ gives (11). This proof does not assume bounded local computation, small rectangle descriptions or sparse use of the labels.

In fact let $U$ be the minimum signed unit count and $R$ the infimum of total maximum-entry mass over labelled real rank-one sums. Keeping the coefficient in (13), then expanding (6) in signed copies, gives

```math
 \frac{2^m}{48N^6}\le R\le U\le 8F\,2^{3k}2^m .
```

Thus both logarithms equal $`m+O(\log L)`$. The dual argument parallels [Potechin and Zhang, preprint, Proposition 1](https://arxiv.org/pdf/2205.03577#page=3) for total coefficient size, with the present test applied to arbitrary two-party factors.

## Every directed endpoint protocol

Use [GKRS, Remark 9 and Definition 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19). On a given pair of inputs the actual edges are the mutual successor and predecessor proposals. For each vertex $v$ run the three deterministic reports at it and its proposed neighbors. With $q$ the maximum local bit cost, the transcript partition has at most $`2^{3q}`$ rectangles for this $v$. The indegree and outdegree are fixed on each. Use the signed weight

```math
 1[v=v_*]+\deg^-(v)-\deg^+(v).
```

The sum is one pointwise by edge cancellation. Away from the distinguished root a nonzero charge requires a source or sink. At the root a proper source with an outgoing edge has zero charge. All other root cases have a required valid label, including a possible weight two. Isolated vertices and self-loops are covered by the same calculation. Splitting the charge into signed units, (11) forces

```math
 2|W|\,2^{3q}\gt 2^{m/2},\qquad
 \mathrm{PPAD}^{cc}=\min(\log_2|W|+q)\gt m/6-1/3
 =\Omega((L\log L)^{1/3}).
\qquad (14)
```

Here $W$ denotes the vertex set, and the last scale uses (1), (4) and (5). A linear upper bound follows by communicating both inputs, choosing one failure, and opening one triangle out of $F$ directed triangles into a path entered from the root. Leave the other triangles intact. The nonroot endpoint bears the chosen answer. This costs at most $`L+\log_2(1+3F)`$.

**Local output conventions.** The lower bound (14) is stated with the fixed labels and public reports of GKRS. If a terminal is allowed a further public decoder of cost $b$ on the same pair, refine each charged rectangle by that transcript at factor $`2^b`$. Even arbitrary one-sided local postprocessing of a transcript can select amongst the original labels at a further factor at most $F$, by splitting its side. If both sides must agree the choice is already constant on a rectangle. Private pointers can be made public by sending their names for at most $`O(\log |W|)`$ additional bits per report. Thus these variants still require $`\Omega(m)`$ combined cost including decoder bits and vertex names. Letting two private strings define a new joint answer with an uncharged two-input decoder changes the output requirement.

## A cover lower bound

Any set of labels covering every input also covers the full logical cube since the word map is onto. If $j$ labels involve together $`u\le 3j\le D-3`$ bits, partition the cube into the $`2^u`$ assignments on those bits. On each cell some one of these tests fails throughout. Its indicator $a$ times the cell indicator equals the cell indicator. The latter has Walsh coefficient mass one on supports of size at most $u$. Thus (7) and linearity would give

```math
 1\le 2^u\,8N^{2(u+3)}\delta
 \le 16N^{-N/4}\lt1 ,
```

since $`u\le D-3`$, $`2^u\le N^{N/4}`$ and $`\delta=2N^{-N}`$. Consequently any fixed-label graph guarantee providing an output on every input has $`\Omega(N)`$ vertices, hence costs $`\Omega(\log L)`$.
