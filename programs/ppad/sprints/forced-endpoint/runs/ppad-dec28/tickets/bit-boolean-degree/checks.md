# Comparison and verification

## Decision relative to earlier results

* [bit-model, revision 859628ee8](https://github.com/amcnamara/research-complexity/blob/859628ee8495bbc88271a49909d0d9dbc79f85e8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model/proof.md) supplies the red imbalance and parity identities. On the [sorted matchings](matching.md) the imbalance is $`kb-(k-1)\sigma`$. It takes both $k$ and $`1-k`$ on mixed rows. The linear real formula is legal with unrestricted real extension. Parity stays linear in characteristic two even with Boolean outputs. [The new lower bound](proof.md) rules out **every** bounded real completion of sufficiently small degree in these same indicators.
* [bit-free-completion, revision f9c7593b6](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/completion.md) separated free real, interval, Boolean and fixed-flow costs for signed sums of conjunctions of printed bits. Its [wiring restriction](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/wiring.md) forces exponential coefficient mass on promised rows alone. Those rows each have just one other endpoint, so a linear real endpoint polynomial suffices there. Here the variables and cost both change. Agreement alone costs degree one. The range on mixed rows supplies the additional obstruction.

Before testing, I expected independent pools to obstruct low-degree Boolean functions by a slice junta argument. The actual proof needs only a bound on the range of the completion. It applies to both choices of extra source colour. For blue sources it compares the red-sink rows to a forced zero. For red sources it compares a forced one to the blue-sink rows.

**Failed controls.** If a known index were always among the chosen sinks, testing its red version would cost one indicator. Choosing all subsets avoids that shortcut. Likewise, if every nonzero source of index $i$ were always paired with the same sink index $i$, a polynomial could sum red sink indicators multiplied by the absence of the corresponding source. With just one unpaired index this costs degree two. Independent lists prevent that cancellation. Guard bits are zero at all heads, so names do not carry the partner. In contrast, on this very family $`S(0)`$ has first bit $b$, printed as a constant truth table. Charging a general circuit for the indicator polynomial would require an additional conversion that fails on this restriction.

## External comparison

The averaging method is classical. [Nisan and Szegedy, Computational Complexity 4 (1994), pp. 307–309](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=7) give symmetrization in Lemma 3.2, the grid bound of Ehlich–Zeller and Rivlin–Cheney in Theorem 3.3, and Markov's inequality in Theorem 3.4. Only the established Markov bound is needed as an analytic input here. The [1992 conference record](https://doi.org/10.1145/129712.129757) and [journal record](https://doi.org/10.1007/BF01263419) can be conflated by indexing. The theorem numbering follows the journal PDF.

[Ben-David, Bouland, Garg and Kothari, FOCS 2018, equation (7) and Definition 7](https://ieee-focs.org/FOCS-2018-Papers/pdfs/59f339.pdf#page=7) give the weight-zero versus weight-one promise OR control for bounded approximate degree. Their bound applies to the entire Boolean cube and permits approximation on promise. Here agreement is exact and the polynomial need only be bounded on realizable signatures. No signature with zero sinks exists. The two independent sampling distributions cancel all source-only terms and manufacture the missing zero **as a polynomial identity**. The upper bound uses the classical [Chebyshev cosine identity](https://dlmf.nist.gov/18.5.E1) and elementary inequalities.

[Filmus, v2, 14 March 2022, Theorem 1.1](https://arxiv.org/pdf/2203.04760v2#page=1) concerns Boolean low-degree functions on a whole slice under a size condition. This motivated a comparison only. No junta conclusion for the union of the two sink pools is assumed. The common bit and the locality conventions are from the [program control](https://github.com/amcnamara/research-complexity/blob/5bf60450c1c773a2e03d280c593bd7930de101fa/programs/ppad/CONTROL.md).

Program searches included “Boolean degree slice” and “promise completion”. Local semantic search on bounded polynomial symmetrization flagged a stale legacy index. Public semantic search on Boolean functions, slice and degree located [the earlier junta result](https://arxiv.org/abs/1801.06338) and the threshold paper. Offline academic coverage used arXiv 316 with changes through 25 December 2026, S2AG CS dated 10 November 2026 and Crossref links from July. Citation checks found 137 local citing records for the Nisan–Szegedy journal identifier, nine for arXiv 2203.04760 and seventeen for arXiv 1807.06256. References and edition links were incomplete, including no local matches under the STOC and FOCS publication identifiers. Primary statements above were checked directly. Priority for this endpoint realization and the range tradeoff is open.

## Reproduction and limits

Run the commands in [the matching check](matching.md#checks), then from the repository root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree
python3 -B "$d/moments.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Moments.lean")
node graph/github_math.cjs "$d/proof.md" "$d/matching.md" "$d/range.md" "$d/checks.md"
```

* [tables.py](tables.py) tested 1,392 printed parameter choices through eleven bits. Clearing successor guards generated a false extra-tail case.
* [moments.py](moments.py) compared 19,284 labelled monomial averages to the exact falling-factorial expressions for $`n=6`$ through degree four. It checked 110,376 colour-count corners with rational arithmetic for caps two through 64 and each positive degree through the stated interval bound.
* [Routing.lean](Routing.lean) checks the guard and prefix step. [Moments.lean](Moments.lean) checks the polynomial degree and formal zero for arbitrary weighted sums of the specified moments, the algebraic consequence of the three analytic bounds, and the complement and range inequalities given the kernel hypotheses. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and warnings as errors. The union of printed axioms is `propext`, `Classical.choice` and `Quot.sound`.

The physical wiring, counting of inclusion probabilities, derivative estimates, Chebyshev construction and signature interpolation ceiling are hand arguments. This gives author evidence for the restricted representation question. Independent review is separate. A next test is whether Booleanity alone raises the order above the sharp interval cost on the same sparse domain. A circuit transfer would also have to handle unrestricted observation of the description.
