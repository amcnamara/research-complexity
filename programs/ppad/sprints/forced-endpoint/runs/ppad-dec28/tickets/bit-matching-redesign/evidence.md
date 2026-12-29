# How much of the verifier must a new matching use?

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** The [fixed bank problem](../bit-paired-agreement/bank.md) admits a sharp separation on a family of full printed inputs. It defeats a transfer with sublinear gate cost in the description, even with arbitrary redesign. It also defeats a transfer priced solely by a polynomial in the family's colour size and the logarithm of its width. A second separation concerns the amount of information that must reach the local partner circuits after the verifier has been read. The principal question with polynomial cost in the entire print stays open.

## Decision and scope

Use the [printed instances](prints.md) of locality two and width $m=\Theta(r)$ for $r=4^t$. Write $N=\Theta(m\log m)$ for their full bit length. For each width require **one** circuit pair to work on the whole family. All gates are physical binary AND, binary OR or unary NOT, with unrestricted fan-out. Use the bank edge for every original vertex, including zero. At least one survivor is automatic. Require at most $R=O(\log m)$ unmatched names, each projecting to an old endpoint other than zero. The following estimates concern that task.

| Resource or change | Finding |
| --- | --- |
| Arbitrary new partners, all raw bits available | The [joint mate cost](gates.md) is $\Theta(N)$. The forced bit varies and costs $\Theta(m)$ on this family. Either colour permits the same lower bound. |
| Free global information, adaptive local probes | [Erasure](transport.md) gives (2) and (4) for arbitrary summaries, role tests and even semantic questions about tuples, with arbitrary legal mixed responses. The physical lower bound (6) tolerates $b$ free summary bits for $2^b\log(R+1)=o(r)$. |
| Any full precomputation with limited communication to the two maps | [Balance on artificial inputs](balance.md) strengthens the summary result. Even allowing arbitrary failures, constant success with bounded role checks and no other reads requires $\Theta(r)$ shared bits. Only $O(\log r)$ bits suffice to verify a unique choice in this model. |
| Failures with no cap on their size | A [single distribution](distribution.md) gives vanishing success uniformly for circuits below the stated linear threshold, including mixtures of designs. The first proof assumes $2^b\log(R+1)=o(\sqrt r)$ in the summary version. Equation (12) only needs $b+\log(R+1)=o(r)$. |
| Assuming polynomial-size separators on the whole promise | A [single separator](hidden.md) for each fixed polynomial label budget suffices for the lower bound against all choices of fixed address wires, even with arbitrary adaptive labels on a designated class of calls. Include direct label inputs. Equation (9) gives an additive support bound. The final argument after (12) extends the summary range for the order bound. |
| Whole records supplied on demand | In a [different family](planes.md) the required probes grow exponentially in the raw vertex width with a small residual cap. They are affordable in the actual printed length. This is an observation limitation. |

The main lower bound is unconditional. It includes every physical gate of the implementation, even if an arbitrary all-width separator is embedded, simplified or reused internally. The family price of the forced bit does **not** bound the price of a separator on other inputs. In the separate free-call experiment a transfer claimed correct for every permissible completion must work for the exhibited completion as well. This last experiment grants only a bit in return for a specified labelled print, and makes no assumption of directional agreement. The ordinary circuit comparison places no restrictions on which intermediate computations can be used.

The distinction that made the test work is that one can inspect whether a **guessed** name is unmatched without following the baseline pairing. A candidate can depend on the entire new matching through existential choice. Its local test still needs at most two old role determinations besides the new proposals. Erasure preserves positive tests and can usually preserve two negative certificates. Looking backward, hardly any of a short list of later projections remain genuine across many newly erased slots. A repeated global summary forces these two facts into conflict. In the circuit application the two observations of old roles are granted for free, even though physical helper implementations may read the entire input.

The [stronger argument](balance.md#two-ways-a-comparison-can-end) uses a feature particular to the matching task. Supply one hypothetical message to the partner computations on a sequence of prints. Reciprocity always leaves someone unmatched. Keep a certificate of that fact and of whether its projection is legal. Unless the certificate persists, one of its few vulnerable observations identifies a slot that changed. Long sequences of such identifications are unlikely even after trying all messages. A short sequence leads to the same backward obstruction as before. The attaining strategy transmits one parity per slot and uses just $O(r)$ additional gates. This refutes a transfer by a sublinear shared message to local procedures with bounded role access, even when that message may be computed at arbitrary cost.

## A larger ratio with a genuinely varying bit

Restrict the family to the first $d$ freely varying $x$ bits, setting all remaining $x$ bits to zero. Keep all address fields unrestricted. On the restricted family, the minimum colour size is $\Theta(d)$ for growing $d\le r$. Each print bit is still a constant or one literal, and the output depends on each of the $d$ variables. Equation (6) fixes any $x$ already, and the upper construction on all prints still applies. The distributional proof can fix $x$ as well. Thus for $d=\Theta(\log m)$ the mate price is exponential in the restricted colour size. A polynomial in that size and $\log m$ cannot suffice. Allowing a separate $O(N)$ overhead suffices on this subfamily by the same upper construction.

For completeness the strengthening with adaptive tuple labels still gives order $N$ here. In [the selector of hidden slots](hidden.md#construction-before-seeing-the-tests) full independence was used only for the estimate on hits and collisions. Take $\ell=\log_2 r$, $e=\lceil\log_2\ell\rceil$ and $d=2\ell+e$. Use an $\ell$-bit offset $v$, $\ell+e-1$ bits $y$ and one additional colour bit. For each of the $\ell$ successive distinct binary strings $i$ of length $e$ starting at zero, use the address with bits

```math
J(i)_j=v_j\oplus\bigoplus_{p=0}^{e-1}(i_p\land y_{j+p}),
\qquad 0\le j\lt\ell .
```

The parity includes every one of the $d$ bits. Given any $v,y$ the last bit allows either colour. For distinct $i,i'$ take the largest $p$ at which they differ. In order of increasing $j$, the difference at coordinate $j$ uses a fresh bit $y_{j+p}$ with coefficient one and only earlier bits otherwise. It is therefore a uniform string. The independent uniform offset makes one of the addresses uniform independently of their difference. Thus the two addresses are independent uniforms, even conditional on either forced colour.

The patched separator can compute this index list in polynomial size. For an undersized design the hit count still has mean at least $\eta\ell$ and variance at most $\ell/4$, and each collision still has probability $1/r$. The [fixed-law argument](hidden.md#a-fixed-law-also-works) applies unchanged for $2^b\log(R+1)=o(\sqrt\ell)$ and bounded role access. In particular with no free summary and logarithmic residual cap this proves the order $N$ lower bound for exact success as well. The compression uses pairwise independence only for this order bound. It need not realize every list of indices used for the additive estimate (9).

## Comparisons and exposure

I worked on the [bank and its prescribed-pair test](../bit-paired-agreement/verification.md) at `ec4bed5d04b931fa4f0b88ee57220096652af982` and the earlier bounded-count choice work. I had also seen the restricted observation and exchange arguments. Before making the comparisons here I predicted a possible short recovery via the baseline inverse and expected a long arbitrary rematching to defeat that approach. The competing test was whether enough relabellings would identify a free name. The proof bypasses both the length and the identity of recovery paths. The lower bound concerns the new proposals themselves. The attaining construction freely chooses different pairs.

For the comparisons below use the starting tree `a8c3aa767ee7c1027767af9206bd747020e4c59b` unless separately pinned.

* The earlier [region test](../bit-paired-agreement/verification.md#a-failed-route-allowing-mistakes-and-a-menu) can be bypassed by using the verifier code or replacing the pairs. Here even proposals reading all fields are subject to the physical size lower bound. The [bank characterization](../bit-paired-agreement/bank.md) still requires a polynomial-size construction on every source-valid input, including mixed ones.
* [Boolean observations](../bit-selection/observations.md#which-queries-are-free) give the intersection rule and a ternary product. In that example an old answer can be read near the source. The [signed product](../bit-pair-advice/calibration.md#a-product-for-all-the-predicates-at-once) supplies first-coordinate matching. Here a second matching with subdivided edges and a change to [ordered compilation](../bit-map-cost/transfer.md) preserve the **entire** name of a free word across different address strings. Ordinary taps on a variable position can leak the state into an endpoint even when its raw digit remains free.
* [Redundant addresses](../bit-three-to-one/bits.md), [deletion](../bit-bad-seeds/deletion.md), [variation](../bit-redundant-seeds/variation.md) and [failure replay](../bit-bad-seeds/replay.md) already study observation of guessed answers, including linear bit cost with unrestricted failures for three-to-one. The new chain handles arbitrary reciprocal maps with many possible outputs and a small, unreported list of genuine projections. The gate argument includes direct raw outputs. The distribution here yields vanishing success below a fixed threshold on one law. It is specific to this family.

## Sources and priority

* [Lee, version 1.0.0, Lemma 3.4 and Theorem 4.1(1b), pp. 10–12](https://zenodo.org/records/25293698/files/Main.pdf#page=10) provides shifted re-evaluation and locality-two compilation. I used the indexed page text. The linear ordered layout and [label compiler](../bit-agreement/two.md) are internal refinements. The condition needed here also requires the invisibility of unused taps in endpoint traces.
* [Göös and coauthors, v3, Lemma 5, pp. 23–24](https://arxiv.org/pdf/2205.02168v3#page=23), [conference](https://doi.org/10.1109/FOCS54457.2022.00111) and [journal](https://doi.org/10.1145/3663758), use inner and outer matching in the conversion from a unary Nullstellensatz refutation to End-of-Line. That comparison prices formulation size and query depth. Here every implementation producing mates is charged as a physical circuit on a full verifier.
* [Kuang and Wang, v1, abstract](https://arxiv.org/pdf/2608.13252v1#page=1) study the cover of a ternary cube by binary boxes. The only estimate needed here is the direct one-digit bound $2/3$. Neither a sharp covering result nor an extremal subspace theorem enters the proof.

I searched program records and cumulative history for partial matchings, switching, erasure, signed products and bounded lists, including semantic search. Some local and DOI vectors were stale. The academic graph searches included ternary coverings, subspace intersections and low-depth End-of-Line. The offline snapshot included S2AG CS v2 of 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv 316 updated through 2026-12-25, Crossref to arXiv through July 2026 and selected dated OpenAlex updates. Both-direction citation samples included the preprint and publication identifiers above where available, Zenodo concept and version `25293697` and `25293698`, arXiv `2608.13252` and the lead on identifying parent sets at `10.1006/jcta.1997.2851`. I supplemented them by external searches. Older outgoing references, recent citation coverage and edition links were incomplete. I could not verify the last lead from the primary text or reload the Zenodo file directly. I make no priority claim.

## Reproduction and verification boundary

From the checkout root with Python 3.14, Node 25, the pinned Lean 4.19.0 toolchain and the local math dependencies at Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-matching-redesign"
for f in products switches incidence indices advice
do
  python3 -B "$T/$f.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Erasure Support Balance
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean"
  done
)
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

* [Graph checks](products.py) cover 680 coloured signed graphs through four slots, 35,122 intersections, 41,030 redesigned pairs and 939 one-slot erasures. [Switching checks](switches.py) cover 22,755 address changes, 6,820 digit cases, 1,104 translated count laws and 8,192 tests of 512 diagonal labels on two hidden slots. They also show the leak of a separate copy gate.
* [Incidence checks](incidence.py) cover all 1,210 three-spaces, 121 four-spaces and 4,840 inclusions at $q=3$, and a separate two-deletion toy core with 288 and 72 upper cases by colour. [Index checks](indices.py) count 497,664 index-pair and colour cases at $\ell=4,6$.
* [Advice checks](advice.py) cover 41,370 free words and 340 census tests, with 2,868 replays, 985 failed mate roles and 985 invalid bank projections in comparisons using the eventual input's message on earlier prints.
* [Erasure.lean](Erasure.lean) proves the repeat bound, the sample count given replay, its integer disturbance implication, and the count over successful levels only. [Support.lean](Support.lean) proves injectivity after dropping constant positions and the cap on direct wires, assuming recovery and sufficiently many successes. In `direct_wires` the exponent parameter is one less than the old width. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`, with just `propext` and `Quot.sound` for `disturbance`.
* [Balance.lean](Balance.lean) proves the sizes and number of possible sets at a fixed depth and the dichotomy between an available path and an earlier replay. It takes the set of vulnerable changes and the replay condition as parameters. The three lemmas use `propext`, `Classical.choice` and `Quot.sound`.
* These are author checks. The constructions, full compilation, conditional distributions, replay premises, circuit consequences and asymptotics are handwritten. The scripts do not instantiate the whole two-stage compiler or enumerate arbitrary circuits.

**Next decision.** A full read and linear processing already suffice on this family. Any argument for a stronger cost must control what *combinations* of the observed bits a paid shared circuit can supply once all positions have been read. Equation (11) measures the tradeoff when the local circuit has a probe budget. A next test is to give the two maps the full $r$ bits that suffice here and ask whether the same message size suffices when the available digits depend jointly on several slots. The first issue is whether the one-bit local matching rule survives those dependencies. No implication to a lower bound against arbitrary polynomial separators follows.
