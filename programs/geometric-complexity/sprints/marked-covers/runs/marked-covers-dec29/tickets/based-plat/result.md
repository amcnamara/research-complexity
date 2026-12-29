# One based plat for every signed score at a fixed length

**MARKS · candidate for the marks obligation.** Given unary $n\ge1$, set $k=n+1$. Print one plat with $4k+2$ strands and $30k$ crossings for the connected sum of $k$ positive $T(3,5)$ knots. Fill at $1/15$. One list of $n+\binom n2$ based words suffices for all objectives. In connected five-sheeted actions the transformed traces give exactly the Boolean singles and pair products. For weight $s$ on the $n$ visible bits let $w$ be the least odd integer at least $s$. Each response has $8^{w-1}$ cover classes over this base.

* [Source proof](source.md) gives the cap paths, the two substitutions on generators, the sign at each passage and the ordered longitude. The round trips hold as group identities with the presentation relations, including before filling.
* [Five-sheeted words](short.md) gives the cap classification and an optional quadratic list preserving **elements** with exactly $238n^2$ letters in total. A second option uses only ports of the participating triples for **traces**. Both options require the stated target and filling.
* [Expanded plat](#one-expanded-plat) applies two separately published arguments. The source proof and its action counts have no geometric transfer premise.

## Output and costs

Run `python3 -B plat.py 3` from this directory for the exact dictionary at $n=3$. Use `python3 -B short.py 3 --plat` for the quadratic-size version. Add `--traces` only when every requested observation is a trace of a listed word. All three use the same diagram and actual surgery word. Neither an action nor an objective is a printer input.

The [printer](plat.py) numbers slots and generators starting at one. In `crossings` a positive index takes its right input over its left. A positive top letter $j$ denotes the oriented down meridian $d_j$ at slot $2j-1$. A negative letter inverts it. In the summand alphabet the order is $m,a_1,b_1,\ldots,a_k,b_k$. Evaluate `top_to_summands` on the down tuple to get this ordered tuple. Evaluate `summands_to_top` in the other direction. In `paths` follow the signed `loops`, then the front approach to `front_port`. Products retain travel order. The permutation convention in the checks is usual function composition, rightmost acting first. One can take inverses of right path-lifting permutations to use left actions.

| Output | Literal length in its indicated alphabet |
|---|---:|
| Preferred longitude and slope relator | $30k$ and $1+450k$ |
| Basing loop for block $i$ and its based longitude | $3(i-1)$ and $6i+24$ |
| All summand generators as top words | $9k^2+k+1$ |
| All down generators as summand words | $2k^2+6k+1$ |
| Exact probes from the literal longitudes | $3n^2(n+9)$ |
| Short probes, preserving elements on filled actions to $S_5$ | $238n^2$ |
| Endpoint probes, preserving only the required traces | $16n+254\binom n2$ |

For example, $b_i$ takes $6i-3$ top letters and $a_i$ takes twice that plus one. In the reverse list, after the first generator, block $i$ adds $2i+3$ and $2i+1$ letters. Every visible longitude occurs once alone and once per incident pair, hence $n$ times in the complete list. No powers in the output require decompression. Each signed index takes $O(\log(n+2))$ bits. Copying the lists and writing their indices is deterministic and polynomial in unary $n$. The compact printer avoids constructing the cubic probe list. With these literal spellings its element list first beats the cubic list at $n=71$. The meridian loops use the common front plane and named regular ports of the printed diagram. Even routing each approach separately along a grid of diagram size incurs only polynomial overhead.

A labeled action can be supplied by the $2k+1$ down permutations. Pair with inverses, propagate, check the lower caps and test the linear slope word. This takes $O(k)$ operations in $S_5$ and the same scan recovers all internal labels. Prefix products in the two substitutions give linear work on supplied actions, or one may directly evaluate their quadratic literal lists. At most quadratic further work suffices for the readings, even in the exact version by evaluating the singleton words once. No choice among different completions of an action is needed. Relabeling all generators together commutes with both maps.

## Multiplicities and the common witness

The [classification](short.md#local-classification) forces the trivial action or a fixed double transposition as the common meridian image. For the latter there is one cyclic and there are eight active choices per summand. Write $e_i$ for their respective bits zero and one. The same element $m$ satisfies $l_i=m^{e_i}$ on the whole action. The filling equation requires exactly that $1+15\sum_i e_i$ be even. All visible bits $x_i=e_i$ extend with exactly one padding bit, one for even $s$ and zero otherwise. Odd total weight forces an active factor, hence image $A_5$ and transitivity. In particular the all-zero visible vector is realized by an active last factor. The trivial representation is the only extra action if disconnected actions are admitted.

There are $15\cdot8^w$ labeled actions per vector. Connected covers up to isomorphism over the fixed base are transitive actions modulo one simultaneous relabeling, by [covering space classification, Hatcher §1.3](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=77). Each orbit has size $120$ by the trivial centralizer. Equivalently, after fixing $m$, its eight-element centralizer in $S_5$ acts freely and transitively on the active choices of any one block. Fix the first active choice and retain all $8^{w-1}$ other choices. Independent centralizer conjugations at the different factors preserve their longitude images but can change the cover. Conjugating individual marks outside the common basing can even change a product trace.

## All scores, including ties

Let $\tau_i,\tau_{ij}$ denote the traces on one and the same cover, in singleton then lexicographic pair order. With $d=(5-\tau)/4$ coordinatewise, one has $d_i=x_i$ and $d_{ij}=x_i\oplus x_j$. The linear change $z_{ij}=(d_i+d_j-d_{ij})/2$ gives $x_i x_j$, with inverse $d_{ij}=x_i+x_j-2z_{ij}$. Thus the entire response hull maps affinely and bijectively to the correlation polytope. This is [De Simone's cut and Boolean quadric correspondence](https://doi.org/10.1016/0012-365X%2890%2990056-N) applied to the simultaneous readings.

For every signed score $F=\sum_i u_i x_i+\sum_{i\lt j}v_{ij}z_{ij}$, define $c_i=2u_i+\sum_{j\ne i} v_{\min(i,j),\max(i,j)}$ and $c_{ij}=-v_{ij}$. With $q$ ranging over all probe indices,

```math
             8F=\sum_q c_q(5-\tau_q)
                 =5\sum_q c_q-\sum_q c_q\tau_q .
```

`trace_weights` returns this integer offset and the trace coefficients. The identity is pointwise. Every maximizing vector and every cover in each maximizing fiber survives, regardless of signs, zeros or ties. Under coefficient magnitudes at most $2^B$, the singleton magnitudes are at most $(n+1)2^B$ and the offset magnitude is at most $5(n(n+1)+\binom n2)2^B$. The bit cost per accumulator is $B+O(\log(n+2))$. The transformation uses $O(n^2)$ additions and small integer multiplications. The pointwise identity also holds for real coefficients. For binary rational input, clear a positive common denominator of bit length bounded by the sum of the input denominator lengths. It gives no algorithm for finding an optimum.

## One expanded plat

At the published comparison revision `c6ce5106c6df4bc6e9ac3c8f9dbf2c873f61efc3` the [framed period](../framed-period/period.md) and [single filling](../one-filling/proof.md) use the same signs, down meridians, caps and front basepoint as [this source](source.md). The conclusions below use those two candidates, including the geometric dependencies stated there. Their proof files are pinned at `2b29420068b3e31b2ef0ba2055c2c34a4cb19919` and `0051039becb4fdd6ebca6909520c2a414ef57506` respectively.

Take period $60$ for the filled $S_5$ actions, since both fillings have trivial sign character and $A_5$ has exponent $30$. Here $b=2k+1\ge5$ needs no stabilization. The braid has $30k$ letters with exponent sum $10k$ by (1) of the source. Hence the second construction prints one closed hyperbolic integral homology sphere described by a plat and $1/15$ slope, with crossing count

```math
            240(4k+1)(62k+1)-1190k.
```

The first construction preserves each top tuple and the filling condition in both directions. Copy the selected probe words on the same down ports. Recover a summand action by the original inverse substitution on those ports. This preserves the whole marked action result and all the score conclusions. The actual preferred longitude of the expanded diagram comes from its own oriented traversal. No group identity between the two manifolds is asserted. The short replacement words have no general growing-degree guarantee. For such a transfer copy the exact source words under a period valid for all target groups requested.

For a concrete check let $F=x_1-x_2-x_3+x_1x_3$. The maximizers are $100$ and $101$, respectively with one and $64$ classes. [The tie replay](tie.py) reads the two pinned programs `one-filling/filling.py` and `framed-period/replay.py` from the comparison revision with `git show`. The source, compact and trace versions gave identical expanded bytes. Each supplied action below was traced over the same $1{,}011{,}160$ crossings with output writhe $103{,}960$. The original wiring, raw product and preferred longitude agreed at the matched ports. All three actions passed the filling.

| Visible bits | Last bit | Score | Pair $(2,3)$ in the trace version |
|---|---:|---:|---|
| $000$ | $1$ | $0$ | Same element |
| $100$ | $0$ | $1$ | Same element |
| $101$ | $1$ | $1$ | Different conjugate, same trace |

## Verification boundary

Run from the repository root with Python 3.12 or newer, Git history including the comparison revision, and the pinned Lean toolchain.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/based-plat
python3 -B "$d/check.py"
python3 -B "$d/verify_short.py"
python3 -B "$d/tie.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/Seams.lean"
node graph/github_math.cjs "$d/source.md" "$d/short.md" "$d/result.md"
```

* [Crossing replay](check.py) passed on all $600$ exterior pairs in $S_5$ with a cyclic neighbor. Reversing signs but keeping the downward order on returns got $240$ wrong. At one fixed first double transposition, $81$ of $50{,}625$ two-block tails closed. In three blocks the filled counts for $00,01,10,11$ were $8,8,8,512$ at fixed meridian. Dropping the second basing path spoiled all $512$ both-active pair readings. All $120$ relabelings passed on the padding-only control. A ten-letter exterior action with noncommuting local longitude images distinguishes the order even though the five-sheeted images commute.
* [Short-word tests](short.md#replay-and-attribution) check the two extra lists, their different guarantees and the failure outside the filling promise. The opening `programs/geometric-complexity/probes.py` separately reproduces the prior finite count through $n=7$.
* [Lean 4.19.0](Seams.lean) reports only `propext` for `capStep`, `closure`, `readBack`, `writeBack`, `rawSeam`, `chainComm`, `orderedLongitude` and `printedFactor`. It proves the group identities at one cap, the five-pair closure, the conjugated generator round trips, and the ordered product with framing correction for any chain satisfying the stated seam equations. The diagram, return-prefix invariant, traversal recurrence, identification with topology, implementation, counts, short formulas, score and geometric transfer are outside this formalization.
* The [independent fiber review](../check-fibers/review.md) at `69ba4ae935aa5dbfacfa8c52fd90e1abd7357a57` covers the historical statement alone. The [geometry review](../check-filling/review.md) at `c7f70dddab902cb339f2691f5c8e06df3f0d0713` covers the pinned geometry and conditional implication. Neither supplies an independent verdict on these new word maps.

## Comparisons and remaining test

At `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` compare [the opening control](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/programs/geometric-complexity/PROBES.md#L15-L27), [the torus table](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/unmarked-icosahedral-fillings.md#L21-L25), [the frame rule](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/longitude-phase-gates.md#L9-L19) and [the plat convention](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/high-distance-cover-transfer.md#L5-L13). The abstract responses and counts were already stated. The added work specifies the literal paths and inverse substitutions and shortens the evaluated marks.

[Cavicchioli and Lambropoulou, v2, 19 December 2023, §3.1](https://arxiv.org/pdf/2308.07291v2#page=5) supply the linear conversion. I checked that version of equation (1), without comparing every figure in the [journal edition](https://doi.org/10.26493/1855-3974.3317.25b). [Eisermann, Pacific J. Math. 231 (2007), Proposition 2.5, Corollary 2.6 and Theorem 3.1](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf) supplies the connected-sum and Wirtinger rules. [Clark and Saito, v1, 24 February 2018, Definitions 3.1–3.2](https://arxiv.org/pdf/1802.08899v1#page=4) keep the longitude as a function of a representation, with the writhe correction used here. The [word-map comparison](short.md#replay-and-attribution) explains why constant size for fixed five sheets is already suggested by finite simple group interpolation. No priority or optimality claim is made for the constants.

The local program and history searches covered meridional amalgamation, longitude products and plat transport. Semantic and scholar searches included knot colouring, longitudinal mappings, plat closure and finite simple group word maps. The 29 December 2026 run used the arXiv 316 overlay through that day, S2AG CS v2 of 10 November with citing year from 2020, July Crossref matches and selected same-day updates. I checked cached primary pages and web versions, and traced both directions under preprint and journal identifiers where available. OpenAlex incoming and Semantic Scholar updates overlap. Several reference requests were unavailable or throttled, in particular for the plat conversion. The published De Simone comparison used the abstract plus the displayed identity. Coverage leaves priority open.

The next distinct test is independent review of the actual generator substitutions and the $238$-letter equality, including the wrong-order and out-of-scope controls. Bounded incidence of top letters does not establish short disjoint embedded loops. These results concern representation of the responses and leave cancellation complexity open.
