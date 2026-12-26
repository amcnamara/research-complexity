# LIMIT handback · locating the density costs a prefix

**Candidate answer.** On native HALF-CLIQUE (HC), the crossover for signed advantage is governed by the number of guards **left after** the first $`\lfloor\log_2\log_2 N\rfloor`$ answers. Let $`N=\binom V2`$, $`\ell=\log_2 N`$, $`a_0=\lfloor\log_2\ell\rfloor`$ and $`a=\min(q,a_0)`$. For integer $`1\le q=O(\ell)`$ the factor is

```math
C(N,q)=2^a-1+\ell\sqrt{q-a}\asymp\begin{cases}
2^q,& q\le a_0,\\[0pt]
\ell\sqrt{1+r},&q=a_0+r,\quad r\ge0.
\end{cases}
```

This is a bound for all allowed guard strategies. They need not literally estimate a density or arrange their tests into independent groups. The number of reached transcript changes above the crossover can have the larger order $`\ell(1+r)`$.

## Two senses of sharpness

Use all sufficiently large labelled orders $V$ and clique threshold $`\lceil V/2\rceil`$. Fix the cap schedule $`q=q(N)`$ first. Assume a **finite input-independent law** at each order, with at most $q$ NOTs per draw and polynomial mean binary size. Count input negations and all binary expansions. Wires, constants and sharing are free. After any prefix of earlier NOT answers is fixed, the next NOT input has a positive unbounded-fan-in depth-two description. Their total size over all frozen prefixes, even unreachable ones, has polynomial mean. Each word of weight in $`[N/3,2N/3]`$ must be correct with probability at least $`(1+\gamma_N)/2`$.

**Unrestricted positive continuations.** Under these conventions the following existence statements are equivalent.

1. Such laws exist with $`N\gamma_N/C(N,q(N))\to\infty`$.
2. There are integers $`1\le d_N\le N+1`$ tending to infinity such that for every start $`l\in[0,N+1-d_N]`$ a positive circuit of polynomial size is exact on all words of weights $`l,\ldots,l+d_N-1`$. The circuit may depend on the start.

One polynomial degree must work across orders and starts on each side. It can change across implications. For any fixed $`\alpha\ge0`$ one can instead require the first ratio to be $`\Omega(\ell^\alpha)`$ and the second width to be $`\Omega(\ell^\alpha)`$. The two directions use no ordinary-size premise.

* From laws to bands, [equation (10)](marked.md#transfer-to-exact-positive-bands) gives every span up to $`c_0N\gamma_N/C(N,q(N))`$ that fits at the smaller order $v$ with $`V=v^{1/\beta}`$. The inverse exponent is a fixed integer depending only on the polynomial bounds. This covers every sufficiently large $v$, even when $`q(N)`$ fluctuates. The logarithms of the two input counts are comparable with a fixed factor. A span is one less than the number of weights. For constant width the implication gives at least one layer. The sampling step uses $`\gamma_N\ge1/N`$, automatic eventually for the divergent ratio. For the constant-order ratio with a small implied constant, the same proof works with $`\gamma_N\ge c/N`$ for any fixed $`c\gt0`$ because its additive errors are $`o(1/N)`$.
* From bands to laws, [the comparison](clips.md#a-single-construction-on-both-sides-of-the-crossover) at the **original** lengths gives signed advantage $`\Omega(d_N C(N,q)/N)`$ for widths at most any fixed power of $`\ell`$. For the divergent statement trim the width to at most $`\lfloor\ell\rfloor`$. For the power statement trim at $`\max(1,\lfloor\ell^\alpha\rfloor)`$. A short interval can always be extended before clipping. The cost is polynomial in the worst case, including all answers and the guard tree.

These are existence implications. They do not assert a same-order reduction from every particular law to a band of a prescribed size. For $`q=0`$ there is no positive transition charge to normalize by. A positive law with inverse-polynomial central advantage already gives a positive circuit on a full smaller HC cube by the [central embedding and sampling](../sim-limit-raw/bands.md) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`, with no literal corrections.

**Clipped continuations at the original lengths.** If the continuation is positive logic on weight cuts and clipped answers on bands of at most $D$ weights, for any fixed polylogarithmic width bound, [equations (11)–(15)](clips.md) at `1543ee69f991ccc4d6234b7b71dc3d6d6c7234db` give an upper bound $`O(DC/N)`$. Given the positive answers of width $D$ at every start, the construction attains this order in that same class. It uses only one clip per transcript. Thus under the **additional** premise of ordinary polynomial HC size, known-weight complementation gives a sharp single-layer scale $`\Theta(C/N)`$.

In particular when $`r\to\infty`$ with $`r=o(a_0)`$, the alternative factor $`\min(2^q,\ell\sqrt q)`$ divided by $C$ has order

```math
\min\left\{\frac{2^r}{\sqrt{1+r}},\sqrt{\frac{a_0+r}{1+r}}\right\}
\longrightarrow\infty.
```

The larger factor therefore overstates the attainable single-layer gain. A general unrestricted law reaching that larger factor divided by $N$ would itself imply diverging exact width. For instance, $`r=\lfloor\tfrac12\log_2 a_0\rfloor`$ would force width of order at least $`\sqrt{a_0/\log_2 a_0}`$ at the smaller lengths. Ordinary size alone has not supplied these laws. No unconditional separation of two existential statements about unknown positive HC circuits is claimed.

## Why the prefix is not free

1. [Range of possible prefixes](range.md) at `9f89de7305e470db9da66aac28304821cba78cec`. Under the final product mask every possible prefix ordinal lies between the all-zero and all-one completions. Averaged over a fixed density interval the expected difference is $`O((2^a-1)/\ell)`$. The switching code records the signed offset of a chosen prefix from the ordinal on the lower completion of the encoded image. That image only fixes formerly live bits. Truncating the spread at $`2^j`$ when bounding depth $j$ gives expected maximum suffix depth $`O(q-a)`$ over the whole interval. Using all prefixes in the switching union would lose this improvement.
2. [Signed marking](marked.md) at `3a801da630b3ee1974245a2ba0343cdb4646eb8e`. An achieved prefix can determine the value of a later read. The second moment of a centered answer at bias $`1/4`$ can then be $`9/16`$ instead of $`3/16`$. Use the stopped moments for each frozen prefix **before** selecting, take the square root conditionally and average with Cauchy–Schwarz. Add all live prefix pivots to the selected suffix reads. This restores invariance of membership under changing the marked bit and forces every transcript pivot. The previous [two-anchor comparison](../sim-limit-raw/reads.md) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` now gives the smaller signed slope in the exact positive conversion.
3. [Sharp test and construction](clips.md). Along $D$ additions, the unmarked increments of the provisional-zero response must account for its initial label gap unless the path encounters a mark. Charge the latter event times the gap itself. The conditional query tail and binomial slice ratios absorb this loss. The [paired placement](../sim-limit-advantage/hidden.md) at `28671e5f1665534ec0cc6654c357d9a27845a4c8` transfers the estimate to the two HC labels. The lower construction spends $`\min(q-1,a_0)`$ NOTs on a nested grid and the rest on fresh comparisons. It includes $`q=1`$ with no preliminary search.

The [matching transition example](../sim-limit-adaptive/levels.md#matching-examples) at `dc9018452b80c90e65647525126fa18dd97fe2f2` uses fair output polarities. Frequent drops there can be offset by rises, while both still count as transitions. At $`q=\lfloor\ell\rfloor`$ the signed order here recovers $`\ell^{3/2}`$, versus order $`\ell^2`$ transitions.

## Limits and next decision

[The weighted estimate](marked.md#use-the-moments-before-selecting-a-prefix) applies to a bounded response depending on the completed weight, including the one in [the scattered-weight argument](../../reports/2026-12-26-132218-alignment.md#why-the-signed-estimate-survives) at `2fd124adb3ee8f036fa37e1c30e7e2164f6b4ead`. The signed improvement requires averaging over the density. Its proof has no dependence on which response is used to evaluate the completed word. This checks that input to the transfer only.

The comparison supplies only a small bias over a fair response. [The small-error repair](../sim-synth-quantiles/result.md#test-on-limits-actual-laws) at `0b70c9d787b106f99afb89e67d05e6854f784b58` gives no same-capacity upgrade from this guarantee. Its population obstruction persists. Couple the preliminary buckets in order first and use the conditional fresh counts at a common index when the buckets agree. For a yes word followed by a no word $D$ weights higher, the same clip cannot fall and a higher bucket dominates. A no followed by a yes at the same weight also cannot cause a drop. Thus all the ordered tails can fail to drop along a central alternating tuple at the compressed capacity $`k(u+1)`$ of the construction. This concerns that score and readout. A different high-accuracy law remains possible.

For a control, [the positive layer cap (6)](../sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`, **assuming its sparse matching input**, gives $`N\gamma_N=O(C\ell)`$ for the unrestricted law. As in [the earlier ceiling](../sim-limit-raw/result.md#consequences-and-first-missing-step), take $`v=\lfloor V^\beta\rfloor`$ for each source order. The estimates use $`v\le V^\beta`$ and $`v=\Theta(V^\beta)`$. Cap (10) at a quarter of the smaller input count and place the resulting band centrally. The logarithmic cap rules out saturation and gives the stated bound when $`\gamma_N\ge1/N`$. The smaller advantages satisfy the bound trivially. The sparse premise enters only this control.

**Next test.** Check the offset decoder (3), selected score (8) and short-path absorption (13) independently. For a construction under ordinary size, even the cap $`q=a_0+1`$ would suffice if its pointwise signed advantage were $`\omega(\ell/N)`$ at one fixed degree. The clipped single-layer calculation rules this out for that method. Whether ordinary polynomial size implies any such improvement with unrestricted continuations remains open. This result concerns native HC.

## Prior work and verification

[Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) give the decision tree of monotone queries for a circuit with few NOTs. [Rossman, Lemmas 4.1–4.3](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) give switching and combined multi-switching background. [Cohen, Ganor and Raz, APPROX/RANDOM 2014, Theorem 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol028-approx-random2014/LIPIcs.APPROX-RANDOM.2014.618/LIPIcs.APPROX-RANDOM.2014.618.pdf#page=7) bound coin distinguishability. [Limaye and coauthors v2, Theorem 3 and Section 5](https://arxiv.org/pdf/1809.04092v2#page=6) give small monotone coin formulas. Here the selected suffix depends on an earlier ordinal computed on the same bits, while the final response can be arbitrarily deep. The main deductions are the offset bound, marking and the short-path comparison, combined with the three pinned LIMIT predecessors.

Priority remains open. Searches covered adaptive switching, monotone decision trees, random restrictions and the coin problem, including the program and historical indexes, semantic paper matches, academic title queries and reference and citation checks for arXiv 2301.00136 and 1809.04092, DOI `10.1007/978-3-030-58150-3_23`, 10.4230/LIPIcs.APPROX-RANDOM.2014.618, 10.1145/3313276.3316339 and 10.1137/19M1276467. The historical index reported stale data and was lexical. The academic indexes reported S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv July 2026. Reference coverage was incomplete, including missing lists for coin papers. The linked statement versions govern the comparisons.

**Replay.** Run `python3 -B` separately on [ranges.py](ranges.py), [marked.py](marked.py) and [clips.py](clips.py). Their finite tests passed, as did the earlier [switching](../sim-limit-adaptive/switching.py), [comparison](../sim-limit-advantage/groups.py), [placement](../sim-limit-advantage/hidden.py), [anchor](../sim-limit-raw/anchor.py), [read](../sim-limit-raw/reads.py) and [band](../sim-limit-raw/raw.py) controls. [Range.lean](Range.lean), [Marked.lean](Marked.lean) and [Clips.lean](Clips.lean) passed under Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. I checked the compiled imports and used the pinned executable directly with the existing library paths in `LEAN_PATH` and `--trust=0 -DwarningAsError=true`. The 13 printed axiom sets lie within propext, Classical.choice and Quot.sound. Formal coverage is local to the specified lemmas. The general decoder, probability bounds, estimates, embeddings and circuit arguments remain hand proofs awaiting independent review.
