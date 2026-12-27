# A late shift separates deterministic travel from a checked guess

**REUSE · candidate.** For $`1^m0\,x\,y\,1^s0`$ with two $`m`$-bit strings and $`0\le s\lt m`$, decide whether $`\bigoplus_i x_i y_{(i+s)\bmod m}`$ is one. Use one pausable one-way input without a supplied length, one blank two-way work tape and one bit at halt. Reject malformed inputs.

Every exact deterministic machine needs **quadratic work-head motion** on a positive fraction of the well-formed words at each sufficiently large $`m`$. In fact, for all but a $`2^{-\Omega(m)}`$ fraction of uniform data pairs, the $`k`$-th cheapest shift costs $`\Omega(mk)`$ for every $`1\le k\le m`$. Count moves after the header through halt. One deterministic algorithm attains $`O(mk)`$ at every rank. With the shift first, or guessed and checked against the final field, linear time suffices.

## Why the order of arrival matters

[Proof of the rank bound](late.md) · `b514bc1393897cb28685d9488fc7f12f7439fcee`

Partition the tape into intervals. Split a new window off an interval each time it consumes another $`h`$ data symbols. At a fixed placement of boundaries, determinism fixes all these data labels across the possible future shifts. Each bit of $`x`$ can share a label with at most $`h`$ bits of $`y`$. Its partners in distinct shifts are distinct. Thus many shifts separate many matched pairs.

A full list of crossing and marking events permits independent substitution in different windows. Exact parity on a product with $`F`$ separated pairs limits its mass to $`2^{-F}`$ under uniform data. Few crossings would give short lists, with too little total coverage. Sum the crossing counts over placements so each actual move counts once, then average over shifts to get a lower bound on a single run. The proof neither assigns cells to stored bits nor imposes a comparison time. It permits postponing all comparisons to the end marker.

[Matching algorithms and controls](controls.md) · `a2844fdabcc8ee62ed866c913e886d79917f116f`

* More generally, if $`k`$ sound returning paths for distinct shifts use only $`B`$ post-data configurations, one costs $`\Omega(mk/B)`$ on typical data, including preparation from blank. The configurations include the entire work tape. Prefixes arriving at exactly the same configuration can be replaced by one least costly history. Determinism forces $`B=1`$. The machine that guesses a shift can reach $`m`$ different preparations with one movable mark. A balanced selection of those preparations witnesses the matching rank tradeoff for certified returns.
* Restricting $`x`$ to one set bit reduces the task to indexing, with linear movement sufficient and sometimes necessary. A free data-dependent table of answers at the selector cut also permits a linear query scan. The charge includes the cost of constructing such a table. The output is one selected bit. There are no supplied answers to verify and no requirement to produce the other correlations.

## Two robustness tests

**Fixed length.** The original selector leaks $`s`$ if total length and $`m`$ are both given. Replace it by $`1^s0^{m-s}`$ so every word at this $`m`$ has length $`4m+1`$. The proof uses only the common prefix, a fixed public suffix per shift and the $`5m`$ length bound. It applies unchanged, even with an arbitrary common initial configuration depending on $`m`$. In the upper bound, after verifying the first $`t`$ ones against the marker at $`m-1-t`$ and walking left for each excess one, the head is at $`m-1-s`$. Demand one zero per remaining slot down to and including slot zero and then require end of input. This adds one linear walk. The paid guesses and all ranks retain their bounds.

**Fresh random bits.** The [signed-mass argument](coins.md) gives a separate distributional claim. Take a predetermined set of $`k`$ shifts and draw a uniform member independently of uniform data. At success probability at least $`2/3`$, a machine with fresh independent coins incurs $`\Omega(mk)`$ work-head moves with probability at least $`1/6`$. The proof fixes separate coin streams per visit to preserve the law under changes of visit duration. Fixing one chronological stream across inputs can destroy the product property. This result has different quantifiers from the simultaneous rank bound.

## Evidence and limits

From this ticket directory run the Python checks with assertions enabled. The Lean checks use the repository toolchain in `lean/`.

```sh
python3 -B count.py
python3 -B scan.py
python3 -B padded.py
python3 -B coins.py
ticket="$PWD"
(cd "$(git rev-parse --show-toplevel)/lean" &&
 "$HOME/.elan/bin/lean" -t 0 -DwarningAsError=true "$ticket/Late.lean" &&
 "$HOME/.elan/bin/lean" -t 0 -DwarningAsError=true "$ticket/Parity.lean")
```

| Evidence | Scope |
|---|---|
| [Late.lean](Late.lean) | `LateShift.intact_sum` counts distinct cyclic partners under a common choice among $`B`$ histories. `charge_once`, `aggregate` and `one_run` prove the offset accounting and one-run implication given the crossing price. Axioms reported are `propext` and `Quot.sound`. |
| [Parity.lean](Parity.lean) | `ShiftParity.rectangle` proves the two-part projection bound even with arbitrary extra row and column terms. A separate induction shows that deleting one coordinate must preserve distinctness on at least one side. Axioms reported are `propext`, `Classical.choice` and `Quot.sound`. |
| [Counting](count.py) and [walks](scan.py) | Small partitions, products, offsets and menu profiles, all binary words through length eleven, both selector placements through $`m=4`$, and balanced menu ranks through $`m=120`$. |
| [Padding](padded.py) and [coins](coins.py) | Every data pair and every selector field of length at most $`m+1`$ through $`m=4`$, unequal-duration visits, coloring averages and small signed rectangles. |

The concrete visit extraction and pasting, projection assembly, count of records, exceptional set, algorithm analyses and randomized extension are hand arguments. No independent review of this ticket is claimed.

## Related work and next decision

* [Krause, Savický and Wegener, ECCC TR99-011, Corollary 1](https://eccc.weizmann.ac.il/report/1999/011/download/#page=8) already define shifted inner product with a binary selector. They use a shift splitting many pairs in a fixed variable ordering for an ordered decision diagram bound. Here the labels can depend on the actual data and tape history. The shift becomes visible only after both data blocks.
* [Maass, Theorems 2.1, 3.3 and 4.1](https://igi-web.tugraz.at/PDF/25.pdf#page=14) already contrasts late challenges with guessed preparations for polydromes and gives a quadratic deterministic separation from linear nondeterministic time. [Galil, Kannan and Szemerédi, `2](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=11) use graphs of block queries for simulation. The [CslibFrontier inner-product result](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Machines/Turing/SingleTape/InnerProduct.html) concerns ordinary inner product with input and workspace on the same tape. In our model ordinary inner product has a linear sweep.
* The [earlier global record](../tape-reuse/motion.md) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b` credits the local splicing and crossing precedents. The [review of the fixed-order case](../tape-check-order/review.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` covers a fixed order and exact deterministic membership. Its proof uses a separate count for overloaded intervals. The [terminal-summary comparison](../tape-online/decision.md) at `bb252dd55903b1a742c3e14f00ff870e35e1b0dc` handles fixed finite-dimensional summaries of a different convolution stream.
* Searches included the program index and semantic history for cyclic convolution and shifted inner product, and the offline title and citation graph for [ICALP 1999](https://doi.org/10.1007/3-540-48523-6_46) and [STOC 1984](https://doi.org/10.1145/800057.808706). Coverage includes S2AG CS v2 dated 2026-11-10, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Some local vectors were stale and the Maass journal DOI was unresolved there. I checked the ECCC and Maass journal texts directly. Citation coverage of older work is partial, and equivalence across editions and priority for these exact bounds remain open.

**Decision for reuse.** The priced step is sharing one preparation across a growing family of individually easy tests. Independent review should try to break prefix substitution at the final data advance and the common-offset count. A transfer to [the program target](../../../../../../STATE.md) would still need many incompatible continuations of the same data with a comparable bound on the mass of full mixed answer classes. The uniform-data parity calculation provides no such family for circuit minimization. Guessing a circuit can change the preparation, and a pasted table outside a proposed source can still have a small circuit. No MCSP time or class implication follows.
