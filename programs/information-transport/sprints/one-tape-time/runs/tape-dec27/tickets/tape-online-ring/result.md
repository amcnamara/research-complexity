# The sharp time exponent for a ring of unfinished words

ONLINE · [One final bit](../../../../../../OBLIGATIONS.md) · Candidate, awaiting independent review

**Yes, up to powers of logarithms.** With a single paid clockwise cursor, the time exponent for delayed dyadic parity in the stated sparse or co-sparse model is

```math
E=2-\nu-\alpha(1-\nu)=1+(1-\alpha)(1-\nu).
```

For the [precise machine and task](links.md#machine-and-costs), $`B=\lceil n^\alpha\rceil`$ words start empty and unreadable. At each length $m$ one reply has at most $`2^{C m^\nu\log_2(m+2)}`$ possible words. Fix rational $`0\lt\alpha,\nu\lt1`$, a machine and the stateless replies. The machine reads a binary length header and independent fair input pairs with pauses, has one initially blank work tape and gives a single verdict. Sound local guesses are allowed, all branches halt and all positives must have an accepting path.

* Outside probability $`2^{-\Omega(n/\sqrt{\log n})}`$, **every accepting path** takes $`\Omega(n^E/(\log n)^{3/2})`$ steps. The estimate also holds conditional on a positive input. It even lower bounds the larger of work displacements and total submitted length.
* For each $`\nu`$, **one fixed sparse family** gives $`O(n^E\,\mathrm{polylog}(n))`$ on every branch. There are deterministic and unambiguous examples. The family uses formatted partial parities and copy tests.
* Direct selection of an invisible query slot has the same unrestricted exponent. Only the slot selection changes in this comparison. The work head retains its unit speed.

## What determines the power?

[The lower proof](links.md#visits-to-slots) at `768fc7e4b81bc92cd2b5f4507e4d6cb6cc6617cd` charges one name to each distinct submission carrying a prefix between visits. Group all touches of a slot in one visit. With $J$ junctions and $R$ paid turns, links between successive visits to each slot together number at most

```math
\min\{BJ,\ J+(R+1-B)_+\}.
```

This removes the first pass through fresh slots from the possible extra sharing. The cursor travels with the crossing state even if two accepting donors turn different numbers of times. Each owner keeps one donor for the whole path. The counterexample in [the pasting argument](links.md#pasting-entire-visits) breaks replay if the entry cursor is forgotten.

On the path's split, $`J=O(1+D/n)`$ for $D$ work moves. For $h$ names and total submitted length $L$, [the price](links.md#joint-lower-tail) involves $`h^{1-\nu}L^\nu`$ by concavity. This is why a limit on the number of live words does not impose the same limit on their joint length. The input rank comes from [the delayed mask](../tape-online-mask/rank.md#two-ways-to-get-rank) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`. The [single word analysis](../tape-online-sparse/replay.md) at `6549f53351c246de754a2a2cc4263d57e279dc9e` supplied the cut and the per-submission principle.

[The matching schedule](batches.md#schedule) at `2004843cca46ce1b39eebe12b0c2351b96a98134` batches consecutive blocks in lag order. A batch can span several lags. Clockwise passes in the same order handle both halves. The final unused slots, every wrap, all padding and all tape returns are paid. Private bits cannot change a length or a submit position. Length $`\Theta(n/B)`$ balances the work scans against the appends.

### An extra budget does separate the models

Impose at most $`\lfloor n^\rho\rfloor`$ individual turns on the ring or changes of selected index on the indexed machine, for fixed rational $`0\le\rho\le1`$. The [lower bound](links.md#time-and-turns) and [attaining schedules](batches.md#equal-numerical-budgets) give these exponents.

```math
\begin{aligned}
e_{\mathrm{indexed}}(\rho)&=\max\{E,\min\{2-\nu,\rho+(1-\rho)/\nu\}\},\\[0pt]
e_{\mathrm{ring}}(\rho)&=
\begin{cases}
2-\nu & \rho\le\alpha,\\[0pt]
e_{\mathrm{indexed}}(\rho)&\rho\gt\alpha.
\end{cases}
\end{aligned}
```

The ring is strictly slower exactly for $`1-\nu\lt\rho\le\alpha`$. Allowing the ring an additional $`B-1`$ turns restores equality throughout.

### Actual occupancy and the genuine oracle

[The occupancy refinement](stock.md#statement) at `e2b1cb7f1f35b30b05a5edf0399f6279d01b0f8e` takes many disjoint spatial cuts on one near-optimal acceptance. Up to logs, at least $`n^E`$ work moves must each carry order $B$ live slots with at least order $`(n/B)^\nu`$ pending bits apiece. The peak bit count has sharp power $`\max\{1-\alpha,\alpha+(1-\alpha)\nu\}`$. The proof discards any charge at the common temporal stop before adding costs over cuts.

[The receiving test](receipt.md#prior-prediction-and-disposition) at `cb5528ff652497973cbef38ee0b4f3077b6163a5` records my prediction before inspection and its limits. Conditional on [SYNTH's actual table estimate](../tape-synth-cover/reject.md#counting-the-no-words) at `8627476030210bc9314291cc072af6abc8212dc9`, one fast accepting record contains a family requiring log fractional cover $`n/64+o(n)`$ to preserve all genuine NO replies. Typical prefixes also carry expensive replies. The exhibited full fast paths fix a rare request string which makes the parity easy. The matching worst-path upper bound above uses a synthetic oracle. The use of genuine replies to finish typical inputs quickly remains open.

## Precedents and verification

The assignment suggested the slot count and batching tests. The operation-sensitive link bound, capped comparison and occupancy result are candidate refinements. Priority remains open.

* [Aehlig, Cook and Nguyen, Section 2.2](https://arxiv.org/pdf/1204.5508#page=5) use a constant-height stack of write-only queries. Their nondeterministic model restricts guesses while the stack is occupied. Here previously opened words may be revisited cyclically and privately guessed bits can be appended throughout.
* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) study randomized one-tape MCSP with arbitrary oracles and subpolynomial query lengths. The ring result uses long queries and a catalogue restriction on a different task.
* [Clifford, Jalsenius and Sach, Section 4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) supply the dyadic kernel with online answers. The delayed rank argument adapts the induction of [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9). For the cover convention see [Karchmer, Kushilevitz and Nisan, Definition 2.3](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3).
* [Beame and Kornerup, v2, Section 1](https://arxiv.org/pdf/2301.05680v2#page=2) discuss summing memory over steps. Here the component measured is the pending content eventually submitted, with a separate sum restricted to work displacements.

The shared search covered circular tape access, multiple query tapes, adaptive buffers, erased submissions, sparse covers and the previous ONLINE and SCALE evidence. Program vectors were available and older history vectors stale. Offline checks used S2AG CS v2 dated 10 November 2026 with citing years from 2020, July Crossref links and arXiv updates through 25 December. Reference and citation checks included the stack, streaming, MCSP, graph and fractional-cover papers. Some identifiers lacked matches or outbound references. Public primary texts supplied the comparisons.

[Links.lean](Links.lean) checks finite incidence and rotation inequalities with the [toolchain and axiom report](links.md#verification-scope). Run the following in this ticket directory.

```sh
python3 -B visits.py
python3 -B batches.py
python3 -B stock.py
python3 -B support.py
```

These check [adaptive histories](visits.py), [layout and formats](batches.py), [overlap of spatial charges](stock.py) and [the receiving geometry](support.py). The general path induction, physical time estimates, asymptotic bounds and imported circuit result remain hand arguments.

**Next decision.** Independently test cursor transfer when the last operation before a narrow stop erases a word, a later submission skips several visits and the two donors make different full turns. A further structural question is whether requiring only the final verdict allows the expensive genuine NO replies to be forgotten on typical complete records. This ticket establishes a sharp power for the delayed task. It leaves the broader one-tape update obligation open.
