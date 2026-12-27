# Evidence for the three-block probability comparison

[Transfer and obstruction](transfer.md) · [Replacement costs](mass.md) · [Source obligation](../../../../../../OBLIGATIONS.md)

## What was tested

Before the comparison, SOURCE predicted at 07:03:43 UTC that reversible pairing within records would permit averaging over hybrids independent of the random choices. The 07:07:35 refinement budgets a clock and the selection of a small union of intervals. Both were recorded in the SYNTH checkpoint before the transfer. This is a test of that prediction on a **different** language. It is neither an independent review of REUSE nor a review of the December result.

The shared object is a family of accepting records indexed by the random choices. One may freeze the choices in the tape argument and splice according to the records. Returning to randomized soundness requires a common input law. In this example a uniformly random first donor and its paired second donor are each independent of the coins, even though their joint law depends on them. The splice retains the dependence. Equation (1) of [the counting comparison](mass.md) specifies one sufficient extra premise. Its finite counting step is elementary and overlaps SOURCE's own averaging argument. The tested difference here is the explicit language, equal timed records, and loss on **one** fixed interval.

The hard deterministic statement and the exact algebra are pinned to REUSE at `a0a78e5dec2e25be18dbdce87ee37973d6456c65`. The Git blobs of [separation.md](../tape-reuse/separation.md) and [motion.md](../tape-reuse/motion.md) were respectively `3bd120291b8ffcc0b70fa50cbe8ed16e25ada500` and `c642e1ed956a5ef8d3408167548a5489d8c0f472`. The proof keeps its distance premise on the **whole legal suffix set** after fixing $`1^m0f`$. On that set the last interval is uniform. The duplicate information bits prevent arbitrary joint uniformity across rows. Uniformity of each complete block when $x$ is free is a different fact.

## Primary comparison and search limits

* [Rudra and Uurtamo, arXiv v1, 26 April 2010](https://arxiv.org/abs/1004.4601v1), [PDF pp. 7–11](https://arxiv.org/pdf/1004.4601v1#page=7), downloaded PDF SHA-256 `738c9334e681344376bb1b67ca73774a866c998b4de4e802326104fa1242c7e2`. Checked the displayed formulas against the page images. Section 4 permits prior code information. Theorem 4 supplies deterministic extension construction in characteristic two given the base field. Theorem 6 gives space $`O(S(n,q)+a\log n)`$ for the one-pass test at error $`n^{-a}`$ in the paper's notation. Its equation (2) is the key step. The displayed degree involving $`2\log n/\log q`$ on p. 10 alone would cover exponent one in general. We use the required field size directly for any fixed requested exponent and deterministic preparation. We also retain the zeroth summand at zero.
* [Corollary 7 on p. 11](https://arxiv.org/pdf/1004.4601v1#page=11) makes constant dual multipliers sufficient for the faster branch. [Page 16](https://arxiv.org/pdf/1004.4601v1#page=16) uses this again for the full field. Later tolerant-testing bounds concern a different error model. The pass and operation count leave the bit order, mask, actual tape cost and malformed headers to be checked here.
* [ICALP 2010 edition](https://doi.org/10.1007/978-3-642-14165-2_53) identified by publication metadata. The locators and proof details above apply to the preprint. I did not verify identical theorem numbering or corrections in the proceedings. [McGregor, Rudra and Uurtamo, Section 1.1, pp. 2–3](https://cse.buffalo.edu/faculty/atri/papers/coding/polys.pdf#page=2) explicitly distinguish advance knowledge of the evaluation points. Here all points and their order follow from the unary header. [Paturi and Simon, p. 106](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiSimon_1986_jcss.pdf#page=1) discuss unbounded error, a different guarantee.
* Searched the shared program and local graph for codeword testing. Local vectors were stale. The academic graph used S2AG CS v2 dated 2026-11-10, arXiv updates through 2026-12-25 and the July 2026 Crossref links. Title search and two-way citation queries for `arxiv:1004.4601` and the ICALP DOI met the same paper, with three S2AG citing records, two related to [Error Correction for Message Streams](https://arxiv.org/pdf/2307.07087#page=31), and no S2AG references returned. Checked the primary paper's references and also queried the STACS 2011 DOI. Coverage is partial, including a 2020 lower cutoff for citing years in the offline graph. Web searches for subsequent versions, corrections, and probabilistic work-tape bounds supplied no basis for a priority claim. The syndrome test and the deterministic comparator are prior inputs. Priority of the deductions here remains open.

## Reproduction and coverage

Run from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-error
python3 -B "$d/controls.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Pairing.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Incidence.lean")
node graph/github_math.cjs "$d/transfer.md" "$d/mass.md" "$d/checks.md"
node --test graph/test_markdown_math.cjs
```

[Pairing.lean](Pairing.lean) proves `TapeError.partners` by a finite injection argument and binary XOR. Given an affine record of fewer bits than the free interval, a common nonzero difference works for every donor at that frozen seed. Its axioms are `propext`, `Classical.choice` and `Quot.sound`. [Incidence.lean](Incidence.lean) checks the weighted mask bound and list lower bound as `TapeError.transfer` and `TapeError.cover` using `propext` and `Quot.sound`. The independent two-bit controls `TapeError.Tiny.adaptive` and `TapeError.Tiny.fixed` use no axioms.

[controls.py](controls.py) expands the binary incidence matrix at $`m=18,\ b=2,\ Q=4`$ with two padding positions. It checks 16 legal data fixtures with a nonconstant mask, then all 54 single-position contributions at 16 evaluation points against the literal equations. All 864 comparisons passed, including both geometric-sum exceptions. A separate seven-bit final-interval control gives adaptive success $16/16$, maximum fixed success $6/16$ and $272/2048$ false hits on a uniform redraw including the unchanged case. Both length endpoints for $`1\le b\le200`$ passed the indicated integer checks. These small controls deliberately use a tiny field. They make no asymptotic error claim.

Format was checked by cases. The empty stream and all-ones streams fail the delimiter test. An initial zero fails positivity. With a delimiter after at least one one, a premature marker fails the data count and an extra bit triggers a rejecting drain. Thus $N=N_0$ whenever the polynomial determines the answer. Small valid headers use the exact reversal test. This argument, the tape simulation, field algebra, affine record encoding, timed splice, orbit grouping, density formula and asymptotics remain handwritten. The finite checks do not implement a Turing machine. Independent review remains open.

## Recipient disposition

The revised counting premise was already present in [SOURCE's local result](https://github.com/amcnamara/research-complexity/blob/4fc25632d3e20d7e2ece4ad8917f311bac4ddbe2/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/local.md) before the [first SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/c1a7629ccba807b8c168d8277e5c0c3e452518a9/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-error/transfer.md). It cannot count as acknowledgement of this test. Supervisor relay and SOURCE's response to this comparison remain unconfirmed at handback.
