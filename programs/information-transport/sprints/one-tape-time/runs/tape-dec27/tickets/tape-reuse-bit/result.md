# One late bit versus one checked guess

**REUSE · candidate.** The proposed separation holds for **every sufficiently large even length parameter**. Let $`d=\lceil\log_2 m\rceil`$ and $`L=\lceil\log_2(2d)\rceil`$. On $`1^m0\,x\,y\,b`$ with two independent uniform $`m`$-bit words and one last bit, the answer is

```math
\bigoplus_{i=0}^{m-1}x_i y_{\pi_b(i)},\qquad
\pi_0(i)=i,\qquad \pi_1(i)=2(i\bmod(m/2))+\lfloor2i/m\rfloor .
```

For any fixed exact deterministic decider in the specified model,

```math
\Pr_{x,y}\left[\max_{b\in\{0,1\}}M_b\ge a_M m^2/(dL)\right]
\ge 1-2^{-\Omega(m/d)}
```

for some $`a_M\gt0`$. Here $`M_b`$ counts actual work-head moves **after the header through halt**. This improves the requested scale on powers of two. A fraction at least $`1/4-o(1)`$ of data pairs have both answers equal to one and one such costly accepting run.

Use fixed finite control and alphabet, a pausable one-way input with permanent endmarker, one initially blank two-way work tape, unit local moves and one final bit. No reset, position query, length input or external clock. The decider rejects malformed inputs. Arbitrary common tape contents after the header are allowed. Both selector completions have exactly the same length.

## A comparison on the same data

| Model | Cost and qualification |
|---|---|
| Late selector, deterministic, exact | [Lower bound](bit.md) of $`\Omega_M(m^2/(dL))`$ moves for the more expensive choice on typical data. [Uniform upper bound](layout.md) of $`O(m^2/d)`$ total time on both choices |
| Fixed schedule of input advances and work moves at given $`m,b`$ | [Matching order](progress.md) $`\Theta(m^2/d)`$ in the worst case. The upper algorithm follows such a schedule on well-formed words |
| Bit before $`x`$, deterministic | [Linear total time](controls.md) from blank on all inputs |
| Bit last, one binary guess followed by a check | [Linear total time](controls.md) from blank on every branch. Wrong guesses abort. Every well-formed word has a correctly returning branch |
| Fresh independent coins, bit last | [Success probability](error.md) $`3/4`$ on every well-formed input in linear time. Any fixed improvement on average over uniform data and selector incurs the near-quadratic motion scale with positive probability |

The [control implementations](controls.md) count all header processing and all repositioning. A fixed choice of matching causes no late uncertainty. A single late binary choice therefore suffices to separate the two individually linear layouts. The claim concerns this family, with no general classification of all pairs of matchings.

## What forces the movement

1. The two matchings alone form cycles. Add the consecutive first-word pairs differing in their low bit. Their separated endpoints cost actual tile crossings, including when the input pauses. The supervisor's rotation and replacement test becomes a walk $`i\mapsto(2i+z)\bmod m`$. It reaches every target with probability at least $`1/(2m)`$ after $`d`$ fair steps. Unless one tile owns a majority of the first word, this forces $`\Omega(m/d)`$ separated matching pairs or charged adjacent changes.
2. One record specifies all crossings through the answer, with consumed counts and the newly visible symbol. In the majority case alone, save one entire tile when the first word ends. Changing its donor there separates all its first-word bits from their partners. The extra linear price is paid only against a linear number of splits. In either case the signed inner-product rectangle bound makes a record with enough splits rare.
3. Both completions have the same advance owners until the selector is exposed. At each spatial offset at least one run must cross often on typical data. Sum across offsets and take the larger actual cost. Even two sound paths arriving at the same complete pre-selector configuration must pay, since they can share the cheaper history. One paid binary guess avoids the shared configuration.
4. The upper bound groups contiguous chunks by the position of a minimum substring in the binary expansion of a rational address. Almost all partners fall in neighboring groups. Charging whole traversals for locating the chunks and shorter sweeps for the matched bits rules out a quadratic lower bound on this example.

## Evidence and scope

Run `python3 -B replay.py` from this directory. [Route.lean](Route.lean) proves `LastBit.congestion`, the [routing inequality (2)](bit.md#routing-the-two-matchings) for arbitrary natural-number labels. It takes $`m=2h`$, $`h\gt0`$, $`2h\le 2^d\le4h`$ and at least $`h`$ other-label indices from each starting index. It proves the finite route count, including multiplicities, with Lean 4.19.0 and only `propext` and `Quot.sound`. It does not assume the labels are independent of the input.

[Control and routing checks](check.py) cover 3,616,964 routes, 73,787 labelings, all inputs through length 14 and 139,808 further format cases. [Layout checks](layout.py) cover 131,068 sliding windows, 768 layouts and 69,904 data pairs. The [replay](replay.py) checks the three-out-of-four branch count on 8,736 words and signed bounds on 6,654 row masks. The machine replay, record count, probability arguments, asymptotic conclusions and upper implementation remain hand proofs. No independent verdict on this ticket is claimed.

## Antecedents and decision

* [REUSE late](../tape-reuse-late/result.md) at `66feaea06711f989cff0f27d391d348948f075df` gives $`\Omega(mk)`$ for the $`k`$-th cheapest cyclic shift and supplies the visit coupling for coins. At rank two that estimate is linear. [CHECK late](../tape-check-late/review.md) at `be3bb3a718b4709e7db9a7cec700efe2c2440351` confirms that deterministic rank statement only. Its [direct argument](../tape-check-late/proof.md) compresses a first word that overloads tiles using the injective first-word cut. The selective snapshot here instead works on sound returning paths and with signed mass under error. The [earlier fixed permutation](../tape-reuse-order/order.md) at `7537ff71260e96a50c3e106df94b4b73373e31ee` uses internal changes and split copies of a different language.
* [Maass, Theorems 2.1, 3.3 and 4.1](https://igi-web.tugraz.at/PDF/25.pdf#page=18) already separates deterministic from nondeterministic time on this tape model via polydromes. His complement witness guesses a defect. [Krause, Savický and Wegener, ECCC TR99-011, Lemma 5 and Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8) use inner-product signs and a binary selection of cyclic shifts for fixed variable orders in ordered decision diagrams. Here a single selector bit is checked, and data-dependent tape visits determine the partition.
* The [shuffle-exchange route](https://pages.cs.wisc.edu/~tvrdik/5/html/Section5.html) and [generalized de Bruijn transition, p. 3](https://arxiv.org/pdf/1504.01078#page=3) are established graph ingredients. The [layout comparison](layout.md#comparison-and-checks) credits Kleitman, Leighton, Lepley and Miller on the use of zero runs. No novelty is claimed for these ingredients.
* Shared semantic matches and offline title searches included shuffle-exchange layouts, generalized de Bruijn digraphs, one-bit nondeterminism and tape inner product. Citation checks included the 1983 layout DOI, the 1988 Networks digraph DOI, Maass's STOC 1984 paper and the ICALP 1999 OBDD paper. Coverage was S2AG CS v2 of 10 November 2026, arXiv release 316 with metadata through 25 December, and Crossref-to-arXiv of July 2026. Local vectors were stale and several reference lists empty. I consulted primary texts, including the Maass journal article and the ECCC report. Full edition equivalence and priority for this precise separation remain open.

**Decision.** Test the common-offset and selective snapshot arguments independently. The remaining factor of order $`\log\log m`$ concerns the variability of cursor positions at crossings. [The list test](progress.md) quantifies how much of this variability a faster machine would need. To transfer the mechanism to circuit tables one still needs incompatible continuations sharing the same data history and an adequate bound on mixed answer classes for the actual predicate. A free table lookup bypasses the movement price. No threshold or complexity-class conclusion follows from this control.
