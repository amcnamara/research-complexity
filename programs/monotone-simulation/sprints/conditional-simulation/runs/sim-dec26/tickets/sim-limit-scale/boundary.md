# Native HALF-CLIQUE at a variable cap

Use [the common law and costs (1)](reached.md#cost-convention) at `05fc3dcc4cc0701736d9e33ff034cb2b3d69c516`. At each large order $V$, let $`N=\binom V2`$, $`\ell=\log_2 N`$ and require success at least $`(1+\gamma_N)/2`$ on **each** graph of weight in $`[N/3,2N/3]`$ for existence of a $`\lceil V/2\rceil`$-clique. This is native HC. The schedule $`0\le q=q(N)\le C\ell`$ can be arbitrary. Fix $`A\ge1`$ bounding total mean costs by $`N^A`$ and guard depth $`h\ge3`$ throughout. No ordinary-size assumption is needed for this direction.

## The two conclusions

Use $`A'=\lceil2A\rceil+10`$ and the constants $`\lambda,\beta`$ in [the anchored estimate (1)–(2)](../sim-limit-raw/anchor.md#parameters-and-comparison) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` with exponent $`A'`$. In particular $`\beta=\lambda/16`$ with $`1/\beta`$ integral. Put

```math
v=\lfloor V^\beta/2\rfloor,\quad t=\lceil v/2\rceil,\quad
n=\binom v2,\quad B=\lfloor V/4\rfloor,\quad L=\binom B2 .
```

Join a clique of size $`\lceil V/2\rceil-t`$ to the pool of $B$ vertices and isolate all remaining vertices. Define $F$ by [the minimum on reached prefixes (4)](reached.md#pay-for-the-tree-that-actually-runs) for these pins. In all cases $`F=O_h(G)`$, $`G=2^a-1+M\sqrt r`$, $`M=(A\ell)^{h-1}`$, $`a=\min(q,\lfloor\log_2 M\rfloor)`$ and $`r=q-a`$.

**Arbitrary positive continuations.** For $`\gamma_N\ge1/N`$, at order $v$ every band of $d$ consecutive weights admits one exact positive circuit provided

```math
1\le d\le n+1,\qquad (d-1)F\le c_0 N\gamma_N . \qquad (8)
```

This includes all weights if $`F=0`$. A single degree works across all such caps, starts and orders. The circuits may depend on the band. In particular (8) holds with $G$ replacing $F$ and a possibly smaller constant depending on $h$.

**Clipped comparisons.** Suppose that for each transcript the branch depends positively only on weight cuts and answers exact on at most $D$ consecutive weights, returning zero below their interval and one above. Allow $`1\le D\le\ell^c`$ with $c$ fixed. The output on a reached transcript must be that branch on the actual input. For these laws

```math
N\gamma_N\le O(D F)+o(1)\le O_h(D G)+o(1). \qquad (9)
```

For $`q\ge1`$ the remainder in the last bound is absorbed. For $`q=0`$ the clipped upper bound is exactly zero. This last bound has no minimum margin hypothesis.

## Transfer of the signed estimate

Here are the checks for applying [the two placement sizes](../sim-limit-depth/transfer.md#two-sizes-of-live-vertex-set) at `24446049fb5963bbb96b7547cedf122cbc5a15b5`. All the initial completions and placements are central because the extreme fractions tend to $`1/2`$ and $`9/16`$. Independently take a uniform set $S$ of $`s=v`$ or $`s=2v`$ pool vertices. Fix its exterior from the product word $X$. Except for probability smaller than every inverse polynomial, each outside pool vertex sees at most $`s/5`$ neighbours in $S$ and the outside clique number is at most $`s/32`$. Indeed $`p\le3/16`$ and the same concentration and clique bounds apply. Since $`s/5+s/32\lt t`$, the label reduces to a $t$-clique inside $S$ for all internal completions.

**Support.** Write $`\xi_s`$ for the probability of a transcript depending on at least two internal edges after this restriction. For each actual answer take an OR over paths, conjoining the corresponding frozen descriptions with the earlier outcomes on that path. Push complements to literals. This has fixed depth at most $`h+2`$ and polynomial size because $`2^q\le N^C`$ and the draw was truncated. Use [the clique switching estimate (6)](../sim-limit-shallow/switching.md#iteration-and-the-support-bound) at `9a99866c5e800af2857eca8ea9f3e911494447ee`, enlarging its fixed exponent to cover the path representations. At the intermediate size $`U=\lfloor B V^{-1/8}\rfloor`$ the combined support is at most $`q V^{1/100}`$ except with probability at most $`2V^{-6}`$ eventually, by the per-gate failure estimate there. Two surviving edges in the final thinning require at least three vertices. Thus

```math
\xi_s\le2V^{-6}+(q V^{1/100})^2(s/U)^3,\qquad n\xi_s=o(1/N).
```

The last exponent in $V$ apart from logarithms is $`2/100+5\beta-21/8\lt-2`$ after multiplying by $n$.

**Variation off a marked edge.** Use $`s=v`$. Let $`A_e`$ indicate that at some setting of internal edge $e$ the positive continuation frozen at the corresponding transcript of $X$ varies over the other internal edges, keeping that setting. We need the following replacement for [(10) of the depth-three proof](../sim-limit-depth/transfer.md#unrestricted-branches)

```math
J=\mathbb E\sum_{e\in E(S)}b_e A_e
=O_{h,A,C}\left((n/L)V^{-\lambda}\ell^{2h}\right),\qquad nJ=o(1/N).
\qquad (10)
```

At each bias in $`I'`$, the sum of transcript pivotal probabilities is at most $`\mathbb E_p|Q|/\theta=O(\ell^h)`$ by mandatory marking and (6) of the [read proof](reached.md#marking-and-the-signed-estimate). For the joint comparison fix $X$, the draw and the masks first. Conditional on a given marked edge being internal, $S$ is uniform with its endpoints prescribed. First average over the uniform remaining vertices. The anchored estimate compares extreme fillings off that edge to independent additions and deletions of rate $`\delta=V^{-\lambda}`$, losing $`O(V^{-1/2})`$. The mark ignores its own bit, so the sum over the two settings costs at most eight times the term at the actual value in expectation. Positivity then enlarges both shifts to the entire pool. The mean gap of the continuation frozen at $`T(X)`$ between these two shifts is $`O(\delta\ell^h)`$. Indeed integrating the actual output means at $`(1-\delta)p`$ and $`(1-\delta)p+\delta`$ gives $`O(\delta)`$ by translation. Transcript changes cost $`O(\delta\ell^h)`$ by integrating the fixed-bias pivotal bound along the two ordered couplings by uniform edge arrival times. The couplings stay in $`I'`$ eventually.

Finally (6) bounds the number of marks by $`O(\ell)`$ outside the exceptional tail. Including the normalization gives

```math
J\le\frac n{L\theta}\left(O(\ell V^{-1/2})+
O(\ell\delta\ell^h)+O(LN^{-6})\right).
```

This proves (10) since $`\theta^{-1}=O_{h,A}(\ell^{h-1})`$ and $`4\beta\lt\lambda`$. The exposure of a prefix in the analysis never conditions the original product shifts or the uniform choice of $S$.

**Signed correction.** Use [the literal replacements and comparison (11)](../sim-limit-raw/bands.md#remove-both-signs-of-a-literal). Discard to zero if the transcript depends on at least two internal edges, or if it depends on one and the output depends on at least two internal edges. In the second case that edge is both forced and witnesses $`A_e`$, so total discard probability is at most $`\xi_v+J`$. Replace any remaining rising literal by zero with probability $`b_e`$ and a falling literal by one always. A fall forces a pivot. Constants stay fixed and all further cases have a constant transcript, hence a positive implementation. The change of mean in the two literal cases is $`-u x_e`$ with $`u=b_e`$ or $`-1`$, respectively. Set $`u=0`$ elsewhere.

For the actual truncated output $y$ this gives

```math
\mathbb E\left|u-\sum_{e\in E(S)} b_e\Delta_e y\right|
\le n(\xi_v+J)+J=o(1/N).
```

Indeed off the discards the remaining nonliteral outputs with at least two relevant positions have $`A_e=1`$ at every internal edge. By independence the signed sum averages with factor $`n/L`$ from the full sum in (7). Thus $`|\mathbb E u|\le O(n F/N)+o(1/N)`$.

Condition now on the good exterior. This preserves the estimate since $`|u|\le1`$. A final independent uniform vertex bijection gives mean edge value $`|x|/n`$ on each data input $x$ for any distinguished edge. Relative to the original acceptance probability averaged over these good embeddings, the corrected positive mean changes by $`-\mathbb E[u\mid\mathrm{good}]|x|/n+o(1/N)`$ uniformly, counting both truncation and discards. Within (8) choose $`c_0`$ sufficiently small. The common pointwise guarantee leaves separation at least $`\gamma_N/2`$ between the two labels, since $`(d-1)/n\le1`$ and $`\gamma_N\ge1/N`$.

Choose $`m_0=\lceil2^{10}(n+1)/\gamma_N^2\rceil`$ independent positive draws. Hoeffding and a union bound over $`2^n`$ words give a fixed list within $`\gamma_N/8`$ of all means. An integer threshold on the list, or a constant for a one-label band, is exact. The total binary cost $`O(m_0(V^{A'}+1)+m_0^2)`$ includes positive threshold counting. Here $`m_0=O(V^6)`$, so the degree in the smaller edge count is $`O((A'+12)/\beta)`$. Every order $v$ is obtained by taking $`V=(2v)^{1/\beta}`$. This proves (8) with no random bits needed at evaluation.

## Clipped comparisons and necessary suffix reads

Use $`s=2v`$, $`n'=\binom{2v}2`$ and [the shifted comparison (17)–(21)](../sim-synth-mixtures/shift.md#a-comparison-of-two-different-weights) at `ac03f2bdf876f238dd30fcc5058c54fda2d82685` as applied to [these same pins](../sim-limit-depth/transfer.md#shifted-comparison-for-clipped-answers). There are no designated atoms or survival events. The internal count $k$ falls between $`n'/8`$ and $`n'/4`$ except with superpolynomially small probability. A $t$-clique fits at count $k$, and a balanced bipartite graph fits at count $`k+D+2`$. Use the former at the auxiliary weight $W$ and the latter at $`W+D+2`$. Independent uniform relabellings give one-edge means differing by $`\omega=(D+2)/n'`$ with at least $`1/8`$ slack on both sides.

If $`U_\tau`$ is the branch response at provisional label zero, use

```math
Y(X)=U_{T(X)}(W(X)+D+1)
```

in (7), recomputing $W$ for both bit settings. This bounded response is independent of the masks and of $S$. The cited one-edge comparison applies since a pivot has mark one. The other marks are paid by the available slack up to the exceptional tail. Indeed the ordinary contribution to $`\omega\sum_{e\in E(S)} b_e`$ is $`O(D\ell/(n'\theta))=O_{A,h,C}(D\ell^h/n')=o(1)`$, using (6). On longer paths use at most $`n'`$ marked internal edges, costing $`O(D N^{-6}/\theta)=o(1/N)`$ after averaging. Multiple relevant edges cost $`O((D+2)\xi_{2v})=o(1/N)`$. The argument uses the unconditional tail, with no prefix selection event in the conditioning. Therefore the pointwise gap before truncation satisfies

```math
\gamma_N\le-\omega\,\mathbb E\sum_{e\in E(S)} b_e\Delta_eY+o(1/N)
\le O(DF/N)+o(1/N).
```

The last step uses marginal inclusion $`n'/L`$ before (7), giving (9).

**When the suffix must be used.** Suppose $`r\to\infty`$ and a clipped law attains $`\gamma_N=\Omega(DG/N)`$. Since $`I_a=O(m)=O(M)`$, (4) and (9) force $`j_*=\Omega(r)`$. In fact, for **any** trees with the fibre promises of (4), let $`J_B`$ denote the length on the reached prefix. Restarting those trees at $H$ also gives an admissible family. For any $`u\gt0`$,

```math
j_*\le 2\mathbb E\min(J_B,H)
\le 2u+2\sqrt{\mathbb E H^2\,\Pr(J_B\gt u)}. \qquad (11)
```

Taking $u$ a sufficiently small positive multiple of $r$ and using (3) proves $`\Pr(J_B\gt u)=\Omega(1)`$. Thus many live reads are needed even given the actual prefix for free. This test is averaged over draws, biases, restrictions and the reached completion. For $`r=0`$, (9) instead requires $`I_a=\Omega(m)`$ at the matching scale when $`q\ge1`$. Bounded positive $r$ does not force long suffix reads. A construction with only $a$ NOTs can already attain this order, since $`m=\Theta(M)`$ there.

## Exactly zero NOTs

For clips there is a direct proof with no error term. Put $`W=\lceil N/3\rceil`$. A yes graph at $W$ can contain a $`\lceil V/2\rceil`$-clique. A no graph at $`W+D`$ can lie in a balanced bipartite graph. Both weights are central eventually. In any draw there is one branch, so its provisional-one response at $W$ is at most its provisional-zero response at $`W+D`$, by the two endpoints of each clip and positive composition. The signed advantage is at most zero. Fair constants attain zero.

For **arbitrary** positive continuations strict advantage is possible. By [the positive vote](../sim-limit-padding/votes.md#positive-draws) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`, with $`R=\binom{V}{\lceil V/2\rceil}`$ give constant one mass $`(R-1)/(2R-1)`$ and each positive clique term mass $`1/(2R-1)`$. Every draw costs at most $N$, and the signed advantage is at least $`1/(2R-1)`$ even on the full cube.

There is no inverse-polynomial advantage along any infinite sequence of zero-cap orders. Otherwise the same voting lemma with $`J_0=\lceil8(N+1)/\gamma_N^2\rceil`$ draws gives an exact positive circuit on the entire middle third with at most $`4J_0N^A+2J_0^2\le V^E`$ gates for a fixed integer $E$ along that sequence. Here is a contradiction independent of any sparse matching assumption. Use the anchored estimate at exponent $E$ and its own constants $`\beta_E,\lambda_E`$. Plant in the same $B$-vertex pool with threshold $`k=\lfloor V^{\beta_E}\rfloor`$ by joining a fixed clique of $`\lceil V/2\rceil-k`$ vertices. Every completion is still central. Fix the anchor edge to one. The exact positive circuit must accept all complete $k$-sets through the anchors. On independent remaining edges of bias $`\delta_E=V^{-\lambda_E}`$, its acceptance probability is at most $`B^k\delta_E^{\binom k2-1}=o(1)`$ by a union bound. This contradicts the lower bound $`1-V^{-1/2}`$ from the anchored comparison.

With the separate [sparse matching premise of (6)](../sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at the same positive-vote revision, the voting bound gives the sharper $`2^{-\Theta(V)}`$ optimal unrestricted advantage even on the middle promise. Indeed exact positive size there is at least $`2^{\Omega(V)}`$, whereas the displayed sample size bound on gates is $`N^{O(1)}\gamma_N^{-4}`$. The clique-term vote supplies the other direction.

## Checks

[Suffix.lean](Suffix.lean) checks the restart inequality, a finite version of (11) with an explicit lower probability, and the incompatibility of the ordered clip responses with any positive margin. In its notation a lower bound $4dr$ on the minimum mean together with $`\mathbb E H^2\le c r^2`$ gives probability at least $`d^2/c`$ of more than $dr$ reads for any competing family. All four printed axiom sets lie within propext, Classical.choice and Quot.sound in the [read proof environment](reached.md#checks). [zero.py](zero.py) checks the exact term-vote gap on all 29,558 central graphs at orders five and six, 964 weight pairs and 8,564,609 clip endpoints. The probability estimates, embeddings and constructions remain hand arguments.
