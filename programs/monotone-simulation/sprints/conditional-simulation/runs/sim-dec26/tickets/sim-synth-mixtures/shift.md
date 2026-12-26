# Mixing all logarithmic caps and bounding clipped continuations

[The three-point charge](signed.md) extends to the entire published crossover range, still omitting any $`N^{1-\delta}`$ designated atoms. There is also a matching upper bound on the advantage of clipped comparisons that needs no upper premise on positive band width. Its zero-cap term is **zero**. A constant charge per draw here would lose the main conclusion for rare positive caps.

## All caps on one mask

Keep the model, margin, cost and placement conventions of [(4)–(6)](signed.md#finite-transfer-at-one-degree). Let $`\ell=\log_2 N`$. At each order prescribe any marginal on integer caps $`0\le q\le C\ell`$ for one fixed $C$. In place of $g$ use [LIMIT's factor at cfe522e72](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/result.md). For each cap write

```math
a=\min(q,\lfloor\log_2\ell\rfloor),\qquad
m_0=2^a-1,\quad r=q-a,\qquad
g(q)=m_0+\ell\sqrt r .
\qquad (15)
```

At zero and one this gives zero and one. At $`\lfloor\ell\rfloor`$ the factor is of order $`\ell^{3/2}`$. Define $`A=\sum_{i\notin H}p_i g(q_i)`$ as before. Then the exact band conclusion (5) and ceiling (12) hold with this $A$. In the marginal model use $`A_{\rm all}=\sum_q\pi_q g(q)`$ with the prescribed masses $`\pi_q`$. Both equivalences of [the marginal calculation](profiles.md) hold with this replacement. These statements use the published deterministic-cap estimates as inputs. The mixture may fail every individual cap's pointwise test.

**Why the designated set is compatible with the new estimate.** This requires checking a weighted moment and the sampling order. Take the [two-stage masking experiment](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/range.md#experiment), with $`w`$ a sufficiently large integer multiple of $`\lceil\ell\rceil`$. The final mask has independent retention $`\theta=1/(4096^2 w)`$. Increase the multiple to make $`\theta`$ small enough in [(1)–(3)](mask.md). The width parameter in that lemma can stay at its own fixed value times $`\lceil\ell\rceil`$. Use the very same **final** mask for the simultaneous event $G$ of that lemma. At a live internal edge this event never tests the retention decision at either stage. It uses no live values anywhere.

For each remaining draw of positive cap, use [the marks in (5)–(7)](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/marked.md#conditional-bias-and-a-replacement-for-the-read-set) instead of the full query set. To recall their exact guarantees, let $P$ be the integer prefix of the first $a$ answers. It increases on the cube by the first differing test. At fixed restrictions its values lie between its values at the two extreme completions. Include every live pivot of $P$ in $U$. Start a fresh suffix query tree at each integer $t$ in the entire interval, without feeding it the earlier query history. Write $`Q_t`$ for its live reads. Use

```math
Q=U\cup Q_{P(X)} .
```

Membership of $e$ in $Q$ is unchanged by flipping $`X_e`$. If the prefix changes the pivot is included on both settings. Otherwise the same suffix tree runs until reading that edge or stopping. A live full transcript pivot is always included. The fixed-bias tail for $`|Q|`$ above a suitable constant times $`\ell`$ is $`O(N^{-6})`$ and the mean is $`O(\ell)`$. The integrated mean of $`|U|`$ is $`O(\theta m_0)`$ by the total prefix increase. All are per draw **after** cost truncation. Thus (6) using this $Q$ still gives weights between zero and one with unit weight at a transcript pivot. Here and below (6)–(10) without a source refer to [the signed transfer](signed.md#the-signed-sum-after-conditioning).

Condition on the bias, the draw and both restriction stages including all revealed bits, before applying any survival test. For each live edge let $`c_e`$ be its probability over $S$ of being internal and having $G$ hold, as in (8). Thus $`c_e\le n/L`$ and these coefficients are fixed in this conditioning. For a fixed prefix $t$ the weighted centered sum $`Z_t=\sum_{e\in Q_t}c_e(X_e-p)`$ has conditional second moment at most $`(n/L)^2 H_*`$ by [the weighted tree calculation](Weighted.lean), where $`H_*`$ is the maximum suffix depth over the interval. If there are $K$ integers in the interval, the selected square is at most the **sum** of all $K$ squares. Taking the root in this conditioning and then averaging gives

```math
\mathbb E|Z_{P(X)}|
\le (n/L)\mathbb E\sqrt{K H_*}
\le (n/L)\sqrt{\mathbb E K\,\mathbb E H_*}
=O((n/L)\sqrt r).
\qquad (16)
```

This uses [the integrated estimates (1)–(3)](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/range.md#spread-of-the-prefix), $`\mathbb E K=O(1)`$ and $`\mathbb E H_*=O(r)`$. The suffix vanishes for $`r=0`$. Adding the other marks costs at most $`(n/L)\mathbb E|U|`$. Pairing the two settings in (8) now gives (7) with (15) after division by $`\theta`$ and the bounded conditioning loss. This works for any response in $`[0,1]`$ determined by the auxiliary input and draw independently of the masks and $S$. Average over $S$ **before** bounding that moment.

All other read uses in (9) require only the mark invariance under flipping a bit, mandatory marking, and the fixed-bias mean and tail. In particular (9) drops $`[G]`$ in a nonnegative sum before applying the anchored estimate. The signed difference, exceptional mass and concentration steps therefore give (5) with this charge, and the clique projection then gives (12). Conversely use [the matching clip construction at each positive cap](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover), and fair constants at zero. The lower bound there is uniform in $`1\le q\le C\ell`$ and in any fixed polylogarithmic width range. The per-cap price uses at most polynomially many prefixes, bucket and count branches, layer circuits and binary threshold gates, with the degree fixed before varying $q$ and $N$. This proves the marginal equivalences with the same hypotheses on the normalized rate and absolute margin.

## A comparison of two different weights

Now suppose that once the transcript is fixed, the output uses only weight tests and exact band answers of width at most $D$ clipped to zero below and one above the band, combined positively. Here $`1\le D\le\ell^b`$ with $b$ fixed. There are no other raw inputs to this final combination. For transcript $t$ at weight $W$, let $`U_t(W),V_t(W)`$ be the responses with provisional label zero and one. These functions are nondecreasing in weight and

```math
U_t(W)\le V_t(W)\le U_t(W+D).
\qquad (17)
```

The second inequality uses weights in range. For a clip of width $d$ starting at $l$ the two functions are $`[W\ge l+d]`$ and $`[W\ge l]`$, so positivity proves (17).

**Claim.** With the same designated-set allowance and inverse-polynomial margin as above, every such law satisfies

```math
\gamma_N=O(DA/N).
\qquad (18)
```

This includes arbitrary dependence within a draw. If the corresponding answers at width $D$ exist, the marginal model attains the order with $H$ empty, and the [three-type fixed list](profiles.md#same-probabilities-rare-high-cap-different-answers) attains it after all the high atoms have been designated. This is a statement about clipped observations. Arbitrary positive continuations instead give the band implication (5).

[The comparison for one positive cap](https://github.com/amcnamara/research-complexity/blob/cfe522e7296fa4286cb5f4fd6b0f24b4654a279d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/clips.md#put-both-labels-at-the-same-weight) puts both labels at one weight. For (18) putting the no label slightly higher makes the zero and designated terms disappear, even if their combined mass approaches one.

**Placement.** Use the same $V,B,L$ and mask as before, but take $`v=4\lfloor V^\beta/4\rfloor`$ and join the pool to a clique of size $`\lceil V/2\rceil-v/4`$. Use $p$ uniform on $`[5/32,3/16]`$. The integrated estimates above continue to hold by taking absolute bounds before integration over the shorter interval. Let $W$ be the total auxiliary weight, $`n=\binom v2`$, $k$ the number of ones in $`E(S)`$ and $`s=D+2`$. As in [the paired placements at 4dfaefff9](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/placement.md#constant-transcripts-suffice-for-the-discrepancy), require that each outside pool vertex has at most $`v/5`$ neighbours in $S$ and the outside clique number is at most $`v/32`$. Also require $`n/8\le k\le n/4`$. The combined failure is smaller than every fixed inverse power by a binomial tail and the exterior clique union bound, also after conditioning on $G$.

On success fill $S$ on the yes side with a graph of $k$ edges containing a clique of size $`v/4`$. On the no side use a bipartite graph of $`k+s`$ edges. There is room since $`\binom{v/4}2\le n/8`$ and $`n/4+s\le v^2/4`$ eventually. The exterior conditions rule out a pool clique of size $`v/4`$ using any outside vertex. Both completions are central, with the intended labels. Uniformly relabel inside $S$, giving single-edge means

```math
u=k/n,\qquad u+\omega=(k+s)/n,\qquad
\min(u,1-u-\omega)\ge1/8
```

eventually. The placement and its success test do not use which atom is drawn. Condition on $G$ only for now, counting the other failures separately.

**One-edge calculation.** Write $Y$ for the difference of acceptance at the two placements, yes minus no, averaged over the final vertex permutations. For cap zero and designated atoms with cost within the threshold the transcript is constant on this smaller cube. Then $`Y\le0`$ by (17). Truncated atoms give zero in the modified law. For a remaining charged atom consider the response on the auxiliary **unmodified** product word

```math
y(X)=U_{T(X)}(W+D+1).
\qquad (19)
```

Here $W$ is recomputed at each input to $y$. The pool endpoints stay far enough inside the original weight range. This is a bounded analytic response, independent of the mask and $S$.

If only one internal edge $f$ affects the transcript, call its two values $`t_0,t_1`$ in the order of the edge value. Write $`a_i=V_{t_i}(W)`$, $`b_i=U_{t_i}(W+s)`$, and $`d_i=b_i-a_i\ge0`$. The placement marginals give

```math
Y=\omega(a_0-b_1)-(1-u-\omega)d_0-u d_1.
\qquad (20)
```

Every artificial weight in (19) after setting one edge lies in $`[W+D,W+D+2]`$. By (17) the low and high responses at $f$ lie respectively in $`[a_0,b_0]`$ and $`[a_1,b_1]`$. Consequently $`a_0-b_1\le-\Delta_f y`$. Also $`r_f=1`$ at every auxiliary completion. At any other internal edge the transcript stays fixed, so $`0\le\Delta_e y\le d_0+d_1`$. If no edge affects the transcript, simply use $`Y=-d_0`$ and $`0\le\Delta_e y\le d_0`$ for the unique branch. This includes the case of a mark at a nonpivotal edge.

**Paying for the other marks.** At fixed $`X,p,S`$ in the conditional law,

```math
\omega\sum_{e\in E(S)}r_e
\le \frac{s C_1\ell}{n\theta}
+\frac s\theta\Pr_M(|Q|\gt C_1\ell\mid X,p,S,G).
```

The first term tends to zero because $n$ grows as a fixed power. It is eventually at most $`1/8`$, so the last two terms of (20) pay for every nonpivot increment apart from the tail. The mean of the displayed second term is $`O((s/\theta)N^{-6}/\Pr(G))=o(1/N)`$. The same holds with the bounded factor $`d_0+d_1`$. This uses the unconditional tail **after** restoring the indicator, with no tail premise conditional on a particular surviving restriction.

Finally the probability of two or more relevant internal edges is $`o(1/(sN))`$ by the explicit support estimate in [the signed proof](signed.md#positive-implementation-and-errors), before or after $G$. The sum multiplied by $`\omega`$ is bounded by $s$ even there. Thus on average, counting failed placements by bounded error, we obtain

```math
\mathbb E[Y\mid G]
\le -\frac{s}{n}\mathbb E\left[\sum_{e\in E(S)}r_e\Delta_e y\ \middle|\ G\right]+o(1/N)
\le O(Dg(q)/N).
\qquad (21)
```

The last inequality is (7) with (15) and (19). All errors here are uniform **per charged atom**. Take $Y$ to be zero on failed placements. The success guarantee on the two actual words gives mean difference at least $`\gamma_N(1-o(1))`$ before truncation. The single absolute cost loss is at most $`2N^{-D_0-3}`$. Summing (21) with the original masses gives (18), with no uncharged $`1/N`$ error. The placements change the provisional-label comparison. No restriction on the complexity of the actual band circuits beyond the original size accounting is needed.

## Checks

Run in the ticket directory using the [pinned environment](mask.md#checks).

```sh
python3 -B shift.py
sourceFile="$PWD/Shift.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```

[Integer replay](shift.py) covers 37,800 local comparisons with 5,292 negative derivatives and 5,880 charged extras, plus 393,120 clip endpoints. Of 150 weighted suffix checks, 64 violate an attempted bound by the maximum of the two individual second moments. The test chooses to read the first bit when that bit is one and a second bit otherwise. The sum bound (16) survives. [Lean](Shift.lean) checks (20), absorption, the two slack coefficients and endpoint arithmetic. The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The weighted variance is in [Weighted.lean](Weighted.lean). The estimates and the full transfer are hand arguments.
