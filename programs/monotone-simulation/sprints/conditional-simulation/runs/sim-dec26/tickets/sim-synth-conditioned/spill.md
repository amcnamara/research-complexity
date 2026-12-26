# All proofs in the original list, and what must pass the upper test

**Conditioned inputs.** Keep [the model and the joint reference draw](prefix.md#model-and-law). On one distribution of true old words of a single weight, the probability of a winning proof in **any** polynomial list with full rejection is exponentially small in a power of the old order. This applies to the unmodified TABLE construction including all ordinary fallbacks. The estimate is per prescribed list, with the **same old population** before choosing the list. No history or proof shape restriction is needed.

For a list required to reject only at $`w+g`$, $`g=\lceil\sqrt{\log_2N}\rceil`$, the conclusion is different. On each purchased entry, essentially all its conditioned winning mass must be matched by acceptance of false graphs at a range of larger displacements. One proof on the **false** side survives along an entire increasing sequence. This does not identify that proof with a true-side proof. Only acceptance probabilities are compared between the two sides.

## A pair fixed before the list

Use an increasing nonconstant function $F$ on $m$ flags, with all minimal true words of weight $h$. Suppose every positive binary DAG for $F$ requires at least $`2^\Lambda`$ gates and $`\log_2(m+2)=o(\Lambda)`$. Then for sufficiently large parameters there are a law $`\nu`$ on its minimal true words and a law $`\zeta`$ on all false words such that

```math
 \mathbb E_\nu G\le\mathbb E_\zeta G+2^{-\Lambda/8}
 \quad\text{for all positive }G\text{ of size at most }2^{\Lambda/8}.
\qquad (5)
```

Indeed apply [the two-position case of minimax (3)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications). Otherwise a law on tests would have expected drop above $`2^{-\Lambda/8}`$ on every true-minimal and false pair. Take $`R=\lceil8(2m+1)2^{\Lambda/4}\rceil`$ samples. The independent bounded tail for each difference in $`[-1,1]`$ and a union over at most $`2^{2m}`$ pairs fix strict count separation on every pair. A single positive count threshold then computes $F$ by increasingness, at cost at most $`R2^{\Lambda/8}+2R^2\lt2^\Lambda`$. In particular any such test rejecting all false words has acceptance at most $`2^{-\Lambda/8}`$ on $`\nu`$. The one-sided comparison with **possible** false hits in (5) will also be used. Compare [TABLE (9)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution), which gives a uniform subfamily for the zero false-hit case.

## Two concrete old graphs

Use old HC at order $v$, $`r=\binom v2`$ and $`k_0=\lceil v/2\rceil`$, with old central weight $`a=\lfloor r/2\rfloor`$. In both cases a fixed substitution $`X(x)`$ of the flags into the old graph uses **one distinct edge per flag** and constants elsewhere. It has weight $`a-h+|x|`$ and correct answer $`F(x)`$. Optional edges are available for raising the weight without changing the answer.

* **Sparse host input.** Use any sufficiently large side $`u\le v/128`$. Assume a bipartite host of maximum degree three whose perfect matching bit on subgraphs requires positive size $`2^{\lambda u}`$ for a fixed $`\lambda\gt0`$. This is the Boolean size consequence of [the public declaration at 377e003c, lines 92–107](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107), the nonuniform degree-three statement of note 000153. See [the lower team's independent comparison](https://github.com/amcnamara/research-complexity/blob/8e22575e75ffbb2ce5a2713d81f3f647ece2ca20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md). I take this external input separately and did not rebuild the library. Reading the $`m\le3u`$ host flags solves the all-pairs subgraph promise, with a smaller constant if needed to absorb input counts. Here $`h=u`$ and $`\Lambda=\lambda u`$. Take one panel vertex per host edge, joining disjoint pairs, and a clique of $`k_0-u`$ padding vertices fully joined to the panel except that one padding vertex reads the corresponding $m$ flags on its panel edges. A clique of size $`k_0`$ needs all padding and a matching of size $u$.
* **Published clique input alone.** Take $`y=\lfloor(v/128)^{1/4}\rfloor`$, $`m=\binom{y^4}2`$, $`h=\binom y2`$, using clique of size $y$ on $`y^4`$ vertices. [Cavalar, Kumar and Rossman v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20) at parameter $`1/12`$ allows $`\Lambda=c y\log_2 y`$ for a sufficiently small fixed $`c\gt0`$. The panel uses the flags as its internal edges, and $`k_0-y`$ padding vertices form a fully joined clique.

In both cases put the remaining old vertices in an independent set. They may meet only padding vertices, missing at least two of them. The panel and padding alone have at most $`k_0+2v/128`$ vertices, and the padding has at least $`k_0-v/128`$. Before adding optional edges the total even with all flags high is less than $`r/3`$ eventually. With all flags low the padding clique and all available optional edges alone give at least $`2r/3`$, since
```math
 (1/2-1/128)^2+2(1/2-2/128)(1/2-1/128)\gt 2/3 .
```
Fill to the required constant count. On a false flag word $z$ raise further optional edges in a fixed order. Write $`X_d(z)`$ for the resulting false graph of weight $`a+d`$. Since $`|z|\le m`$, these graphs exist simultaneously and form a chain

```math
 X(z)\subseteq X_{m-h}(z)\subseteq\cdots\subseteq X_{\lfloor r/12\rfloor}(z).
\qquad (6)
```

Both choices satisfy $`m-h\le\lfloor r/12\rfloor`$ eventually. For the sparse host this includes the single-panel mechanism of [the reviewed native projection](https://github.com/amcnamara/research-complexity/blob/8e22575e75ffbb2ce5a2713d81f3f647ece2ca20/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md#finite-projection), here with a weight adjustment.

## One fixed wiring compared with several final histograms

Fix the old weight $a$ and enlarged $V$ as in [the joint law](prefix.md#model-and-law). Use the **same** core, spare links, slot positions, pools and initial histogram throughout, including on all later old weights. They implement $w$ on old weight $a$. Fix a menu $B$ and member $j$. The reference draw at any old word $X$ of weight $l$ still uses $`b/2+X_i`$ uniform highs in each group as before. Use the final histogram for $l$ rather than $a$, that is, move $`2(l-a)`$ counts from $`D_0`$ to $`D_1`$ with the signed difference. This gives weight $`w+l-a`$. Do not rebalance the cross budget.

The actual draw starts before the old word, with exactly $`b/2`$ highs per group and the corresponding uniform initial profile. Use the ordered injections and remaining bijections, then independently choose one uniform low slot in the block of $j$ in each group. Permanently wire its rails to $`(X_i,0)`$. Mask the negatives of $`a+g`$ uniform reserve positions of $j$ and use genuine constant pairs elsewhere. Any insufficient draw gives constant zero. Thus one positive circuit serves **every** old word following the draw. On each old false word of weight $`l\le a+g`$, add $`a+g-l`$ of the masked reserves. Genuine rails of this upper false extension dominate the wiring, so every draw rejects it.

Here is a useful two-sided refinement of [the previous inverse comparison](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/menu.md#reverse-a-specified-placement). For every fixed old word, except on outcomes of mass at most $`\exp(-\Omega(r^8))`$ under **each** law, the probability ratio of actual to reference at a completely specified placement before revealing the marks is

```math
 \frac{(n_0+2l)!\,(n_1-2l)!}{n_0!\,n_1!}
 \prod_{i:X_i=1}
 \frac{b}{b+2}\frac{C_{i1}}{C_{i0}+1}\frac{h_i}{b_j-h_i+1}
 =1+O(r^{-2}).
\qquad (7)
```

Here $`n_s`$ counts final $`D_s`$ degrees, $`p_s=n_s/V`$, $`C_{is}`$ counts edges in the relevant pool with both endpoints of that degree, and $`h_i`$ counts designated highs in that block. The same formula holds at weight zero by the empty product. Lower one high in each positive group. There are $`h_i`$ choices, each having initial live probability $`1/(b_j-h_i+1)`$. Its pool loses one high pair and gains one low pair, giving the ordered injection ratio $`C_{i1}/(C_{i0}+1)`$. Remaining role and label counts are unchanged. Individual fill probabilities give $`b/(b+2)`$ and the two histogram counts give the leading factor.

For a quantitative check require all final pool counts within relative $`r^{-3}`$ of pool size times $`p_s^2`$, and all data block high counts within this error of half. Every designated block has size $`\Omega(r^{16})`$ since $`N=\Theta(r^{16/\epsilon})`$. Every pool is larger by a diverging factor. With independent indicators before conditioning on the total, the failure probability in a block or pool is $`\exp(-\Omega(r^{10}))`$, even with half the allowed error. Conditioning costs only polynomial factors since the prescribed total is a mode or next to it. This applies to either initial or final sampling. In the actual draw at most one edge changes per pool or block, and frequency changes are $`O(r/V)`$. Thus initial accuracy at half the tolerance ensures final accuracy. Good states are feasible and reversible. The same estimates include aborts. The leading factorial ratio is $`(p_0/p_1)^{2l}(1+O(r^2/V))`$ by expanding the factors. Distribute the powers over the groups. Each normalized term is $`1+O(r^{-3})`$ and there are at most $r$. All constants are uniform over menus. Conditional on the final placement the high live marks are independent uniform designated highs in their groups, since each inverse choice has the same probability. Zero marks are independent uniform designated lows, and the reserve mask remains independent.

## The mass that must survive on a false chain

For fixed $`B,j`$ let $W$ be the probability on $`X(x)`$, $`x\sim\nu`$, of a winning proof of entry $j$ under the reference law. Let $`A_d`$ be its probability of **any** genuine acceptance on the shifted reference at $`X_d(z)`$ with $`z\sim\zeta`$. Let $J$ be the probability over $`z\sim\zeta`$ and one actual draw that a proof on the initial false input $`X(z)`$ survives on the entire chain (6) with the same active leaves. Suppose the charged entry has size at most $`2^{\Lambda/8}`$. Put $`e=\exp(-\Omega(r^8))`$ for the tail in (7). There exists $`\xi=O(r^{-2})`$, nonnegative, with

```math
 (1-\xi)(W-e)\ \le\ J+2^{-\Lambda/8}
 \ \le\ (1+\xi)A_d+e+2^{-\Lambda/8}
 \qquad(m-h\le d\le\lfloor r/12\rfloor).
\qquad (8)
```

Indeed fix a winning proof before revealing marks on a good true placement. The chance of losing any needed negative is at most $`(3+a+g)t_j/b_j=O(r^{-15})`$ by the uniform zero and reserve marks. Apply (7) to bound acceptance by the actual draw below by the left side of (8). For each fixed draw, composing with $X$ gives a positive flag circuit at the allowed price. Apply (5) and average. On a false acceptance the wired rails only increase along (6), so the same proof works throughout. This proves the first inequality. At each later word genuine rails dominate wired rails. Use the upper side of (7) at that word to finish. There is no factor for the length of the chain.

### Consequences for proposed transfers

1. **The actual ordinary list.** Under eventual polynomial ordinary HC size, [TABLE (28)–(30)](https://github.com/amcnamara/research-complexity/blob/4b62f57a1deddde82c4d9176ae9e5afc1ef2cecb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md) supplies exact signed entries on separate matchings whenever $`\beta+\gamma\lt1/2`$. Every entry has $`J=0`$, even after masking its matching negatives. So $`W\le 2^{-\Omega(\Lambda)}`$ on the common old law, **including all uncharged bypasses and the exact fallback**. If $`\Lambda/\log N\to\infty`$, each fixed polynomial size fits eventually. Summing over the polynomially many members of $B$ and averaging over any independent menu law still gives $`2^{-\Omega(\Lambda)}`$. In particular some old true input has at most this success. Under the sparse input use $`u=\lfloor v/128\rfloor`$ to get $`2^{-\Omega(v)}`$. From the clique theorem alone obtain $`2^{-\Omega(v^{1/4}\log v)}`$. These bounds concern the specified pooled test. The existence of other possible tests from ordinary size remains open.
2. **Rejection can vary by entry.** The same conclusion holds if each entry entirely rejects one later false layer in (6), even at its own displacement. Even a single exact mask-free test rejecting a shifted false distribution with high probability has the quantitative tradeoff (8). Under the sparse input take $`u=\lceil c\log_2N\rceil`$ for a sufficiently large fixed $c$ depending on size and desired inverse-polynomial loss. The displacements can then be taken from $`2u`$ through $`\lfloor r/12\rfloor`$, since $`m-h\le 2u`$. For $`u=\lceil(\log_2 N)^2\rceil`$ the loss is smaller than any inverse polynomial at every fixed polynomial price.
3. **Only the assigned rejection gap.** Sum (8) within the sampled menu. A nonnegligible probability of any winner requires comparable **expected count** of accepted false tests at each later displacement, allowing different displacements per entry. For probabilities of at least one hit the count-to-probability loss is at most the menu size. Enforcing extra rejection arbitrarily far beyond the required layer can therefore invalidate a proposed transfer. Large later acceptance on its own gives no low-side proof. For instance a branch requiring more than $`w+g`$ positives can create later acceptances and still vanish on every low input.

### A direct bound on the old minimal orbit

There is also a particularly simple test independent of (6). With **full** rejection each actual draw rejects every old false word, by dominance of genuine rails without adding any reserve. For a fixed positive draw of size $s$ accepting a fraction $p\gt0$ of the uniform old $`k_0`$-cliques with just their internal edges present, take $`\lceil(v+1)/p\rceil`$ independent permutations of the input vertices. Some OR covers all minimal words since there are at most $`2^v`$. It is safe on every false word and computes old HC by increasingness. Thus if old HC requires $`2^L`$ positive gates,

```math
 p\le(v+2)(s+1)2^{-L}.
\qquad (9)
```

The two embeddings above supply $`L=\Lambda`$ with their respective parameters. Apply (7) and proof survival at this old minimal weight, using its own histogram. The same exponential loss holds on this **uniform** orbit. For comparison, on [TABLE's fixed outside layout](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md#the-test) a positive test requiring the data thresholds for a single fixed old clique is already sound at every weight on the layout. Its success on the minimal orbit is $`1/\binom v{k_0}\ge2^{-v}`$. If a full-cube answer is desired one can require the nonvariable core edges of that layout to be present, because this subgraph suffices. To retain zero matching price use positive conjunctions only. This last example uses known roles and concerns the fixed layout. It illustrates the scale in (9) under the sparse input.

## Verification

[Spill.lean](Spill.lean) checks the two-sided product estimate, comparison of masses and persistence when increasing masked coordinates. With the [pinned setup](prefix.md#verification) and `Spill.lean` the only axioms were `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B spill.py` for [the finite checks](spill.py), which cover 6,792 filling margins, 1,635 shifted likelihoods and 488,280 mask and proof configurations. The distributional argument, trust in the cited size inputs, gate accounting and all asymptotic conclusions remain outside these checks.
