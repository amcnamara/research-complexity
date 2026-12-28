# Which count would one evaluation recover?

PRIOR · [Realization](../../../../../../OBLIGATIONS.md) · [Finite accuracy](accuracy.md) · [Deterministic borders](reuse.md) · [Search and limits](sources.md)

**Finding.** I found no deterministic polynomial unary estimate at the requested precision for the literal digit factor in the sources inspected, including on a sufficient padded family. There is a positive reuse result for a **changed** auxiliary test. The regular borders used by Richard and the path-counting idea in Jeandel–Vanier suffice, with fixed local recoding and the inherited graph compiler, for one decoration per tagged history without changing the graph size. The factorial readout and a one-evaluation count both have substantial earlier precedents.

This is a source comparison of [the digits result](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md) and [the replacement](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md). It assigns no independent verdict to the two candidates. Let $w$ denote side, $c$ the unchanged cell constant, $`n=2cw^2`$ and $`H_{w-1}`$ the number of indexed histories accepting at exactly $`w-1`$ transitions. On simple labelled subcubic graphs, count one graph whenever exactly half of **its own** singleton markings pass. Under the [mass factorization](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) the old count is $`C_n=n!A_w H_{w-1}`$. Under the replacement premises the new count is $`C'_n=n!H_{w-1}`$.

## An exact match to the open Wang statistic

The open-square variable $`W_\Gamma(w)`$ of [Canfora and Cedeño, v2, equations (1)–(3)](https://arxiv.org/pdf/2507.13268v2#page=4) ([journal](https://doi.org/10.1016/j.physa.2025.131187)) can express **exactly** $`A_w`$. There is one oriented Wang tile for each digit $`u\in\{1,\ldots,6\}`$, pair $`(p,q)\in\{(2,1),(1,3)\}`$ and pair of carries $`a,b\in\{-1,0,1,2\}`$. Its edge colours are

```math
\begin{aligned}
\mathrm{north}&=u,&\mathrm{west}&=(p,q,a),&\mathrm{east}&=(p,q,b),\\[0pt]
\mathrm{south}&=
\begin{cases}
(pu+a-b)/q &\text{if an integer from 1 through 6},\\[0pt]
\bot &\text{otherwise}.
\end{cases}
\end{aligned}
```

The dead colour $`\bot`$ occurs on no north edge. The other three edges identify the record. This is a fixed injection with no extra choice of bottom digit or hidden labels. Horizontal matching enforces exactly one multiplier per row and the shared internal carries. Vertical matching enforces precisely $`pu-qv=b-a`$ with lower digit $v$. The left and right ends have no contact across the cut. There is no north or south exterior condition, so all terminal pairs and carry strings survive, even with dead south colours. Thus rectangular restriction is literal and the multiplicity is one in both directions.

The first missing implication is computational. The [numerical protocol, p. 14](https://arxiv.org/pdf/2507.13268v2#page=14) starts with sample values of that count and fits a relationship between successive logarithms. The [follow-up, v1, §VI.A](https://arxiv.org/pdf/2601.18968v1#page=11) grows example tilings from a seed set. Neither provides a certified error for all later counts of this alphabet. Neither prices the required accuracy in the number of bits. For this compiler even producing a legal square is already easy by the [floor construction](accuracy.md#why-stronger-published-hypotheses-matter).

## How much the plane language can miss

Write $`N(w)`$ for the number of such tile squares occurring in some tiling of the plane. Fix the digits and every nonterminal field. In the terminal row all $`2\cdot4^{w+1}`$ horizontal completions count equally for $`A_w`$. To occur in the plane every site in that row must have a live south edge.

* For $`(2,1)`$, fix a digit $u$. The candidate lower digits $`2u+a-b`$ range over seven consecutive integers. At least one of the 16 ordered carry pairs fails. Test alternate columns, starting from the first. These tests use disjoint pairs of the independent terminal carries.
* For $`(1,3)`$, a fixed digit and current carry prescribe one residue class modulo three for the next carry. At most two of its four values work at each step, regardless of the prefix.

Average the bounds over the two terminal multipliers and then over the fixed data. This gives

```math
\frac{N(w)}{A_w}
 \le \frac{(15/16)^{\lceil w/2\rceil}+2^{-w}}{2}.
\qquad (1)
```

Hence a count of globally occurring patterns of even **the very same** alphabet can lose a term at least linear in $w$ in the logarithm. [Callard and Vanier, §2.2 and Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.122/LIPIcs.ICALP.2021.122.pdf#page=3) use globally occurring rectangles and a limsup of the residual logarithm divided by $`2w`$ for squares. Their characterization of possible surface entropies does not evaluate the local free count. There is a further [constant relative gap](accuracy.md#a-strict-loss-on-the-actual-boundary) for the bulk estimate even after restoring the full terminal factor.

[wang.py](wang.py) checks all $`192^2`$ ordered tile pairs against the two local tests. It sums open rows by edge matching. On sides one through three it obtained $`192,73728,113906688`$ free squares, respectively. Only $`67,12906,10120125`$ passed the necessary live-south test. Those last numbers count no requirement of infinite extendibility beyond that test.

## Related approximation guarantees

| Printed result | First obstacle for the literal square |
|---|---|
| [Kari, 1996, Fig. 1](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=2) and [Siefken, v2, §§2–3, Propositions 3 and 7, Corollary 32](https://arxiv.org/pdf/1410.1572v2#page=4) | Kari's 14 tiles use $2$ and $`2/3`$. In Siefken's orientation the 13-tile system has the familiar multipliers $2$ and $`1/3`$, different carry alphabets and a projection onto $`\{0,1,2\}`$. Averaged row transport, rotation and the irrationality bound can inform schedule estimates. They give no multiplicity of all open strings. The minimal subsystem restricts rows further. |
| [Durand, Gamard and Grandjean, v2, §3 and Theorem 5](https://arxiv.org/pdf/1312.4126v2#page=8) and [Labbé, v3, §1](https://arxiv.org/pdf/2403.03197v3#page=2) | Positive entropy refers to the Kari–Culik system and globally occurring patterns. A comparison with other arithmetic tile families gives no equality of finite arrays. Even equal limiting entropy would leave (1) and the correction in [equation (4)](accuracy.md#a-strict-loss-on-the-actual-boundary). |
| [Adams, Briceño, Marcus and Pavlov, v1, Definition 6.1 and Theorem 9.1](https://arxiv.org/pdf/1508.06590v1#page=33) | A prescribed periodic point and the square block D-condition are required. The latter fails by pinning one multiplier in the box and the opposite one on the same row arbitrarily far away. A doubly periodic plane is impossible since positive row means on a horizontal period must double or divide by three, and no nonempty such word multiplies to one. The estimate is for limiting pressure, polynomial in inverse additive error. |
| [Yin and Zhang, v1, Theorem 3](https://arxiv.org/pdf/2611.41741v1#page=4) | With uniform independent tiles and zero-one matches its partition function would be $`A_w/192^{w^2}`$. On one horizontal edge a fixed tile matches only $`1/8`$ of neighbours. Already $`7/8`$ exceeds the allowed total expected deficit $`1/100`$. Its operation bound also charges inverse relative error. |
| [Goldsmith, Ogihara and Rothe, v1, Theorems 3.4–3.5 and 4.2](https://arxiv.org/pdf/cs/9809002v1#page=9) | Distinguish counting paths, census functions and enumeration. Theorem 4.2 assumes polynomial-size lists containing the exact answer for every unary counting function with common fixed cost exponents. A prefix of one auxiliary count gives no such guarantee. |

For $`w=2j+4+(j+2)^d`$ the [precision calculation](accuracy.md#units-certification-and-the-padded-subsequence) gives both the one-sided and two-sided tests, including the stronger history cap for this timer. A fixed additive error **in the raw count** would even suffice for exact decoding by its known divisor at large widths. A fixed tolerance on a log density or on ambient mass can fail. On the padded family a fixed positive power of $w$ in certified precision bits suffices for extraction. No such polynomial unary procedure was found. This remains a sufficiency test, without a general lower bound.

## Which parts of one-evaluation counting predate this compiler?

**An order contributes a factorial.** [Beame, Van den Broeck, Gribkoff and Suciu, PODS 2015, Theorem 3.1, Lemmas 3.8–3.9](https://homes.cs.washington.edu/~beame/papers/symm-count-pods.pdf#page=7) already give a fixed three-variable sentence complete for $`\#\mathrm P_1`$. Their proof of Lemma 3.8 maps a fixed machine index $i$ and positive unary length $m$ to one size

```math
s=2^i 3^{4i\lceil\log_3 m\rceil}(6m+1).
```

For fixed positive $i$ this is polynomial in $m$ and the construction claims the source count at that size. Lemma 3.9 gives the labelled model count divided by $`s!`$. Thus a single evaluation with factorial postprocessing already appears in that proof. Handle length zero separately or shift the input. [Appendix B](https://homes.cs.washington.edu/~beame/papers/symm-count-pods.pdf#page=13) uses a relational vocabulary and $`s!`$ choices of a linear order. Its example disjoins distinct updates. Identical disjuncts alone would not record multiple indices of identical effect. This earlier result does not supply the port compiler, tags, degree bound or simultaneous singleton test.

**Periodic points contribute translations.** [Jeandel and Vanier, Theorem 5.1](https://arxiv.org/pdf/1303.2462v1#page=18) already use unique background data to count paths after normalizing shifts. Applying the statement to a fixed complete unary counting function such as that of Lemma 3.8 above also yields a single-evaluation precedent for the normalized periodic count. The ambient dimension is then fixed for that function. The new work needed for graph order and the cost of using the earlier deterministic tilings are detailed in [the transfer](reuse.md). [Gottesman and Irani, v2, Definition 2.1 and Theorem 2.2](https://arxiv.org/pdf/0905.2419v2#page=5) ask for existence on a binary side with all four corners prescribed. That statement supplies neither this path normalization nor the open count.

**A boundary frame contributes a known power.** [Chen and Xie, preprint v2, 2 November 2026, §2 and Theorems 3.1 and 4.1](https://arxiv.org/pdf/2610.42063v2#page=3) give an especially close square precedent. Their source convention treats labelled arrows as distinct. In the proof of Theorem 4.1, case H stores the arrow token, A passes its effect and B admits its datum once, even if several arrows locally witness it. The path correspondence there has prescribed sentinel, initial and accepting boundaries. Unique sink continuations prevent accidental multiplicity from time padding.

[Theorems 5.2 and 8.1](https://arxiv.org/pdf/2610.42063v2#page=21) give a **different** fixed, unweighted open Wang count at side $`s=E_{\mathrm{side}}(x)`$. Above the stated threshold,

```math
a_{\mathrm{prod}}(s)=Q^{4s-4}(1+C_U(x))+J(s),
\qquad 0\le J(s)\lt Q^{4s-4}.
```

They recover the count by integer quotient and subtraction, with a finite exceptional table. This is one exact evaluation despite multiple backgrounds, an extra branch and undesired fillings. The polyomino conversion in their main theorem is unnecessary here.

**Unary consequence of the displayed maps.** The following is a deduction from those preprint claims. One cannot infer a polynomial unary size merely from a polynomial bound on binary output length for an arbitrary reduction.

1. For any unary polynomial-time path counter, a fixed machine on $`v=\mathrm{bin}(m+1)`$ writes the unary input deterministically and simulates the counter. It has a bound $`2^{O(|v|)}`$ on all branches. In the proof of Theorem 3.1, a fixed-depth binary choice tree with invalid leaves rejected and polynomial tape simulation preserve this form. A linear exponent thus suffices for their padding. The padded input $x$ to $`C_U`$ has $`|x|=O(|v|+1)`$ and the same accepting count.
2. Their binary side word has length $`74|x|+75`$. Consequently $`s=\mathrm{poly}(m+2)`$ in the sense of an upper bound, including the cost of writing $`1^s`$. Increasing the fixed padding constant can avoid the finite exceptional sizes. A fixed tile set gives $`O(s^2)`$ output bits. The known divisor has $`O(s)`$ bits, so quotient and subtraction take polynomial unary time.
3. This already gives the analogous single-evaluation unary completeness for their **own** open Wang count under their claims. Membership follows by guessing one canonical tile per site and testing all contacts. Nothing in this deduction identifies their alphabet with the literal 192 records, imposes this clock's exact time or equates a square count with the prescribed graph coefficient.

**Graph specialization.** For [CLOCK's single paid evaluation](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md#one-paid-evaluation), the fixed [timer](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and [multiplicity conventions](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) must retain one guess per tally, deterministic parsing, one spelling per selected instruction index, unique continuation to the forced halt and one stop. The blank machine must retain tags even for identical-effect instructions. The code $`\mathrm{bin}(j)=1f(e)f(v)1^{K|v|}`$, with $`f(u)=1^{|u|}0u`$ and fixed table $e$ and allowance constant $K$, gives $`j,w,n`$ polynomial in $`m+2`$. The strictly increasing timer isolates the tally at time $`w-1`$. On those hypotheses $`C'_n/n!`$ is the source count, including zero. The one fixed coefficient is itself in $`\#\mathrm P_1`$ by guessing the adjacency bits once and checking all marks deterministically. The degree bound gives $`O(n\log(n+2))`$ bits for the count and factorial. Include reading the report, integer multiplication and exact division.

This uses the [recoded source background](reuse.md) or the [six-direction replacement](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md). The old coefficient still contains $`A_w`$. [The two-size calibration](https://github.com/amcnamara/research-complexity/blob/4a70f20aa09be422c22b8b3af738978037c16c1a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-moments/coefficient.md) requires a reference branch and two evaluations. No cited normalization evaluates either graph coefficient in deterministic polynomial unary time. None proves a lower bound on an arbitrary size decider, and support alone does not determine this multiplicity.

**Reopen** on a certified estimate for the actual free statistic with cost polynomial in side and requested precision bits on all necessary codes, or on a count-preserving translation into a tractable family that pays for the boundary discrepancy. A new precision or representation theorem would need to specify the family of widths, all four free sides, output length and common clock.
